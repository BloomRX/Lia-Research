"""Exercise the upstream ink extractor against original synthetic plates."""
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, __version__


def main():
    root = Path(sys.argv[1])
    src = root / "agent-skills/web-design/ink-brush-heading/scripts/extract_ink_alpha.py"
    spec = importlib.util.spec_from_file_location("extract_ink_alpha", src)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cases = {}
    with tempfile.TemporaryDirectory(prefix="lia-ink-probe-") as directory:
        for name, bg, core, tip in (("dark-on-light", 255, 8, 130), ("light-on-dark", 0, 247, 122)):
            plate = Image.new("RGB", (64, 48), (bg, bg, bg))
            pen = ImageDraw.Draw(plate)
            pen.rectangle((14, 15, 50, 33), fill=(tip, tip, tip))
            pen.rectangle((16, 17, 48, 31), fill=(core, core, core))
            source, output = (Path(directory) / f"{name}.{ext}.png" for ext in ("input", "out"))
            plate.save(source)
            width, height, _, polarity = module.extract_ink(
                str(source), str(output), "#a04060", "#a04060", pad=4)
            rgba = Image.open(output).convert("RGBA")
            pixels = list(rgba.get_flattened_data())
            assert polarity == name and rgba.size == (45, 27), (polarity, rgba.size)
            assert rgba.getpixel((0, 0)) == (0, 0, 0, 0)
            assert all(pixel[:3] == (160, 64, 96) for pixel in pixels if pixel[3] > 0)
            alpha = [pixel[3] for pixel in pixels]
            assert min(alpha) == 0 and max(alpha) == 255 and any(0 < x < 255 for x in alpha)
            cases[name] = {"size": [width, height], "transparent": alpha.count(0),
                           "opaque": alpha.count(255), "semi": sum(0 < x < 255 for x in alpha)}
        source = Path(directory) / "blank.png"
        Image.new("RGB", (64, 48), "white").save(source)
        try:
            module.extract_ink(str(source), str(source.with_suffix(".out.png")))
        except RuntimeError as err:
            assert "No ink strokes detected" in str(err)
        else:
            raise AssertionError("blank plate unexpectedly generated an asset")
    print(json.dumps({"pillow": __version__, "cases": cases, "blank_rejected": True}, sort_keys=True))


if __name__ == "__main__":
    main()
