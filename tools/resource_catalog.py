#!/usr/bin/env python3
"""Local resource inventory for Lia Research. Python and SQLite only."""
import argparse
from collections import Counter, defaultdict
from contextlib import closing, contextmanager
import csv
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sqlite3
import stat
import subprocess
import tempfile
import threading
import time
import unicodedata
import zipfile

SCHEMA = Path(__file__).resolve().parents[1] / "catalog" / "resource-schema.sql"
GROUPS = {
    "3d": "blend fbx obj glb gltf vrm usd usda usdc usdz stl dae abc ply xcf3d duf dsf ztl zbrush vroid vroidcustomitem",
    "animation": "bvh anim mot trc",
    "2d": "png jpg jpeg webp svg gif bmp tif tiff psd psb kra ora ase aseprite ai eps clip moc3 live2d",
    "materials-vfx": "exr hdr dds ktx ktx2 tga sbs sbsar mtl shader shadergraph gdshader vfx",
    "audio": "wav mp3 ogg flac aac aiff m4a opus mid midi sf2",
    "video": "mp4 webm mov mkv avi",
    "ai": "safetensors gguf ggml onnx ckpt tflite pt pth ipynb t7 pb",
    "software": "exe msi msix appx dll pyd bat cmd ps1 sh",
    "code-project": "uproject uplugin uasset umap tscn godot gd gdextension tres res pck unity unitypackage prefab blend1 py js ts jsx tsx cs cpp c h hpp rs go lua json yaml yml toml uexp ubulk meta umeta",
    "package": "zip zipx rar 7z tar gz tgz bz2 xz unitypackage pak",
    "typography": "ttf otf woff woff2",
}
TYPES = {ext: group for group, exts in GROUPS.items() for ext in exts.split()}
ARCHIVES = set(GROUPS["package"].split()) - {"pak", "gz", "bz2", "xz"}
TAR_SUFFIXES = ("tar.gz", "tar.bz2", "tar.xz", "tar.zst")
ARCHIVES.update(TAR_SUFFIXES)
PROJECT_MARKERS = {"project.godot", "package.json", "pyproject.toml", "cargo.toml",
                   "go.mod", "projectversion.txt"}
SKIP_DIRS = set(("""
.git .svn .hg .vs .venv venv node_modules vendor .godot .unity .pytest_cache
.mypy_cache __pycache__ .next .nuxt .vite .parcel-cache deriveddatacache
intermediate saved binaries obj bin build dist target library temp logs cache
webcache code-cache browser cookies credentials login profile profiles windows
system32 systemprofile system-volume-information system_volume_information
recycle.bin $recycle.bin backup backups recovery windowsapps packages .ssh .aws
.azure .gnupg .kube .codex .claude .agents .kiro .cursor userdata private-research
oneauth tokens identities identity personal pessoal financeiros financeiro passwords
""").split())
SKIP_FILE = re.compile(
    r"(^\.env(?:\..*)?$|certificate|pass(word|phrase)|api[-_. ]?key|secret|credential|cookie|"
    r"login[-_. ]?data|oauth|\.pem$|\.pfx$|\.kdbx$|(^|[-_. ])token(s|store)?([-_. ]|$)|"
    r"\b(financeir[oa]s?|extratos?|cpf|rg pessoal|receipts?|invoices?|faturas?)\b)", re.I)
TOKENIZER_METADATA = {"special_tokens_map.json"}
ONLINE_ONLY = 0x1000 | 0x40000 | 0x400000
REPARSE = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
HASH_KINDS = "'file','plugin','package'"
SAMPLE_BYTES = 3 * 65536
ALIASES = {
    "anime": ("anime", "manga", "vroid", "waifu", "waifus", "celshad", "toon"),
    "characters": ("character", "characters", "personagem", "personagens", "avatar", "avatars", "vrm"),
    "hair": ("hair", "cabelo", "haircut", "groom", "hairstyle"),
    "clothing": ("cloth", "clothing", "clothes", "roupa", "roupas", "garment", "wardrobe", "outfit"),
    "magic": ("magic", "magia", "spell", "spells", "sorcery"),
    "medieval": ("medieval", "castle", "castelo", "dungeon", "tavern", "feudal"),
    "humanoid": ("humanoid", "humanoide", "humanoides", "humanoids", "mixamo", "rigify"),
    "retopology": ("retopo", "retopology", "retopologia", "quadremesh", "quadremesher", "retopoflow"),
    "animation": ("animation", "animations", "animacao", "animacoes", "mocap", "movement"),
    "combat": ("combat", "combate", "fighting", "melee", "weapon"),
    "inventory": ("inventory", "inventario", "loot", "itemstorage"),
    "vehicles": ("car", "cars", "carro", "carros", "vehicle", "vehicles", "veiculo", "racing", "racer"),
    "environment": ("environment", "environments", "landscape", "map", "mapa", "scene", "scenes"),
    "shaders": ("shader", "shaders", "gdshader", "shadergraph", "hlsl"),
    "vfx": ("vfx", "effects", "efeitos", "particles", "particle", "flipbook", "decal", "volumetric"),
    "music": ("music", "musica", "soundtrack", "ost", "bgm"),
    "texture": ("texture", "textures", "textura", "texturas", "pbr", "material", "materials"),
    "sprite": ("sprite", "sprites", "spritesheet", "tileset", "pixelart"),
    "workflow": ("workflow", "workflows", "skill", "skills", "mcp", "prompt", "prompts"),
    "horror": ("horror", "terror", "haunted", "ghost", "sobrenatural", "ufologia"),
    "atmosphere": ("ambience", "ambient", "fog", "mist", "nevoa", "ambiencia"),
    "creatures": ("creature", "creatures", "criatura", "criaturas", "monster", "monsters"),
    "rigging": ("rig", "rigs", "rigging", "skeleton", "skinning", "retarget", "retargeting", "esqueleto"),
    "architecture": ("architecture", "architectural", "building", "buildings", "construcao", "construcoes"),
    "landscape": ("landscape", "terrain", "biome", "foliage", "paisagem", "vegetacao"),
    "interface": ("interface", "interfaces", "ui", "hud", "widget", "widgets"),
    "sfx": ("sfx", "sound", "footstep", "footsteps", "sonoro", "sonoros"),
    "gameplay": ("gameplay", "traversal", "locomotion", "interaction", "interacao"),
    "ai": ("ai", "ml", "llm", "lora", "safetensors", "gguf"),
    "procedural": ("procedural", "pcg", "parametric", "parametrico"),
    "development": ("sdk", "plugin", "toolset", "addon", "toolchain"),
    "lora": ("lora", "loras"), "blender": ("blender", "blend"), "godot": ("godot",),
    "unreal": ("unreal", "ue4", "ue5"), "unity": ("unity",),
}
# Só os projetos já públicos nesta base. Nomes de projeto privado, com as tags de conteúdo que
# os descrevem, não entram no repositório: a base privada fornece o mapa por
# `LIA_RESOURCE_PROJECTS` — um JSON `{"id-do-projeto": ["tag", ...]}` lido na inicialização do
# comando e mantido fora de qualquer worktree, como o banco e os relatórios.
PROJECTS = {
    "lia-desktop": {"audio", "2d", "software", "video"}, "lia-forge": {"3d", "2d", "animation", "materials-vfx", "code-project"},
    "lia-studio": {"3d", "2d", "animation", "materials-vfx", "audio", "ai", "video"},
    "lia-agent-hub": {"ai", "software", "code-project"}, "lia-go": {"ai", "audio", "software"},
    "lia-research": {"ai", "software", "code-project"},
}


def load_private_projects():
    """Mescla em `PROJECTS` o mapa privado de projetos, se `LIA_RESOURCE_PROJECTS` estiver definido."""
    raw = os.environ.get("LIA_RESOURCE_PROJECTS")
    if not raw:
        return 0
    path = Path(raw).expanduser().resolve()
    private_location(path.parent)
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("LIA_RESOURCE_PROJECTS deve apontar para um objeto JSON {projeto: [tags]}")
    merged = 0
    for name, tags in data.items():
        if isinstance(tags, list) and tags and all(isinstance(tag, str) and tag.strip() for tag in tags):
            PROJECTS[str(name)] = {tag.casefold() for tag in tags}
            merged += 1
    return merged
WORD = re.compile(r"[^\W_]+", re.UNICODE)


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def json_text(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def words(value):
    folded = unicodedata.normalize("NFKD", value.casefold())
    return WORD.findall("".join(char for char in folded if not unicodedata.combining(char)))


def path_key(path):
    return os.path.normcase(os.path.abspath(path))


def identity(prefix, value):
    return prefix + ":" + hashlib.sha256(value.encode("utf-8", errors="surrogatepass")).hexdigest()[:32]


def below(path, parent):
    try:
        return os.path.commonpath((path, parent)) == parent
    except ValueError:
        return False


def reparse(info):
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & REPARSE)


def safe_source(path, allow_offline=False):
    for point in (*reversed(path.parents), path):
        info = point.lstat()
        if reparse(info) or (not allow_offline and getattr(info, "st_file_attributes", 0) & ONLINE_ONLY):
            raise OSError("reparse or offline path")
    return info


def private_location(target):
    for folder in (target, *target.parents):
        if (folder / ".git").exists():
            raise ValueError("Keep private catalog data outside Git worktrees.")


@contextmanager
def writer_lock(path):
    resolved = path.resolve()
    private_location(resolved.parent)
    lock = resolved.with_name(resolved.name + ".writer-lock")
    if lock.is_symlink() or (lock.exists() and reparse(lock.lstat())):
        raise ValueError("The catalog lock must be a regular local file.")
    with lock.open("a+b") as stream:
        if os.name == "nt":
            import msvcrt
            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def open_db(path, write=False):
    if write:
        private_location(path.resolve().parent)
        db = sqlite3.connect(path, timeout=60)
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA synchronous=NORMAL")
        db.execute("PRAGMA foreign_keys=ON")
        version = db.execute("PRAGMA user_version").fetchone()[0]
        if version < 3:
            db.executescript(SCHEMA.read_text(encoding="utf-8"))
        elif version != 3:
            raise ValueError(f"Unsupported catalog schema version {version}")
    else:
        db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, timeout=10)
    db.row_factory = sqlite3.Row
    return db


def start(db, operation):
    run = db.execute("INSERT INTO runs(operation,started) VALUES (?,?)", (operation, utc())).lastrowid
    db.commit()
    return run


def archive_member(name):
    normalized = name.replace("\\", "/")
    path = PurePosixPath(normalized)
    if (path.is_absolute() or ":" in normalized or "\x00" in name or len(normalized) > 4096
            or ".." in path.parts or any(p.lower() in SKIP_DIRS or SKIP_FILE.search(p) for p in path.parts)):
        return None
    return normalized


def zip_members(path, metadata_limit):
    # The stdlib reads the entire central directory. Check its size before allocating it.
    with path.open("rb") as stream:
        end = zipfile._EndRecData(stream)
        if not end or end[5] > metadata_limit or end[4] > metadata_limit // 128:
            raise ValueError("invalid or oversized ZIP directory")
        stream.seek(0)
        with zipfile.ZipFile(stream) as archive:
            return [(item.filename, item.file_size, f"{item.CRC:08x}")
                    for item in archive.infolist()
                    if not item.is_dir() and not stat.S_ISLNK(item.external_attr >> 16)]


def external_members(path, lister, metadata_limit, deadline):
    # tar/libarchive lists the archive's members. No output path or extraction operation is passed.
    if not lister or not Path(lister).is_absolute():
        raise ValueError("trusted external lister was not configured")
    output = bytearray()
    with subprocess.Popen([lister, "-tf", str(path)], stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                          creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)) as child:
        limited = False

        def read():
            nonlocal limited
            while chunk := child.stdout.read(65536):
                if len(output) + len(chunk) > metadata_limit:
                    limited = True
                    child.kill()
                    return
                output.extend(chunk)

        worker = threading.Thread(target=read)
        worker.start()
        try:
            status = child.wait(timeout=deadline)
        except subprocess.TimeoutExpired:
            child.kill()
            raise
        finally:
            worker.join()
        if limited or (status and not output):
            raise ValueError("listing unavailable or exceeded metadata limit")
    decoded = output.decode("utf-8", errors="replace")
    names = [(name, None, None) for name in decoded.splitlines()
             if not name.endswith(("/", "\\")) and "\ufffd" not in name]
    return names, bool(status) or "\ufffd" in decoded


def archive_scan(db, args):
    run = start(db, "archive")
    completed = partial = failed = members = 0
    query = """SELECT id,path,name,format,category,tags,compatibility,size,mtime_ns FROM resources
          WHERE active=1 AND kind='package' AND availability='local' AND size IS NOT NULL
          AND (archive_status IS NULL OR (? AND archive_status!='listed')) ORDER BY size,id"""
    for row in db.execute(query, (args.retry,)).fetchall():
        path = Path(row["path"])
        try:
            info = safe_source(path)
            if (info.st_size, info.st_mtime_ns) != (row["size"], row["mtime_ns"]):
                raise OSError("changed since scan")
            limit = args.metadata_mib * 1024**2
            if row["format"] == "zip" or zipfile.is_zipfile(path):
                entries = zip_members(path, limit)
                incomplete = False
            else:
                entries, incomplete = external_members(path, args.lister, limit, args.timeout)
            if not unchanged(safe_source(path), row):
                raise OSError("changed during listing")
        except (OSError, ValueError, zipfile.BadZipFile, NotImplementedError, subprocess.TimeoutExpired) as exc:
            db.execute("UPDATE resources SET archive_status=? WHERE id=?", (f"pending:{type(exc).__name__}", row["id"]))
            failed += 1
            continue
        db.execute("UPDATE resources SET active=0,availability='unknown' WHERE parent_id=? AND kind='component'", (row["id"],))
        omitted = matched = 0
        for original, size, crc in entries:
            name = archive_member(original)
            if not name:
                omitted += 1
                continue
            leaf = PurePosixPath(name).name
            category, sub, ext, tags, engine, projects = classify(leaf, row["name"] + "/" + name, "content", row["category"])
            if category is None:
                continue
            rid = identity("member", row["id"] + "/" + name)
            record(db, run, dict(id=rid, kind="component", name=leaf, category=category,
                subcategory=sub, format=ext, size=size, availability="in_archive",
                compatibility=engine, compatibility_evidence="format_inferred" if engine else None,
                verification="archive_metadata", evidence="archive_listing",
                tags=tags, projects=projects, parent_id=row["id"],
                details=json_text({"member": name, "crc32": crc})))
            matched += 1
        db.execute("UPDATE resources SET archive_status=?,details=? WHERE id=?",
                   ("partial_listing" if incomplete else "listed",
                    json_text({"members": len(entries), "indexed_members": matched, "omitted_member_names": omitted}), row["id"]))
        members += matched
        partial += incomplete
        completed += not incomplete
        if (completed + partial) % 10 == 0:
            db.commit()
    finish(db, run, archives_listed=completed, archives_partial=partial, archives_deferred=failed,
           archive_members_indexed=members)


def unchanged(info, row):
    return (info.st_size, info.st_mtime_ns) == (row["size"], row["mtime_ns"])


class HashReadError(OSError):
    def __init__(self, cause, bytes_read):
        super().__init__(str(cause))
        self.bytes_read = bytes_read


def hash_source(row, sample):
    path = Path(row["path"])
    if not unchanged(safe_source(path), row):
        raise OSError("changed since scan")
    size = row["size"]
    read = 0
    hasher = hashlib.sha256()
    try:
        with path.open("rb", buffering=0) as stream:
            if not unchanged(os.fstat(stream.fileno()), row):
                raise OSError("opened file differs from scan")
            if sample and size > SAMPLE_BYTES:
                for offset in (0, (size - 65536) // 2, size - 65536):
                    stream.seek(offset)
                    data = stream.read(65536)
                    hasher.update(data)
                    read += len(data)
                    if len(data) != 65536:
                        raise OSError("short sample")
            else:
                while read < size:
                    block = stream.read(min(1024**2, size - read))
                    if not block:
                        raise OSError("short read")
                    hasher.update(block)
                    read += len(block)
            if not unchanged(os.fstat(stream.fileno()), row) or not unchanged(safe_source(path), row):
                raise OSError("changed while hashing")
    except OSError as exc:
        raise HashReadError(exc, read) from exc
    return hasher.hexdigest(), read


def dedup(db, args):
    run = start(db, "dedup")
    base = f"active=1 AND kind IN ({HASH_KINDS}) AND availability='local' AND size>0 AND path IS NOT NULL"
    dup_sizes = f"SELECT size FROM resources WHERE {base} GROUP BY size HAVING count(*)>1"
    hashed = sampled = failures = bytes_read = deferred = reused = reused_complete_samples = 0
    budget = None if args.budget_gib is None else int(args.budget_gib * 1024**3)
    matching_samples = f"""(size,sample_sha256) IN (
        SELECT size,sample_sha256 FROM resources WHERE {base} AND sample_sha256 IS NOT NULL
        GROUP BY size,sample_sha256 HAVING count(*)>1)"""
    for column, is_sample, filter_sql in (
        ("sample_sha256", True, f"size IN ({dup_sizes})"),
        ("sha256", False, matching_samples),
    ):
        reused += db.execute(f"SELECT count(*) FROM resources WHERE {base} AND {filter_sql} AND {column} IS NOT NULL").fetchone()[0]
        if not is_sample:
            # Small files were read in full during sampling, so their sample is already a SHA-256.
            reused_complete_samples = db.execute(f"""UPDATE resources SET sha256=sample_sha256 WHERE {base}
                AND {filter_sql} AND sha256 IS NULL AND size<=?""", (SAMPLE_BYTES,)).rowcount
            db.commit()
        candidates = db.execute(f"""SELECT id,path,size,mtime_ns FROM resources WHERE {base}
            AND {filter_sql} AND {column} IS NULL ORDER BY path COLLATE NOCASE,id""")
        # Separate query cursor and update cursor. Stable candidate ordering preserves resumability.
        for row in candidates:
            projected = min(row["size"], SAMPLE_BYTES) if is_sample else row["size"]
            if budget is not None and bytes_read + projected > budget:
                deferred += 1
                continue
            try:
                digest, count = hash_source(row, is_sample)
            except OSError as exc:
                bytes_read += getattr(exc, "bytes_read", 0)
                failures += 1
                continue
            db.execute(f"UPDATE resources SET {column}=? WHERE id=?", (digest, row["id"]))
            bytes_read += count
            sampled += is_sample
            hashed += not is_sample
            if (sampled + hashed) % 700 == 0:
                db.commit()
        db.commit()
    finish(db, run, bytes_hashed=bytes_read, samples_computed=sampled, complete_hashes=hashed,
           hash_failures=failures, hash_budget_deferred=deferred, hashes_reused=reused,
           whole_file_samples_reused=reused_complete_samples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True)
    sub = parser.add_subparsers(dest="command", required=True)
    scan_cli = sub.add_parser("scan")
    scan_cli.add_argument("--roots", type=Path, nargs="+", required=True)
    scan_cli.set_defaults(handler=scan, write=True)
    archive_cli = sub.add_parser("archives")
    archive_cli.add_argument("--metadata-mib", type=int, default=16)
    archive_cli.add_argument("--timeout", type=int, default=20)
    archive_cli.add_argument("--lister")
    archive_cli.add_argument("--retry", action="store_true")
    archive_cli.set_defaults(handler=archive_scan, write=True)
    dedup_cli = sub.add_parser("dedup")
    dedup_cli.add_argument("--budget-gib", type=float)
    dedup_cli.set_defaults(handler=dedup, write=True)
    register_commands(sub)
    args = parser.parse_args()
    load_private_projects()
    if args.write:
        with writer_lock(args.db), closing(open_db(args.db, True)) as db:
            return args.handler(db, args)
    with closing(open_db(args.db)) as db:
        return args.handler(db, args)


def finish(db, run, **metrics):
    db.executemany("INSERT INTO metrics VALUES (?,?,?)", ((run, k, v) for k, v in metrics.items()))
    db.execute("UPDATE runs SET finished=? WHERE run=?", (utc(), run))
    db.commit()


def classify(name, relative, profile, category_hint=None):
    ext = Path(name).suffix.lower().lstrip(".")
    category = TYPES.get(ext)
    for suffix in TAR_SUFFIXES:
        if name.casefold().endswith("." + suffix):
            ext, category = suffix, "package"
            break
    context = relative.replace("\\", "/")
    context = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", context)
    context_words = set(words(context))
    tokens = {key for key, terms in ALIASES.items() if context_words.intersection(terms)}
    if ext == "md" and (name.casefold() == "skill.md" or (profile == "tools" and "prompts" in context_words)):
        category = "ai"
        tokens.add("workflow")
    if ext == "bin" and re.match(r"^(pytorch_model|model-)", name, re.I):
        category = "ai"
    if name.casefold() in TOKENIZER_METADATA | {"merges.txt"}:
        category = "ai"
    if ext in {"gdshader", "gdextension", "godot", "gd", "tscn", "tres", "res", "pck"}:
        engine = "Godot"
    elif ext in {"uplugin", "uproject", "uasset", "umap", "uexp", "ubulk"}:
        engine = "Unreal"
    elif ext in {"unity", "unitypackage", "prefab", "shadergraph"}:
        engine = "Unity"
    elif ext in {"blend", "blend1"} or (profile in {"content", "tools"} and "blender" in tokens):
        engine = "Blender"
    else:
        engine = None
    if (ext in ARCHIVES or ext in {"gz", "bz2", "xz"}) and category_hint:
        category = category_hint
    if category in {"2d", "3d"} and tokens.intersection({"vfx", "texture", "shaders"}) and category != "3d":
        category = "materials-vfx"
    if category_hint == "animation" and ext in {"blend", "fbx", "gltf", "glb"}:
        category = "animation"
        tokens.add("animation")
    if ext in {"json", "yaml", "yml"} and (
        "workflow" in tokens or context_words.intersection({"comfyui", "workflows"})
        or name.casefold() in {"generation_config.json", "tokenizer.json", "tokenizer_config.json"}
        or name.casefold().endswith(".safetensors.index.json")
    ):
        category = "ai"
    subcategory = next((tag for tag in (
        "hair", "clothing", "characters", "combat", "inventory", "animation", "retopology",
        "vehicles", "environment", "shaders", "vfx", "texture", "sprite", "lora", "workflow"
    ) if tag in tokens), None)
    projects = " ".join(key for key, tags in PROJECTS.items() if tags.intersection(tokens | {category}))
    return category, subcategory, ext, " ".join(sorted(tokens | {ext} - {""})), engine, projects


DOWN_EXT = ({ext for ext, cat in TYPES.items()
             if cat in {"3d", "animation", "materials-vfx", "ai", "package", "software", "typography"}}
            | ARCHIVES | {"ase", "aseprite", "psd", "kra", "moc3", "uplugin", "uproject", "godot"})
PHYSICAL = ("size", "mtime_ns", "availability", "installation", "version", "acquisition")


def event(db, run, rid, operation, previous=None, current=None):
    db.execute("INSERT OR IGNORE INTO changes VALUES (?,?,?,?,?,?)", (
        run, rid, operation, utc(), json_text(previous) if previous is not None else None,
        json_text(current) if current is not None else None,
    ))


def record(db, run, data, preserve_declared=False):
    data = dict(data, last_seen=run, verified=utc(), active=1)
    columns = ("name", "category", "subcategory", "installation", "evidence", "compatibility",
               "compatibility_evidence", "verification", "tags", "projects")
    selection = ",".join(dict.fromkeys(("active", *PHYSICAL, *columns)))
    old = db.execute(f"SELECT {selection} FROM resources WHERE id=?", (data["id"],)).fetchone()
    if preserve_declared and old and old["verification"] == "declared_metadata":
        data.update({key: old[key] for key in columns})
    if old is None:
        event_name = "new"
    elif not old["active"]:
        event_name = "returned"
    else:
        event_name = None
    changes = {key: data[key] for key in PHYSICAL if old is not None and key in data and old[key] != data[key]}
    if "mtime_ns" in changes or "size" in changes:
        data.update(sample_sha256=None, sha256=None, archive_status=None)
    settings = ",".join(f"{key}=excluded.{key}" for key in data if key != "id")
    db.execute(
        f"INSERT INTO resources({','.join(data)}) VALUES ({','.join('?' for _ in data)}) "
        f"ON CONFLICT(id) DO UPDATE SET {settings}", tuple(data.values()),
    )
    if event_name:
        event(db, run, data["id"], event_name)
    if changes:
        event(db, run, data["id"], "modified", {key: old[key] for key in changes}, changes)
        if {"mtime_ns", "size", "version"}.intersection(changes):
            db.execute("UPDATE rights SET status='stale' WHERE id=? AND status='verified'", (data["id"],))
        for key in ("version", "availability", "installation", "acquisition"):
            if key in changes:
                event(db, run, data["id"], key, old[key], changes[key])
    if "archive_status" in data and data["archive_status"] is None:
        db.execute("UPDATE resources SET active=0,availability='unknown' WHERE kind='component' AND parent_id=?", (data["id"],))


def root_specs(inputs, db_path):
    roots = []
    for source in inputs:
        for spec in json.loads(Path(source).read_text(encoding="utf-8-sig")):
            path = Path(os.path.abspath(spec["path"]))
            key = path_key(path)
            if below(path_key(db_path), key):
                raise ValueError("The inventory output cannot be inside a scanned root.")
            if spec["mode"] not in {"recursive", "shallow"} or spec["profile"] not in {"content", "project", "downloads", "tools"}:
                raise ValueError(f"Invalid root definition for {path}")
            if any(item[0] == key for item in roots):
                raise ValueError(f"Repeated root: {path}")
            roots.append((key, path, spec))
    return roots


def scan(db, args):
    roots = root_specs(args.roots, args.db)
    run = start(db, "scan")
    for root, path, spec in roots:
        scan_root(db, run, root, path, spec, roots)
    finish(db, run)


def scope_match(path, exclusions):
    return any(below(path, excluded) for excluded in exclusions)


def scan_root(db, run, root, base, spec, roots):
    started = time.monotonic()
    profile, scope = spec["profile"], spec["mode"]
    exclusions = [path_key(base / child) for child in spec.get("exclude", [])]
    exclusions += [key for key, _, _ in roots if key != root and below(key, root)]
    cloud = bool(spec.get("metadata_only"))
    dirs = seen = indexed = total_bytes = skipped = 0
    failures = 0
    protected = []
    db.execute("INSERT INTO coverage(run,root,label,profile,scope,status) VALUES (?,?,?,?,?,'running')",
               (run, root, spec["label"], profile, scope))
    db.commit()

    def gap(path, reason, failure=False):
        nonlocal skipped, failures
        skipped += 1
        failures += failure
        db.execute("INSERT OR IGNORE INTO scan_gaps VALUES (?,?,?,?)", (run, root, str(path), reason))

    try:
        safe_source(base, allow_offline=cloud)
    except (OSError, ValueError) as exc:
        gap(base, type(exc).__name__, True)
        db.execute("UPDATE coverage SET status='inaccessible',skipped=1,seconds=? WHERE run=? AND root=?",
                   (time.monotonic() - started, run, root))
        db.commit()
        return

    stack = [(base, None, None)]
    while stack:
        folder, container, category_hint = stack.pop()
        dirs += 1
        try:
            if reparse(folder.lstat()):
                gap(folder, "reparse")
                protected.append(path_key(folder))
                continue
            with os.scandir(folder) as directory:
                entries = list(directory)
        except OSError as exc:
            gap(folder, type(exc).__name__, True)
            protected.append(path_key(folder))
            continue
        names = {entry.name.lower() for entry in entries if not SKIP_FILE.search(entry.name)}
        is_project = profile == "project" and (
            names.intersection(PROJECT_MARKERS) or any(name.endswith((".uproject", ".sln")) for name in names)
            or ("assets" in names and "projectsettings" in names)
        )
        parts = folder.relative_to(base).parts
        if is_project or (spec.get("package_depth") is not None and len(parts) == spec["package_depth"]):
            kind = "project" if is_project else "package"
            category, sub, _, tags, engine, projects = classify(folder.name, str(folder.relative_to(base)), profile, category_hint)
            if "project.godot" in names:
                engine = "Godot"
            elif any(n.endswith(".uproject") for n in names):
                engine = "Unreal"
            elif "assets" in names and "projectsettings" in names:
                engine = "Unity"
            rid = identity("dir", path_key(folder))
            record(db, run, dict(id=rid, kind=kind, name=folder.name,
                category=category or category_hint or ("code-project" if is_project else "package"),
                subcategory=sub, path=str(folder), root=root, parent_id=container, tags=tags,
                projects=projects, compatibility=engine, compatibility_evidence="project_marker" if engine and is_project else None,
                availability="cloud_metadata" if cloud else "local", verification="directory_metadata",
                evidence="project_marker" if is_project else "directory_scope"))
            container = rid
        for entry in entries:
            name = entry.name
            key = path_key(entry.path)
            sensitive_name = SKIP_FILE.search(name) and name.casefold() not in TOKENIZER_METADATA
            if scope_match(key, exclusions) or sensitive_name or name.lower() in SKIP_DIRS:
                skipped += 1
                if name.lower() in SKIP_DIRS or scope_match(key, exclusions):
                    protected.append(key)
                continue
            try:
                info = entry.stat(follow_symlinks=False)
                if reparse(info):
                    gap(entry.path, "reparse")
                    protected.append(key)
                    continue
                if stat.S_ISDIR(info.st_mode):
                    if scope == "recursive":
                        hints = spec.get("category_hints", {})
                        hint = hints.get(name.casefold(), category_hint) if folder == base else category_hint
                        stack.append((Path(entry.path), container, hint))
                    else:
                        skipped += 1
                        protected.append(key)
                    continue
                if not stat.S_ISREG(info.st_mode):
                    continue
                seen += 1
            except OSError as exc:
                gap(entry.path, type(exc).__name__, True)
                protected.append(key)
                continue
            relative = os.path.relpath(entry.path, base)
            category, sub, ext, tags, engine, projects = classify(name, relative, profile, category_hint)
            if category is None or (profile == "downloads" and ext not in DOWN_EXT):
                continue
            if ext in {"json", "yaml", "yml", "toml", "dll", "pyd", "py", "ts", "js", "meta"} and profile == "content":
                if category != "ai" and category_hint != "software":
                    continue
            kind = "package" if ext in ARCHIVES else "plugin" if ext in {"uplugin", "gdextension"} else "file"
            installation = "installed_location" if spec.get("installed") else "unknown"
            availability = "cloud_metadata" if cloud or getattr(info, "st_file_attributes", 0) & ONLINE_ONLY else "local"
            rid = identity("file", key)
            record(db, run, dict(id=rid, kind=kind, name=name, category=category,
                subcategory=sub, format=ext, size=info.st_size, mtime_ns=info.st_mtime_ns,
                path=entry.path, root=root, parent_id=container, tags=tags, projects=projects,
                compatibility=engine, compatibility_evidence="format_inferred" if engine else None,
                availability=availability, installation=installation, verification="file_metadata",
                evidence="filesystem_stat"), preserve_declared=kind == "plugin")
            indexed += 1
            total_bytes += info.st_size
            if indexed % 3000 == 0:
                checkpoint(db, run, root, "running", dirs, seen, indexed, total_bytes, skipped, started)
    # Unknown portions are protected from removal. A directory reparse replacement is not proof of deletion.
    stale = db.execute("SELECT id,path FROM resources WHERE root=? AND active=1 AND kind!='component' AND last_seen<>?",
                       (root, run)).fetchall()
    protected_set = set(protected)
    for row in stale:
        point = Path(path_key(row["path"]))
        if any(str(ancestor) in protected_set for ancestor in (point, *point.parents)):
            continue
        db.execute("UPDATE resources SET active=0,availability='removed' WHERE id=? OR (kind='component' AND parent_id=?)",
                   (row["id"], row["id"]))
        event(db, run, row["id"], "removed")
    checkpoint(db, run, root, "partial" if failures else "complete", dirs, seen, indexed, total_bytes, skipped, started)


def checkpoint(db, run, root, status, dirs, seen, indexed, size, skipped, started):
    db.execute("UPDATE coverage SET status=?,directories=?,files_seen=?,files_indexed=?,bytes_indexed=?,"
               "skipped=?,seconds=? WHERE run=? AND root=?",
               (status, dirs, seen, indexed, size, skipped, time.monotonic()-started, run, root))
    db.commit()

def text_value(value):
    return value if value is None or isinstance(value, str) else json_text(value)


def product_label(value):
    return " ".join(unicodedata.normalize("NFKC", (value or "").casefold()).split())


def fab_label_key(raw):
    return product_label(raw.get("name")), product_label(raw.get("publisher"))


def fab_match_candidates(db, source):
    official, provisional = defaultdict(set), defaultdict(set)
    for row in db.execute("SELECT id,name,publisher FROM resources WHERE kind='product' "
                          "AND (id LIKE 'fab:%' OR id LIKE 'fab-ui:%')"):
        target = provisional if row["id"].startswith("fab-ui:") else official
        target[fab_label_key(dict(row))].add(row["id"])
    incoming = Counter()
    for line in source:
        if not line.strip():
            continue
        raw = json.loads(line)
        rid = raw.get("id")
        if isinstance(rid,str) and rid.startswith("fab:"):
            official[fab_label_key(raw)].add(rid)
            incoming[rid] += 1
    if any(count > 1 for count in incoming.values()):
        raise ValueError("The Fab import contains repeated official IDs.")
    source.seek(0)
    return official, provisional


def reconcile_fab_aliases(db, run, rid, raw, candidates):
    aliases = raw.get("prior_catalog_ids", [])
    if not aliases:
        return 0
    if not isinstance(aliases, list) or len(aliases) != 1 or not isinstance(aliases[0],str) or not rid.startswith("fab:") or raw.get("acquisition") != "confirmed":
        raise ValueError("Fab reconciliation requires one provisional alias and a confirmed official listing.")
    key = fab_label_key(raw)
    official, provisional = candidates
    if official[key] != {rid} or provisional[key] != {aliases[0]}:
        raise ValueError("The proposed Fab alias is not a unique match in both inventories.")
    for alias in dict.fromkeys(aliases):
        historical = db.execute("SELECT kind,name,publisher FROM resources WHERE id=?", (alias,)).fetchone()
        if not (isinstance(alias, str) and alias.startswith("fab-ui:") and historical and historical["kind"] == "product"
                and product_label(historical["name"]) == product_label(raw["name"])
                and product_label(historical["publisher"]) == product_label(raw.get("publisher"))
                and product_label(raw.get("publisher"))):
            raise ValueError("The proposed Fab alias lacks an exact title and publisher match.")
        existing = db.execute("SELECT canonical_id FROM resource_aliases WHERE alias_id=?", (alias,)).fetchone()
        if existing and existing[0] != rid:
            raise ValueError("The provisional ID already belongs to a different listing.")
        db.execute("INSERT OR IGNORE INTO resource_aliases VALUES (?,?,?,?)",
                   (alias,rid,"exact_title_and_publisher",run))
        db.execute("UPDATE resources SET active=0 WHERE id=?", (alias,))
        if not existing:
            event(db, run, alias, "alias_linked", alias, rid)
    return len(set(aliases))


def import_rows(db, args):
    run = start(db, "import:" + args.source)
    count = aliases = skipped_aliases = 0
    permitted = {"3d", "2d", "animation", "materials-vfx", "audio", "ai", "software",
                 "code-project", "package", "typography", "video", "uncategorized", "reference"}
    with args.input.open(encoding="utf-8-sig") as source:
        candidates = fab_match_candidates(db, source) if args.reconcile_fab else None
        for line in source:
            if not line.strip():
                continue
            raw = json.loads(line)
            name = raw["name"].strip()
            if not name:
                raise ValueError("a record requires a name")
            kind = args.kind or raw.get("kind")
            if kind not in {"tool", "plugin", "product", "reference"}:
                kind = "reference"
            compatibility = raw.get("compatibility")
            fmt = raw.get("formats", raw.get("format"))
            path = raw.get("path") if kind != "reference" else None
            category = raw.get("category")
            category = category if category in permitted else {"tool":"software", "plugin":"software",
                "reference":"reference", "product":"uncategorized"}[kind]
            _, subcategory, _, tags, _, projects = classify(name, name + " " + (text_value(compatibility) or ""), "tools", category)
            supplied = raw.get("id")
            ext_id = raw.get("product_id")
            local_key = path_key(path) if path and Path(path).is_absolute() else None
            if kind == "plugin" and local_key and Path(path).suffix.casefold() in {".uplugin", ".gdextension"}:
                rid = identity("file", local_key)
            elif kind == "product" and supplied:
                rid = supplied
            elif kind == "reference" and supplied and raw.get("kind") == "research_reference":
                rid = supplied
            else:
                rid = identity(kind, args.source + ":" + str(supplied or ext_id or name).casefold() + ":" +
                               (local_key or str(raw.get("version") or "")) if kind != "reference"
                               else args.source + ":" + str(supplied or name) + ":" + str(raw.get("kind")))
            if db.execute("SELECT 1 FROM resource_aliases WHERE alias_id=?", (rid,)).fetchone():
                skipped_aliases += 1
                continue
            availability = raw.get("availability") or raw.get("local_availability") or (
                "installed_evidence" if kind in {"tool", "plugin"} else "unknown")
            if availability in {"unverified", "not_verified"}:
                availability = "unknown"
            acquisition = raw.get("acquisition", "unknown")
            if acquisition in {"unverified", "not_verified", "unconfirmed"}:
                acquisition = "unknown"
            root = "import:" + args.source
            previous = db.execute("SELECT * FROM resources WHERE id=?", (rid,)).fetchone()
            if previous and previous["kind"] != kind:
                raise ValueError("An imported ID is already assigned to a different entity type.")
            fields = dict(id=rid, name=name, kind=kind, category=category,
                subcategory=raw.get("subcategory") or subcategory, description=raw.get("description"),
                publisher=raw.get("publisher") or raw.get("author"), version=text_value(raw.get("version")),
                origin=text_value(raw.get("origin")) or "unknown", url=raw.get("url") or raw.get("reference_url"),
                format=" ".join(map(str, fmt)) if isinstance(fmt, list) else text_value(fmt),
                dependencies=text_value(raw.get("dependencies")), compatibility=text_value(compatibility),
                compatibility_evidence="declared" if compatibility else None,
                path=path, acquisition=acquisition, availability=availability, size=raw.get("size"),
                installation=raw.get("installation") or raw.get("installation_state") or "unknown",
                license=text_value(raw.get("license") or raw.get("declared_license")) if kind != "reference" else None,
                evidence=text_value(raw.get("evidence")) or ("pinned_historical_reference" if kind == "reference" else None),
                verification="reference_only" if kind == "reference" else "declared_metadata",
                tags=" ".join(filter(None, (tags, text_value(raw.get("tags"))))),
                projects=text_value(raw.get("projects")) or projects, root=root,
                research_id=raw.get("research_id") or (supplied if kind == "reference" and str(supplied).startswith("LR-") else None),
                details=json_text(raw))
            if previous:
                if previous["root"] and not previous["root"].startswith("import:"):
                    for key in ("root", "size", "path", "format", "availability"):
                        fields[key] = previous[key]
                for key in ("description","publisher","version","url","format","dependencies",
                            "compatibility","compatibility_evidence","path","size","license","evidence","research_id"):
                    if fields[key] is None:
                        fields.pop(key)
                for key in ("acquisition", "availability", "installation", "origin"):
                    if fields[key] == "unknown" and key not in raw.get("replace_observation", []):
                        fields[key] = previous[key]
                fields["details"] = json_text({**json.loads(previous["details"] or "{}"), **raw})
            record(db, run, fields)
            if args.reconcile_fab:
                aliases += reconcile_fab_aliases(db, run, rid, raw, candidates)
            rights = raw.get("rights", [])
            if raw.get("declared_license") and not rights:
                rights = [{"layer": "code", "license": raw["declared_license"], "status": "declared",
                           "evidence": raw.get("evidence")}]
            for right in rights:
                if not isinstance(right, dict) or not right.get("layer"):
                    raise ValueError("each rights assertion needs a layer")
                if right.get("status") == "verified" and not (right.get("evidence") and right.get("terms_url")):
                    raise ValueError("verified rights need evidence and an exact terms URL")
                allowed = ("layer", "license", "status", "commercial", "modify", "incorporate", "redistribute",
                           "engine_limit", "ai_training", "sharing", "restrictions", "terms_url", "evidence", "checked")
                values = dict(id=rid, **{key: text_value(right[key]) for key in allowed if key in right})
                db.execute(f"INSERT OR REPLACE INTO rights({','.join(values)}) VALUES ({','.join('?' for _ in values)})",
                           tuple(values.values()))
            count += 1
    finish(db, run, imported=count, input_bytes=args.input.stat().st_size,
           fab_alias_matches=aliases, skipped_historical_aliases=skipped_aliases)


def retag(db, _args):
    run = start(db, "metadata_tags")
    targets = db.execute("""SELECT id,name,category,tags,projects FROM resources
                           WHERE active=1 AND kind IN ('file','component','package','project','tool','plugin')""")
    changed = inspected = 0
    for item in targets:
        inspected += 1
        combined = set(item["tags"].split())
        name_parts = set(words(re.sub(r"(?<=[a-z])(?=[A-Z])", " ", item["name"])))
        combined.update(tag for tag, terms in ALIASES.items() if name_parts.intersection(terms))
        target_projects = set(item["projects"].split())
        category_tags = combined | {item["category"]}
        target_projects.update(project for project, tags in PROJECTS.items() if tags.intersection(category_tags))
        tags, projects = " ".join(sorted(combined)), " ".join(sorted(target_projects))
        if (tags, projects) != (item["tags"], item["projects"]):
            db.execute("UPDATE resources SET tags=?,projects=? WHERE id=?", (tags, projects, item["id"]))
            changed += 1
    finish(db, run, classified_metadata_rows=inspected, updated_purpose_tags=changed)


def query(db, args):
    resolved_from = None
    if args.id and not args.all_states and db.execute("PRAGMA user_version").fetchone()[0] >= 3:
        alias = db.execute("SELECT canonical_id FROM resource_aliases WHERE alias_id=?", (args.id,)).fetchone()
        if alias:
            resolved_from, args.id = args.id, alias[0]
    fields = "r.id,r.name,r.kind,r.category,r.subcategory,r.availability,r.installation,r.acquisition,r.format,r.compatibility,r.parent_id"
    if args.id:
        fields = "r.id,r.name,r.kind,r.category,r.subcategory,r.description,r.publisher,r.version,r.origin,r.url," \
                 "r.research_id,r.format,r.dependencies,r.compatibility,r.compatibility_evidence,r.size," \
                 "r.acquisition,r.availability,r.installation,r.license,r.rights_class,r.verification,r.tags," \
                 "r.projects,r.verified,r.parent_id,r.archive_status"
    if args.private:
        fields += ",r.path,r.sha256,r.details,r.evidence"
    if args.license and not args.id:
        fields += ",r.license"
    where, params = ([] if args.all_states else ["r.active=1"]), []
    tokens = words(args.text or "")
    token_aliases = {term: group for group, terms in ALIASES.items() for term in terms}
    tokens = [token_aliases.get(token, token) for token in tokens]
    if tokens:
        source = "resource_search JOIN resources r ON r.rowid=resource_search.rowid"
        where.append("resource_search MATCH ?")
        params.append(" AND ".join('"' + token + '"' for token in dict.fromkeys(tokens)))
        order = "bm25(resource_search),r.id"
    else:
        source = "resources r"
        order = "r.name COLLATE NOCASE,r.id"
    for key in ("id","kind","category","availability","acquisition","parent_id","origin"):
        value = getattr(args, key)
        if value:
            where.append(f"r.{key}=?")
            params.append(value)
    if args.source_id:
        where.append("(json_extract(r.details,'$.product_id')=? OR json_extract(r.details,'$.id')=?)")
        params.extend((args.source_id, args.source_id))
    if args.engine:
        where.append("instr(lower(coalesce(r.compatibility,'')),lower(?))>0")
        params.append(args.engine)
    if args.license and args.license_status:
        predicate = ("EXISTS (SELECT 1 FROM rights t WHERE t.id=r.id AND t.status=? "
                     "AND instr(lower(coalesce(t.license,'')),lower(?))>0)")
        params.extend((args.license_status,args.license))
        if args.license_status == "pending":
            predicate = ("(" + predicate + " OR (NOT EXISTS (SELECT 1 FROM rights t WHERE t.id=r.id) "
                         "AND instr(lower(coalesce(r.license,'')),lower(?))>0))")
            params.append(args.license)
        where.append(predicate)
    elif args.license:
        where.append("(instr(lower(coalesce(r.license,'')),lower(?))>0 OR EXISTS "
                     "(SELECT 1 FROM rights t WHERE t.id=r.id AND instr(lower(coalesce(t.license,'')),lower(?))>0))")
        params.extend((args.license,args.license))
    elif args.license_status == "pending":
        where.append("(NOT EXISTS (SELECT 1 FROM rights t WHERE t.id=r.id) OR "
                     "EXISTS (SELECT 1 FROM rights t WHERE t.id=r.id AND t.status='pending'))")
    elif args.license_status:
        where.append("EXISTS (SELECT 1 FROM rights t WHERE t.id=r.id AND t.status=?)")
        params.append(args.license_status)
    for key in ("projects", "tags"):
        value = getattr(args, key)
        if value:
            where.append(f"(' '||r.{key}||' ') LIKE ? ESCAPE '\\'")
            params.append("% " + value.replace("\\","\\\\").replace("%","\\%").replace("_","\\_") + " %")
    if args.commercial_outside_unreal:
        conditions = ("t.status='verified' AND t.commercial IS 'yes' AND t.incorporate IS 'yes' "
                      "AND coalesce(t.engine_limit,'unknown') IN ('none','any_compatible')")
        where.append("EXISTS (SELECT 1 FROM rights t WHERE t.id=r.id "
                     "AND t.layer IN ('content','asset','model_weights','generated_content') AND " + conditions + ")")
        where.append("NOT EXISTS (SELECT 1 FROM rights t WHERE t.id=r.id AND NOT (" + conditions + "))")
    if args.collapsed and not args.parent_id:
        # Search exposes matching members; repeated members of the same pack occupy one result slot.
        condition = " WHERE " + " AND ".join(where) if where else ""
        order_rank = "bm25(resource_search)" if tokens else "0"
        q = (f"WITH hits AS MATERIALIZED (SELECT r.rowid AS hit,coalesce(r.parent_id,r.id) AS group_id,{order_rank} AS score "
             f"FROM {source}{condition}), first_hit AS (SELECT *,row_number() OVER (PARTITION BY group_id ORDER BY score,hit) AS position FROM hits) "
             f"SELECT {fields} FROM first_hit JOIN resources r ON r.rowid=first_hit.hit "
             "WHERE position=1 ORDER BY score,r.id LIMIT ? OFFSET ?")
    else:
        q = f"SELECT {fields} FROM {source}" + (" WHERE " + " AND ".join(where) if where else "")
        q += f" ORDER BY {order} LIMIT ? OFFSET ?"
    rows = db.execute(q, (*params, args.limit+1, args.offset)).fetchall()
    results = [dict(row) for row in rows[:args.limit]]
    if args.id and results:
        columns = "*" if args.private else "layer,license,status,commercial,modify,incorporate,redistribute,engine_limit,ai_training,sharing,restrictions,terms_url,checked"
        results[0]["rights"] = [dict(row) for row in db.execute(f"SELECT {columns} FROM rights WHERE id=?", (args.id,))]
    envelope = {"results": results, "next_offset": args.offset+args.limit if len(rows)>args.limit else None}
    if resolved_from:
        envelope["resolved_from"] = resolved_from
    print(json_text(envelope))


def tsv_cell(value):
    if isinstance(value, str):
        value = value.replace("\r", "\\r").replace("\n", "\\n").replace("\t", "\\t")
        if value.lstrip().startswith(("=", "+", "-", "@")):
            return "'" + value
    return value


@contextmanager
def atomic_text(path):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", prefix=".catalog-",
                                     dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            yield stream
            stream.close()
            temporary.replace(path)
        finally:
            stream.close()
            temporary.unlink(missing_ok=True)


REPORTS = {
    "inventario-local": """SELECT id,kind,name,category,subcategory,format,size,availability,installation,
        compatibility,parent_id,path,sha256,verified FROM resources WHERE active=1 AND
        availability IN ('local','installed_evidence','cloud_metadata','in_archive')""",
    "fab": """SELECT id,name,publisher,description,origin,url,acquisition,availability,installation,license,
        format,compatibility,dependencies,size,path,evidence,projects,details FROM resources WHERE active=1 AND kind='product'
        AND (id LIKE 'fab:%' OR id LIKE 'fab-ui:%' OR origin='Fab')""",
    "outras-plataformas": """SELECT id,name,origin,url,acquisition,availability,installation,license,format,evidence
        FROM resources WHERE active=1 AND kind='product'
        AND id NOT LIKE 'fab:%' AND id NOT LIKE 'fab-ui:%' AND origin!='Fab'""",
    "categorias": "SELECT category,subcategory,kind,count(*) AS records FROM resources WHERE active=1 GROUP BY 1,2,3",
    "disponibilidade": "SELECT kind,availability,installation,acquisition,count(*) AS records FROM resources WHERE active=1 GROUP BY 1,2,3,4",
    "licenciamento": """SELECT r.id,r.name,r.kind,coalesce(t.layer,CASE
        WHEN r.category='ai' AND r.format IN ('gguf','safetensors','ckpt','onnx','pt','pth') THEN 'model_weights'
        WHEN r.category IN ('software','code-project') THEN 'code_or_mixed'
        ELSE 'content_or_mixed' END) AS layer,coalesce(t.license,r.license) AS license,coalesce(t.status,'pending') AS status,
        t.commercial,t.modify,t.incorporate,t.redistribute,t.engine_limit,t.ai_training,t.sharing,t.restrictions,
        t.terms_url,t.evidence,t.checked,r.rights_class
        FROM resources r LEFT JOIN rights t ON t.id=r.id WHERE r.active=1 AND r.kind!='reference'""",
    "ferramentas-plugins": """SELECT id,kind,name,version,publisher,installation,format,compatibility,dependencies,
        license,evidence,path FROM resources WHERE active=1 AND (kind IN ('tool','plugin') OR category='software')""",
    "duplicatas": """SELECT d.size,d.sha256,d.paths,d.redundant_logical_bytes,r.id,r.name,r.kind,r.path
        FROM duplicates d JOIN resources r ON r.size=d.size AND r.sha256=d.sha256
        WHERE r.active=1 AND r.path IS NOT NULL""",
    "compatibilidade": """SELECT id,kind,name,category,format,compatibility,compatibility_evidence,dependencies
        FROM resources WHERE active=1 AND compatibility IS NOT NULL""",
    "oportunidades": """SELECT id,name,kind,category,subcategory,projects,tags,availability,installation,rights_class
        FROM resources WHERE active=1 AND projects!='' AND kind NOT IN ('reference','component')""",
    "cobertura": """SELECT * FROM coverage c WHERE run=(SELECT max(run) FROM coverage WHERE root=c.root)""",
    "lacunas": """SELECT * FROM scan_gaps g WHERE run=(SELECT max(run) FROM coverage WHERE root=g.root)""",
    "historico": """SELECT c.*,r.kind,r.name FROM changes c JOIN resources r ON r.id=c.id""",
    "metricas": """SELECT r.*,m.name,m.value FROM runs r LEFT JOIN metrics m ON m.run=r.run""",
    "inspecao-compactados": """SELECT id,name,format,size,archive_status,details,path FROM resources
        WHERE active=1 AND kind='package' AND size IS NOT NULL""",
    "hipoteses-de-vinculo": """SELECT 'archive_vs_file' AS relation,m.id AS first_id,r.id AS second_id,m.name AS clue,m.size
        FROM resources m JOIN resources r INDEXED BY resources_name_size ON r.size=m.size AND r.name=m.name COLLATE NOCASE
        WHERE m.active=1 AND m.kind='component' AND r.active=1 AND r.kind IN ('file','plugin')
        UNION ALL SELECT 'declared_id_multiple_versions',a.id,b.id,a.name,NULL FROM resources a JOIN resources b
        ON a.id<b.id AND a.kind=b.kind AND a.kind IN ('plugin','product','tool') AND a.origin=b.origin
        AND json_extract(a.details,'$.product_id')=json_extract(b.details,'$.product_id')
        WHERE a.active=1 AND b.active=1 AND a.version<>b.version
        UNION ALL SELECT 'common_name_archive_vs_directory',a.id,b.id,b.name,NULL FROM resources a JOIN resources b
        ON a.kind='package' AND b.kind IN ('package','project','plugin')
        AND a.size IS NOT NULL AND b.size IS NULL AND a.name=b.name||'.'||a.format COLLATE NOCASE
        WHERE a.active=1 AND b.active=1
        UNION ALL SELECT 'historical_name_and_size',ref.id,r.id,ref.research_id,r.size
        FROM resources ref JOIN resources r ON
            json_extract(ref.details,'$.historical_size_bytes')=r.size AND ref.name=r.name COLLATE NOCASE
        WHERE ref.kind='reference' AND r.kind='package' AND ref.active=1 AND r.active=1
        UNION ALL SELECT 'observed_product_local_path',p.id,r.id,p.name,r.size
        FROM resources p JOIN resources r INDEXED BY resources_path ON p.path=r.path COLLATE NOCASE
        WHERE p.kind='product' AND p.active=1 AND r.active=1 AND r.path IS NOT NULL AND r.kind IN ('plugin','file','package')""",
}


def report(db, args):
    if args.output:
        location = args.output.resolve()
        private_location(location)
        location.mkdir(parents=True, exist_ok=True)
        db.execute("BEGIN")
        for name, sql in REPORTS.items():
            output = location / (name + ".tsv")
            cursor = db.execute(sql)
            with atomic_text(output) as stream:
                writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
                writer.writerow(col[0] for col in cursor.description)
                writer.writerows([tsv_cell(cell) for cell in row] for row in cursor)
    summary = {
        "rows_by_kind": dict(db.execute("SELECT kind,count(*) FROM resources WHERE active=1 GROUP BY kind").fetchall()),
        "explicit_local_resource_rows": db.execute("SELECT count(*) FROM resources WHERE active=1 AND availability IN ('local','installed_evidence')").fetchone()[0],
        "physical_files": db.execute("SELECT count(*) FROM resources WHERE active=1 AND mtime_ns IS NOT NULL").fetchone()[0],
        "local_physical_files": db.execute("SELECT count(*) FROM resources WHERE active=1 AND mtime_ns IS NOT NULL AND availability='local'").fetchone()[0],
        "physical_bytes": db.execute("SELECT coalesce(sum(size),0) FROM resources WHERE active=1 AND mtime_ns IS NOT NULL").fetchone()[0],
        "disk_archives": db.execute("SELECT count(*) FROM resources WHERE active=1 AND kind='package' AND mtime_ns IS NOT NULL").fetchone()[0],
        "archives_by_status": dict(db.execute("SELECT coalesce(archive_status,'uninspected'),count(*) FROM resources WHERE active=1 AND kind='package' AND mtime_ns IS NOT NULL GROUP BY 1").fetchall()),
        "declared_tools_and_plugins": [dict(r) for r in db.execute("SELECT kind,installation,count(*) AS records FROM resources WHERE active=1 AND kind IN ('tool','plugin') GROUP BY 1,2")],
        "confirmed_acquisitions": db.execute("SELECT count(*) FROM resources WHERE active=1 AND kind='product' AND acquisition='confirmed'").fetchone()[0],
        "duplicate_groups_paths_bytes": list(db.execute("SELECT count(*),coalesce(sum(paths),0),coalesce(sum(redundant_logical_bytes),0) FROM duplicates").fetchone()),
        "coverage": [dict(r) for r in db.execute("SELECT substr(root,1,2) AS volume,status,count(*) AS roots,sum(directories) AS directories,sum(files_seen) AS files_seen,sum(files_indexed) AS files_indexed,round(sum(seconds),2) AS seconds FROM (" + REPORTS["cobertura"] + ") GROUP BY 1,2")],
        "metrics": [dict(r) for r in db.execute("SELECT name,sum(value) AS value FROM metrics GROUP BY name")],
        "integrity": db.execute("PRAGMA quick_check").fetchone()[0],
    }
    if args.output:
        summary_path = location / "summary.json"
        with atomic_text(summary_path) as stream:
            json.dump(summary, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    print(json_text(summary))


def register_commands(sub):
    importing = sub.add_parser("import")
    importing.add_argument("--source", required=True)
    importing.add_argument("--kind", choices=("tool","plugin","product","reference"))
    importing.add_argument("--input", type=Path, required=True)
    importing.add_argument("--reconcile-fab", action="store_true")
    importing.set_defaults(handler=import_rows, write=True)
    classification = sub.add_parser("retag", help="Enrich existing purpose tags from indexed metadata.")
    classification.set_defaults(handler=retag, write=True)
    searching = sub.add_parser("query")
    searching.add_argument("text", nargs="?")
    for name in ("id","kind","category","availability","acquisition","origin","tags","projects","parent-id","source-id","engine","license"):
        searching.add_argument("--" + name)
    searching.add_argument("--license-status", choices=("pending","declared","verified","stale"))
    for name in ("private","all-states","collapsed","commercial-outside-unreal"):
        searching.add_argument("--" + name, action="store_true")
    searching.add_argument("--offset", type=int, choices=range(0, 2147483647), metavar="NONNEGATIVE", default=0)
    searching.add_argument("--limit", type=int, choices=range(1, 501), metavar="1..500", default=15)
    searching.set_defaults(handler=query, write=False)
    reports = sub.add_parser("report")
    reports.add_argument("--output", type=Path)
    reports.set_defaults(handler=report, write=False)


if __name__ == "__main__":
    main()
