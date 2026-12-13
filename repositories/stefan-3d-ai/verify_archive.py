"""Read-only audit of the exact author ZIP. Does not extract or execute members."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import stat
import struct
import zipfile

SIZE = 4_602_616_466
SHA256 = "8d51a2af271b5a7d512f7aae217a0f685f1a257eee67e1b9ae576abcf50fc19e"
FILE_COUNT = 2_119
CHUNK = 1 << 20


def validate_paths(entries):
    seen = set()
    for member in entries:
        name = member.filename
        path = PurePosixPath(name)
        normalized = tuple(part.rstrip(" .").casefold() for part in path.parts)
        if (
            path.is_absolute()
            or ".." in path.parts
            or "\\" in name
            or any(":" in part or any(ord(char) < 32 for char in part) for part in path.parts)
            or stat.S_ISLNK(member.external_attr >> 16)
            or member.flag_bits & 1
            or normalized in seen
        ):
            raise ValueError(f"unexpected path/type: {name}")
        seen.add(normalized)


def read_glb(stream, size):
    magic, version, length, json_length, chunk = struct.unpack("<4sIII4s", stream.read(20))
    if (
        magic != b"glTF" or version != 2 or length != size or chunk != b"JSON"
        or json_length > min(size - 20, 32 * CHUNK)
    ):
        raise ValueError("unexpected GLB container")
    model = json.loads(stream.read(json_length))
    remaining = size - 20 - json_length
    chunks = []
    while remaining:
        length, kind = struct.unpack("<I4s", stream.read(8))
        remaining -= length + 8
        if remaining < 0 or length % 4:
            raise ValueError("unexpected GLB chunk size")
        stream.seek(length, io.SEEK_CUR)
        chunks.append(kind.decode("ascii"))
    primitives = [primitive for mesh in model.get("meshes", []) for primitive in mesh.get("primitives", [])]
    accessors = model.get("accessors", [])
    triangles = sum(
        accessors[primitive.get("indices", primitive["attributes"].get("POSITION"))]["count"] // 3
        for primitive in primitives
        if primitive.get("mode", 4) == 4
    )
    return {
        "chunks_after_json": chunks,
        "triangles": triangles,
        "primitives": len(primitives),
        "uv0_primitives": sum("TEXCOORD_0" in part["attributes"] for part in primitives),
        "skinning_primitives": sum({"JOINTS_0", "WEIGHTS_0"} <= part["attributes"].keys() for part in primitives),
        "morph_target_slots": sum(len(part.get("targets", [])) for part in primitives),
        "joints_per_skin": [len(skin["joints"]) for skin in model.get("skins", [])],
        "animations": len(model.get("animations", [])),
        "materials": len(model.get("materials", [])),
        "images": len(model.get("images", [])),
        "extensions_used": model.get("extensionsUsed", []),
        "extensions_required": model.get("extensionsRequired", []),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.archive.stat().st_size != SIZE:
        raise SystemExit("Unexpected archive size.")
    with args.archive.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != SHA256:
        raise SystemExit(f"Unexpected archive SHA-256: {digest}")
    args.output.mkdir(parents=True, exist_ok=True)
    suffixes = Counter()
    groups = Counter()
    glbs = {}
    with zipfile.ZipFile(args.archive) as archive:
        entries = archive.infolist()
        if len(entries) != FILE_COUNT:
            raise SystemExit("Unexpected member count.")
        validate_paths(entries)
        with (args.output / "MEMBROS.tsv").open("w", encoding="utf-8", newline="") as manifest:
            writer = csv.writer(manifest, delimiter="\t", lineterminator="\n")
            writer.writerow(("caminho", "bytes", "bytes_compactados", "crc32", "sha256"))
            for member in entries:
                with archive.open(member) as stream:
                    hashed = hashlib.file_digest(stream, "sha256").hexdigest()
                if member.is_dir():
                    continue
                writer.writerow((member.filename, member.file_size, member.compress_size, f"{member.CRC:08x}", hashed))
                path = PurePosixPath(member.filename)
                suffixes[path.suffix.lower() or "(sem extensão)"] += 1
                groups["/".join(path.parts[1:3]) if len(path.parts) > 3 else "índice/apoio"] += 1
                if path.suffix.lower() == ".glb":
                    with archive.open(member) as stream:
                        glbs[member.filename] = read_glb(stream, member.file_size)
    report = {
        "archive_bytes": SIZE,
        "archive_sha256": digest,
        "members_checked": len(entries),
        "files": sum(suffixes.values()),
        "dirs": sum(member.is_dir() for member in entries),
        "logical_bytes": sum(member.file_size for member in entries),
        "counts_by_suffix": dict(sorted(suffixes.items())),
        "counts_by_group": dict(sorted(groups.items())),
        "gltf_binary": glbs,
    }
    (args.output / "INTEGRIDADE.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"ZIP SHA-256 {digest} · {len(entries)} entradas verificadas · {len(glbs)} GLB")


if __name__ == "__main__":
    main()
