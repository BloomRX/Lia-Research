"""Inspect only the seven downloaded artifacts, in a disposable directory."""
import argparse
from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import stat
import struct
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import numpy as np
from PIL import Image


def png_info(data, channels=False, seam=False, alpha=False):
    assert data.startswith(b"\x89PNG\r\n\x1a\n"), "Assinatura PNG inválida"
    with Image.open(BytesIO(data)) as image:
        image.load()
        result = {
            "dimensions_px": list(image.size),
            "mode": image.mode,
            "bits_per_channel": data[24],
            "png_srgb_chunk": "srgb" in image.info,
            "icc_profile_embedded": "icc_profile" in image.info,
        }
        if channels or seam:
            rgb = np.asarray(image.convert("RGB"), dtype=np.int16)
        if channels:
            result["rgb_range"] = [
                [int(rgb[:, :, i].min()), int(rgb[:, :, i].max())] for i in range(3)
            ]
        if seam:
            border = float(np.abs(rgb[:, 0] - rgb[:, -1]).mean())
            interior = float(np.abs(rgb[:, 1:] - rgb[:, :-1]).mean())
            result["horizontal_edge_mean_abs_rgb8"] = round(border, 3)
            result["horizontal_adjacent_mean_abs_rgb8"] = round(interior, 3)
        if alpha:
            channel = np.asarray(image.convert("RGBA").getchannel("A"))
            result["alpha"] = {
                "min": int(channel.min()),
                "max": int(channel.max()),
                "transparent_pct": round(100 * float(np.mean(channel == 0)), 2),
                "partial_pct": round(100 * float(np.mean((channel > 0) & (channel < 255))), 2),
                "fully_opaque_pct": round(100 * float(np.mean(channel == 255)), 2),
                "visible_box_px": image.convert("RGBA").getchannel("A").getbbox(),
            }
        return result


def inspect_glb(path):
    data = path.read_bytes()
    magic, version, size = struct.unpack_from("<4sII", data)
    assert (magic, version, size) == (b"glTF", 2, len(data))
    length, kind = struct.unpack_from("<I4s", data, 12)
    assert kind == b"JSON" and 20 + length <= len(data)
    doc = json.loads(data[20:20 + length])
    attrs = [p for m in doc["meshes"] for p in m["primitives"]]
    mode = Counter(p.get("mode", 4) for p in attrs)
    accessors = doc["accessors"]
    slots = {
        "base_color": sum("baseColorTexture" in m.get("pbrMetallicRoughness", {}) for m in doc["materials"]),
        "metallic_roughness": sum("metallicRoughnessTexture" in m.get("pbrMetallicRoughness", {}) for m in doc["materials"]),
        "occlusion": sum("occlusionTexture" in m for m in doc["materials"]),
        "normal": sum("normalTexture" in m for m in doc["materials"]),
        "emissive": sum("emissiveTexture" in m for m in doc["materials"]),
    }
    return {
        "version": version,
        "generator": doc["asset"].get("generator"),
        "mesh_count": len(doc["meshes"]),
        "primitive_count": len(attrs),
        "triangle_count": sum(
            accessors[p.get("indices", p["attributes"]["POSITION"])]["count"] // 3
            for p in attrs if p.get("mode", 4) == 4
        ),
        "primitive_modes": dict(mode),
        "primitives_with_uv0": sum("TEXCOORD_0" in p["attributes"] for p in attrs),
        "primitives_with_uv1": sum("TEXCOORD_1" in p["attributes"] for p in attrs),
        "material_count": len(doc["materials"]),
        "texture_slots_by_role": slots,
        "texture_count": len(doc.get("textures", [])),
        "images_by_mime": dict(Counter(i.get("mimeType") for i in doc.get("images", []))),
        "images_in_buffer_views": sum("bufferView" in i for i in doc.get("images", [])),
        "external_uri_count": sum(
            bool(obj.get("uri")) and not obj["uri"].startswith("data:")
            for key in ("images", "buffers") for obj in doc.get(key, [])
        ),
        "extensions_used": doc.get("extensionsUsed", []),
        "extensions_required": doc.get("extensionsRequired", []),
        "animations": len(doc.get("animations", [])),
        "skins": len(doc.get("skins", [])),
    }


def zip_paths(archive):
    paths = set()
    members = archive.infolist()
    assert len(members) <= 64 and sum(item.file_size for item in members) <= 64 * 1024**2
    for item in members:
        p = PurePosixPath(item.filename)
        assert not p.is_absolute() and ".." not in p.parts
        assert "\\" not in item.filename and ":" not in item.filename
        assert not stat.S_ISLNK(item.external_attr >> 16) and not item.flag_bits & 1
        assert str(p).casefold() not in paths
        paths.add(str(p).casefold())
    assert archive.testzip() is None


def inspect_zip(path, scratch=None):
    with ZipFile(path) as archive:
        zip_paths(archive)
        files = set(archive.namelist())
        manifest_path, = (name for name in files if name.endswith(".manifest.json"))
        base = PurePosixPath(manifest_path).parent
        body = archive.read(manifest_path)
        manifest = json.loads(body)
        pieces = manifest.get("pieces", [])
        references = [item["file"] for item in manifest["textures"]]
        references += [p["file"] for p in pieces]
        references += [
            t["file"] for p in pieces for m in p["materials"] for t in m.get("textures", [])
        ]
        references.append(manifest["preview"])
        missing = sorted({name for name in references if str(base / name) not in files})
        result = {
            "entries": len(files),
            "uncompressed_bytes": sum(x.file_size for x in archive.infolist()),
            "manifest_sha256": sha256(body).hexdigest(),
            "schema_version": manifest["schema_version"],
            "units": manifest["units"],
            "normal_map": manifest.get("normal_map"),
            "orm_layout": manifest.get("orm_layout"),
            "missing_manifest_references": missing,
        }
        assert not missing
        if pieces:
            result.update({
                "axis_up": manifest["axis_up"],
                "axis_forward": manifest["axis_forward"],
                "axis_conversion": manifest["axis_conversion"],
                "piece_names": [p["id"] for p in pieces],
                "triangles_per_piece_declared": {p["id"]: p["triangles"] for p in pieces},
                "texture_count": len(manifest["textures"]),
                "texture_roles": dict(Counter(t["type"] for t in manifest["textures"])),
                "material_slots_declared": {p["id"]: [m["name"] for m in p["materials"]] for p in pieces},
            })
            if scratch:
                for name in {p["file"] for p in pieces} | {t["file"] for t in manifest["textures"]}:
                    target = scratch / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(archive.read(str(base / name)))
        else:
            result["size_m"] = manifest["size_m"]
            result["textures"] = {}
            for item in manifest["textures"]:
                payload = archive.read(str(base / item["file"]))
                details = png_info(payload, channels=True, seam=item["type"] == "BaseColor")
                assert details["dimensions_px"] == item["size_px"]
                result["textures"][item["type"]] = {
                    **details,
                    "declared_colorspace": item["colorspace"],
                    "declared_wrap": item["wrap"],
                    "sha256_observed": sha256(payload).hexdigest(),
                }
            normal = next((t for t in manifest["textures"] if t["type"] == "Normal"), None)
            if normal:
                with Image.open(BytesIO(archive.read(str(base / normal["file"])))) as image:
                    rgb = np.asarray(image.convert("RGB"), dtype=np.float32)
                r_rows = -(rgb[2:, 1:-1, 0] - rgb[:-2, 1:-1, 0])
                g_cols = rgb[1:-1, 2:, 1] - rgb[1:-1, :-2, 1]
                if r_rows.std() and g_cols.std():
                    result["normal_green_convention_correlation"] = round(
                        float(np.corrcoef(r_rows.ravel(), g_cols.ravel())[0, 1]), 5
                    )
                else:
                    result["normal_green_convention_correlation"] = None
        return result


def inspect_svg(path):
    body = path.read_bytes()
    assert b"<!DOCTYPE" not in body.upper() and b"<!ENTITY" not in body.upper()
    root = ET.fromstring(body)
    assert root.tag == "{http://www.w3.org/2000/svg}svg"
    types = Counter(e.tag.split("}")[-1] for e in root.iter())
    outside = [
        value for element in root.iter() for key, value in element.attrib.items()
        if key.split("}")[-1] in {"href", "src"} and not value.startswith("#")
    ]
    events = sum(key.split("}")[-1].lower().startswith("on") for element in root.iter() for key in element.attrib)
    return {
        "view_box": [float(n) for n in root.attrib["viewBox"].split()],
        "element_counts": dict(types),
        "script_or_foreign_object": types.get("script", 0) + types.get("foreignObject", 0),
        "event_attributes": events,
        "non_fragment_references": len(outside),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    receipt = json.loads(args.receipt.read_text(encoding="utf-8"))
    result = {}
    for record in receipt["files"]:
        path = args.scratch / "downloads" / record["filename"]
        assert sha256(path.read_bytes()).hexdigest() == record["sha256_observed"]
        if path.suffix == ".glb":
            quality = inspect_glb(path)
        elif path.suffix == ".zip":
            target = args.scratch / "fbx" if record["role"] == "fbx_zip" else None
            quality = inspect_zip(path, target)
        elif path.suffix == ".svg":
            quality = inspect_svg(path)
        else:
            skybox = record["asset_id"].startswith("skybox/")
            quality = png_info(path.read_bytes(), seam=skybox, alpha=not skybox)
        result[path.name] = quality
    print(json.dumps(result, ensure_ascii=False, indent=2))
