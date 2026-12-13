"""Reconstructs the 24x24 synthetic export and missing-depth case recorded in 07A."""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

from PIL import Image


CANVAS = (24, 24)
DEPTH_VALUE = 96
SMOOTH_DEPTH = "layers/face_dz.png"
LAYERS = (
    ("back hair", (3, 3, 21, 21), (65, 45, 130, 255)),
    ("head", (6, 4, 19, 18), (230, 100, 100, 255)),
    ("face", (7, 7, 18, 19), (242, 198, 158, 255)),
    ("eyebrow", (9, 9, 10, 10), (45, 30, 65, 255)),
)


def load_exporter(path):
    spec = importlib.util.spec_from_file_location("isee_layers", path)
    exporter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(exporter)
    return exporter


def write_inputs(directory):
    source = Image.new("RGBA", CANVAS)
    for tag, bounds, color in LAYERS:
        layer = Image.new("RGBA", CANVAS)
        layer.paste(color, bounds)
        layer.save(directory / f"{tag}.png")
        if tag != "head":
            source.alpha_composite(layer)
    source.save(directory / "src_img.png")
    Image.new("L", CANVAS, DEPTH_VALUE).save(directory / "face_depth.png")


def write_archive(source, destination, omit=None):
    # Keep the exporter's member order and contents with reproducible ZIP metadata.
    with ZipFile(source) as original, ZipFile(destination, "w") as archive:
        for name in original.namelist():
            if name != omit:
                archive.writestr(ZipInfo(name), original.read(name))


def observe(exporter, path):
    result = exporter.verify_zip(str(path))
    with ZipFile(path) as archive:
        result["members"] = archive.namelist()
    result["bytes"] = path.stat().st_size
    result["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exporter", type=Path, help="Pinned i-See-through layers.py")
    parser.add_argument("output", type=Path, help="Directory for the two ZIP fixtures")
    args = parser.parse_args()
    exporter = load_exporter(args.exporter)
    args.output.mkdir(parents=True, exist_ok=True)
    complete = args.output / "isee-layers.zip"
    incomplete = args.output / "isee-missing-smoothed-depth.zip"

    with TemporaryDirectory(dir=args.output) as tmp:
        directory = Path(tmp)
        write_inputs(directory)
        manifest = exporter.finish(str(directory), str(directory), make_thumb=False, make_psd=False)
        upstream_archive = directory / "layers.zip"
        assert exporter.verify_zip(str(upstream_archive)) == {"ok": True, "missing": [], "files": 9}
        with Image.open(directory / "composite.png") as image:
            exterior_alpha = image.getpixel((0, 0))[3]
        assert exterior_alpha == 0
        assert (manifest["width"], manifest["height"]) == CANVAS
        assert manifest["schema_version"] == 1
        layers = {layer["tag"]: layer for layer in manifest["layers"]}
        assert {tag: layer["bbox"] for tag, layer in layers.items()} == {
            tag: bounds for tag, bounds, _ in LAYERS
        }
        assert not layers["head"]["empty"] and not layers["head"]["visible"]
        assert layers["eyebrow"]["pixels"] == 1 and layers["eyebrow"]["empty"]
        assert not layers["eyebrow"]["visible"]
        assert layers["face"]["depth_median"] == round(DEPTH_VALUE / 255, 4)
        assert layers["face"]["depth_file"] == "face_dz.png"
        write_archive(upstream_archive, complete)
        write_archive(upstream_archive, incomplete, omit=SMOOTH_DEPTH)

    complete_result = observe(exporter, complete)
    incomplete_result = observe(exporter, incomplete)
    assert complete_result["ok"] and complete_result["files"] == 9
    assert not incomplete_result["ok"] and incomplete_result["files"] == 8
    assert incomplete_result["missing"] == [SMOOTH_DEPTH]
    print(json.dumps({
        "composite_exterior_alpha": exterior_alpha,
        "face_input_depth": DEPTH_VALUE,
        "manifest": manifest,
        "complete": complete_result,
        "missing_smoothed_depth": incomplete_result,
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
