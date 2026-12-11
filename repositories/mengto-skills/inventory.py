"""Build a metadata-only TSV for MengTo/Skills from a pinned Git checkout."""
import argparse
import ast
import csv
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlsplit

SOURCE_EXT = {".mjs", ".js", ".cjs", ".py", ".sh", ".ts", ".tsx", ".jsx",
              ".swift", ".glsl", ".frag", ".wgsl", ".bat", ".ps1"}
DATA_EXT = {".json", ".toml", ".yaml", ".yml", ".csv", ".jsonl"}
TECH = ("Three.js", "GSAP", "Lenis", "Playwright", "Pillow", "FFmpeg", "Blender",
        "Node.js", "React", "ThreeUI", "WebGL2", "WebGPU", "glTF Transform",
        "Meshoptimizer", "Tripo", "Meshy", "Fil", "Aura", "Seedream", "Nano Banana",
        "Antigravity", "Gemini", "Higgsfield", "ElevenLabs", "Pika", "Unreal", "Godot",
        "Unity", "React Three Fiber", "Codex", "Fable", "Astra", "Makie")
JS = re.compile(r"""(?:\bfrom\s*|\bimport\s*|\bimport\(\s*|\brequire\(\s*)['"]([^'"\s]+)['"]""")
HTML_SCRIPT = re.compile(r"""<script[^>]*\bsrc\s*=\s*['"]([^'"]+)["']""", re.I)
URLS = re.compile(r"""https?://[^\s<>"'|\x60]+""")
LOCAL_LINKS = re.compile(r"""\]\(([^)\s]+)\)""")
TEST = re.compile(r"(?:^|[._/-])(?:test|tests|spec)(?:[._/-]|$)", re.I)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def heading(markdown):
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def safe_url(raw):
    url = raw.rstrip(").,;]")
    try:
        parts = urlsplit(url)
    except ValueError:
        return ""
    if not parts.hostname or parts.username or parts.password:
        return ""
    return f"{parts.scheme}://{parts.netloc}{parts.path}"


def declared_deps(path, text):
    deps = set()
    suffix = path.suffix.lower()
    if path.name == "package.json":
        try:
            doc = json.loads(text)
            for field in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
                deps.update(f"{k}@{v}" for k, v in doc.get(field, {}).items())
        except (TypeError, ValueError, AttributeError):
            return deps
    if suffix in SOURCE_EXT - {".py", ".sh", ".swift", ".glsl", ".frag", ".wgsl", ".bat", ".ps1"}:
        deps.update(x for x in JS.findall(text) if not x.startswith((".", "/", "#")))
    if suffix == ".html":
        deps.update(x for x in HTML_SCRIPT.findall(text) if x.startswith(("https://", "http://")))
    if suffix == ".py":
        try:
            tree = ast.parse(text)
        except SyntaxError:
            return deps
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                deps.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                deps.add(node.module.split(".")[0])
    if path.name.startswith("requirements") and suffix == ".txt":
        deps.update(x.strip() for x in text.splitlines() if x.strip() and not x.lstrip().startswith("#"))
    return {safe_url(x) if x.startswith(("https://", "http://")) else x for x in deps}


def priority(category, slug):
    if category in {"3d", "game-development", "game-combat", "codex", "workflow"}:
        return "P0"
    environmental = ("scene", "level", "terrain", "environment", "castle", "shader", "asset",
                     "alpha", "shader", "scroll", "motion", "lead", "inspect", "camera", "game",
                     "wet", "sheet", "character", "object", "sprite")
    if any(s in slug for s in environmental):
        return "P0"
    return "P1" if category != "mac-development" else "P2"


def audit(root):
    head = git(root, "rev-parse", "HEAD").decode().strip()
    tree = {}
    for line in git(root, "ls-tree", "-rz", "HEAD").decode().split("\0"):
        if line:
            meta, name = line.split("\t", 1)
            tree[name] = meta.split()[2]
    skills = sorted(p for p in tree if p.endswith("/SKILL.md"))
    by_dir = {p.rsplit("/", 1)[0]: p for p in skills}
    owned = {p: [] for p in skills}
    for pathname in tree:
        parent = Path(pathname).parent
        while parent != Path("."):
            if parent.as_posix() in by_dir:
                owned[by_dir[parent.as_posix()]].append(pathname)
                break
            parent = parent.parent
    rows = []
    for skill in skills:
        prefix = skill.rsplit("/", 1)[0] + "/"
        category, slug = skill.split("/")[1:3]
        refs, scripts, demos, tests, media, data, licenses = ([] for _ in range(7))
        outgoing, links, imports, mentioned = set(), set(), set(), set()
        doc = (root / skill).read_text(encoding="utf-8")
        for item in sorted(owned[skill]):
            path = Path(item)
            relative = item.removeprefix(prefix)
            suffix = path.suffix.lower()
            is_license = any(t in path.name.upper() for t in ("LICEN", "COPYING", "NOTICE"))
            if is_license:
                licenses.append(relative)
            elif relative != "SKILL.md" and suffix == ".md":
                refs.append(relative)
            if not is_license and suffix in SOURCE_EXT:
                scripts.append(relative)
            if suffix == ".html":
                demos.append(relative)
            if TEST.search(relative) and (suffix in SOURCE_EXT or suffix == ".html"):
                tests.append(relative)
            if not is_license and suffix in DATA_EXT:
                data.append(relative)
            if suffix in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp3", ".mp4", ".glb",
                          ".gltf", ".svg", ".hdr", ".woff2", ".wav", ".bin", ".exr", ".obj"}:
                media.append(relative)
            if suffix in SOURCE_EXT | {".html", ".md", ".json", ".txt"}:
                checkout = root / path
                if not checkout.is_file():
                    continue
                text = checkout.read_text(encoding="utf-8", errors="replace")
                if suffix == ".md":
                    outgoing.update(u for x in URLS.findall(text) if (u := safe_url(x)))
                    links.update(x for x in LOCAL_LINKS.findall(text)
                                 if not x.startswith(("http:", "https:", "data:", "#")))
                    mentioned.update(n for n in TECH
                                     if re.search(rf"(?<!\w){re.escape(n)}(?!\w)", text, re.I))
                imports.update(declared_deps(path, text))
        kind = "HTML_E_CODIGO" if demos else "SCRIPTS_OU_EXEMPLOS" if scripts else "INSTRUCAO"
        rows.append({
            "categoria": category, "skill": slug, "prioridade": priority(category, slug),
            "tipo_artefato": kind, "titulo": heading(doc), "arquivos": len(owned[skill]),
            "refs_locais": ";".join(refs), "scripts": ";".join(scripts), "exemplos_html": ";".join(demos),
            "fontes_teste": ";".join(tests), "dados_manifestos": ";".join(data),
            "midia": ";".join(media), "direitos_locais": ";".join(licenses),
            "demais_arquivos": ";".join(sorted(
                path.removeprefix(prefix) for path in owned[skill]
                if path != skill and path.removeprefix(prefix)
                not in set(refs + scripts + demos + tests + data + media + licenses))),
            "links_relativos_lidos": ";".join(sorted(links)),
            "referencias_externas": ";".join(sorted(outgoing)),
            "imports_detectados": ";".join(sorted(imports - {""})),
            "tecnologias_mencionadas": ";".join(sorted(mentioned)),
            "blob_skill": tree[skill],
            "fonte_fixada": f"https://github.com/MengTo/Skills/blob/{head}/{skill}",
        })
    return rows, tree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    rows, tree = audit(args.checkout)
    with args.out.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({"skills": len(rows), "tracked": len(tree),
                      "skill_subtrees": sum(r["arquivos"] for r in rows),
                      "classes": {k: sum(r["tipo_artefato"] == k for r in rows)
                                  for k in ("HTML_E_CODIGO", "SCRIPTS_OU_EXEMPLOS", "INSTRUCAO")},
                      "with_test_sources": [r["skill"] for r in rows if r["fontes_teste"]]},
                     sort_keys=True))


if __name__ == "__main__":
    main()
