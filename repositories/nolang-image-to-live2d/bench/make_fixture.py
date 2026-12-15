"""Generate original, geometric RGBA material and review sheets for the research fixture."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

SIZE = (160, 192)
COLORS = {"hair": "#342253", "skin": "#e7a18a", "cloth": "#1a7779", "arm": "#236869", "line": "#2d203b"}
REVIEW_SHEETS = {"angles": (3, 3), "expressions": (3, 3), "wave": (3, 2), "emphasize": (3, 2), "excited": (3, 2)}


def layer(paint):
    image = Image.new("RGBA", SIZE)
    paint(ImageDraw.Draw(image))
    return image


def arm_material():
    return {
        "ArmUpper": layer(lambda d: d.line([(102, 81), (110, 106)], fill=COLORS["arm"], width=15)),
        "ArmLower": layer(lambda d: d.line([(110, 106), (98, 130)], fill=COLORS["arm"], width=13)),
        "Palm": layer(lambda d: d.ellipse((92, 121, 105, 143), fill=COLORS["skin"])),
    }


def eyes(side, left):
    return {
        f"White{side}": layer(lambda d: d.ellipse((left, 47, left + 18, 57), fill="white")),
        f"Iris{side}": layer(lambda d: d.ellipse((left + 7, 48, left + 12, 56), fill="#a24462")),
        f"Lash{side}": layer(lambda d: d.arc((left, 47, left + 18, 57), 180, 360, fill=COLORS["line"], width=2)),
    }


def rgba_composite(layers):
    image = Image.new("RGBA", SIZE)
    for part in layers:
        image = Image.alpha_composite(image, part)
    return image


def make(root):
    root.mkdir(parents=True, exist_ok=False)
    parts = root / "parts"
    parts.mkdir()
    raw = root / "raw"
    raw.mkdir()
    art = {
        "BackHair": layer(lambda d: d.ellipse((48, 23, 112, 86), fill=COLORS["hair"])),
        "Torso": layer(lambda d: d.polygon([(61, 76), (107, 76), (110, 128), (102, 149), (58, 149), (52, 127)],
                                           fill=COLORS["cloth"])),
        **arm_material(),
        "Skin": layer(lambda d: d.ellipse((56, 30, 105, 77), fill=COLORS["skin"])),
        **eyes("R", 59), **eyes("L", 84),
        "MouthOpen": layer(lambda d: d.ellipse((73, 62, 88, 69), fill="#80314b")),
        "MouthClosed": layer(lambda d: d.arc((73, 60, 88, 67), 0, 180, fill=COLORS["line"], width=2)),
        "Badge": layer(lambda d: d.polygon([(85, 92), (91, 96), (86, 102), (80, 97)], fill="#e1b44d")),
    }
    order = [name for name in art if name != "MouthOpen"]
    source = rgba_composite(art[name] for name in order)
    source.save(root / "source.png")
    arms = arm_material()
    occlusion = rgba_composite(arms.values()).getchannel("A")
    rest_visible = art["Torso"].copy()
    rest_visible.putalpha(ImageChops.subtract(rest_visible.getchannel("A"), occlusion))
    for name, image in art.items():
        image.save(parts / (name + ".png"))
        (raw / (name + ".rgba")).write_bytes(image.tobytes())
    (raw / "TorsoVisible.rgba").write_bytes(rest_visible.tobytes())
    (raw / "Source.rgba").write_bytes(source.tobytes())
    hidden = ImageChops.multiply(art["Torso"].getchannel("A"), occlusion)
    (raw / "HiddenTorso.mask").write_bytes(hidden.tobytes())

    # A geometric PNG is intentionally used instead of a generated character reference.
    # The designs are not implied to be good angle/pose references.
    sheets = root / "sheets"
    sheets.mkdir()
    notes = {"source_sha256": hashlib.sha256((root / "source.png").read_bytes()).hexdigest()}
    for index, (name, (columns, rows)) in enumerate(REVIEW_SHEETS.items()):
        image = Image.new("RGBA", (columns * 48, rows * 48))
        thumb = source.resize((40, 48), Image.Resampling.NEAREST)
        for cell in range(columns * rows):
            x, y = (cell % columns) * 48, (cell // columns) * 48
            image.alpha_composite(thumb, (x + ((cell + index) % 7), y))
        ImageDraw.Draw(image).rectangle((index, 0, index + 1, 1), fill="#5a904e")
        image.save(sheets / f"{name}.png")
        notes[name] = "Fixture geométrica apenas para o contrato de origem e hashes. A aparência segue sem aprovação."
    (sheets / "notes.json").write_text(json.dumps(notes, ensure_ascii=False), encoding="utf-8")
    cfg = {
        "name": "LiaResearchFixture", "source": "source.png", "atlas": 512,
        "files": {name: f"parts/{name}.png" for name in art},
        "body": {"head": [80, 51, 51, 48], "shoulder": [80, 82], "waist": [80, 132]},
        "hair": [{"name": "Back", "layer": "BackHair", "root": [61, 31], "tip": [53, 65], "radius": 12}],
        "order": ["BackHair", "Torso", "ArmUpper", "ArmLower", "Palm", "@face", "Badge"],
        "features": {
            "skin": "Skin",
            "eyes": {
                side: {"white": f"White{side}", "iris": f"Iris{side}", "lash": f"Lash{side}",
                       "corners": [[left, 52], [left + 18, 52]],
                       "top": [[left, 52], [left + 9, 47], [left + 18, 52]]}
                for side, left in (("R", 59), ("L", 84))
            },
            "mouth": {"corners": [[73, 64], [88, 64]], "open": "MouthOpen", "closed": "MouthClosed", "rest": 0, "source_state": "closed"},
        },
        "motions": ["L", "S", "nod", "head_tilt", "shake_head"],
    }
    (root / "project.json").write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    rig = {
        "size": SIZE, "order": order, "arm": [("ArmUpper", [102, 81]), ("ArmLower", [110, 106]), ("Palm", [98, 130])],
        "tip": [100, 141], "durationMs": 1000, "fps": 30,
        "keys": [[0, 0, 0, 0], [200, -15, -9, 4], [500, -34, -17, 8], [800, -15, -9, 4], [1000, 0, 0, 0]],
    }
    (root / "fixture.json").write_text(json.dumps(rig, indent=2), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    make(parser.parse_args().out)
