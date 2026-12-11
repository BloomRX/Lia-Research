"""Fetch and verify seven selected files from the official Free Game Assets APIs."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from email.parser import Parser
from subprocess import run
from tempfile import TemporaryDirectory
from urllib.parse import urljoin, urlsplit, urlunsplit

API_3D = "https://3d-api.freegameui.net/v1/assets"
API_UI = "https://api.freegameui.net/assets"
SAMPLES = (
    ("model-detail", f"{API_3D}/model/anime-axe-kit", ("glb", "fbx_zip")),
    (
        "material-detail",
        f"{API_3D}/material/wood-birch-plywood-edge-exposed-shelf-300mm-variable-ply-clear-lacquer",
        ("engine_zip",),
    ),
    (
        "decal-detail",
        f"{API_3D}/decal/concrete-wall-aged-combo-moss-crack-waterstain-restaurant-overlay-114022",
        ("image",),
    ),
    ("sky-detail", f"{API_3D}/skybox/realistic-dusk-alien-planet-volcanic", ("image",)),
    ("ui-detail", f"{API_UI}/ic_achievement_quest-retry-sword-loop", ("svg", "png")),
)
HOSTS = {"3d-api.freegameui.net", "api.freegameui.net", "cdn.freegameui.net"}
LIMIT_FILE = 12 * 1024**2
LIMIT_TOTAL = 32 * 1024**2


def verify_url(url):
    parsed = urlsplit(url)
    if (
        parsed.scheme != "https"
        or parsed.hostname not in HOSTS
        or parsed.port not in (None, 443)
        or parsed.username is not None
        or parsed.password is not None
    ):
        raise ValueError("URL fora das origens oficiais")
    return parsed


def fetch(url, limit, accept):
    with TemporaryDirectory(prefix="lia-fga-") as temporary:
        headers = Path(temporary) / "headers"
        body = Path(temporary) / "body"
        for _ in range(3):
            verify_url(url)
            result = run(
                [
                    "curl", "--silent", "--show-error", "--proto", "=https",
                    "--max-time", "25", "--max-filesize", str(limit), "--fail",
                    "--header", f"Accept: {accept}", "--header", "Accept-Encoding: identity",
                    "--dump-header", str(headers), "--output", str(body),
                    "--write-out", "%{http_code}", url,
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            raw_headers = headers.read_text(encoding="iso-8859-1") if headers.exists() else ""
            last = raw_headers.rstrip().replace("\r\n", "\n").split("\n\n")[-1]
            parsed = Parser().parsestr(last.partition("\n")[2])
            if result.returncode:
                retry_after = parsed.get("Retry-After")
                limit_note = f", Retry-After {retry_after}" if retry_after else ""
                raise RuntimeError(f"Requisição oficial falhou (HTTP {result.stdout}, curl {result.returncode}{limit_note})")
            status = result.stdout.strip()
            if status.startswith("3") and parsed.get("Location"):
                url = urljoin(url, parsed["Location"])
                continue
            if status != "200":
                raise ValueError(f"Resposta inesperada HTTP {status}")
            data = body.read_bytes()
            length = parsed.get("Content-Length")
            if len(data) > limit or (length is not None and len(data) != int(length)):
                raise ValueError("Tamanho recebido fora do limite ou divergente do HTTP")
            return data, {
                "content_type": parsed.get("Content-Type"),
                "content_length": int(length) if length is not None else None,
                "etag": parsed.get("ETag"),
            }
        raise ValueError("Limite de redirecionamentos em host oficial excedido")


def sample_files(meta, roles):
    if "files" in meta:
        found = {f["role"]: f for f in meta["files"] if f.get("downloadable")}
        for role in roles:
            item = found[role]
            name = item["filename"]
            if name in (".", "..") or "/" in name or "\\" in name or ":" in name:
                raise ValueError("Nome de arquivo inesperado")
            yield role, name, item["download_url"], item["size"], item["sha256"]
    else:
        for role in roles:
            yield role, f"{meta['name']}.{role}", meta[f"{role}_url"], None, None


def observe(root, cached_meta=None, expected=None):
    downloaded = root / "downloads"
    downloaded.mkdir(parents=True, exist_ok=True)
    if expected:
        approved = json.loads(expected.read_text(encoding="utf-8"))
        pinned = {
            (record["asset_id"], record["role"]): record["sha256_observed"]
            for record in approved["files"]
        }
    else:
        pinned = {}
    files, assets = [], []
    seen_bytes = 0
    for label, endpoint, roles in SAMPLES:
        if cached_meta:
            meta = json.loads((cached_meta / f"{label}.json").read_text(encoding="utf-8"))
        else:
            body, _ = fetch(endpoint, 512 * 1024, "application/json")
            meta = json.loads(body)
        asset_id = meta.get("id", meta.get("name"))
        requested_id = endpoint.removeprefix(API_3D + "/") if endpoint.startswith(API_3D + "/") else endpoint.rsplit("/", 1)[1]
        if asset_id != requested_id:
            raise ValueError("O detalhe retornou outra identidade")
        if meta.get("license") != "CC0-1.0":
            raise ValueError(f"Licença declarada mudou em {asset_id}")
        assets.append({
            "id": asset_id,
            "name": meta["name"],
            "metadata_url": endpoint,
            "updated_at": meta.get("updated_at"),
            "created_at": meta.get("created_at"),
            "declared_license": meta["license"],
            "tags": meta.get("tags"),
            "category": meta.get("category"),
            "asset_type": meta.get("kind") or meta.get("asset_type"),
            "meta": meta.get("meta"),
            "nine_slice": meta.get("nine_slice"),
        })
        for role, name, url, size, checksum in sample_files(meta, roles):
            if expected and (asset_id, role) not in pinned:
                raise ValueError(f"A amostra {asset_id}/{role} diverge do recibo")
            limit = min(LIMIT_FILE, LIMIT_TOTAL - seen_bytes)
            if limit <= 0 or (size is not None and not 0 < size <= limit):
                raise ValueError(f"Arquivo {name} fora do orçamento")
            if (asset_id, role) in pinned and checksum and pinned[(asset_id, role)] != checksum:
                raise ValueError(f"O provedor mudou a revisão de {asset_id}/{role}")
            if any(record["filename"] == name for record in files):
                raise ValueError(f"Nome duplicado no conjunto selecionado: {name}")
            target = downloaded / name
            if target.exists():
                if target.is_symlink() or target.stat().st_size > limit:
                    raise ValueError(f"Arquivo local inesperado: {name}")
                data, headers = target.read_bytes(), {}
            else:
                data, headers = fetch(url, limit, "*/*")
            hash_observed = sha256(data).hexdigest()
            if checksum and hash_observed != checksum:
                raise ValueError(f"SHA-256 diverge para {name}")
            if size is not None and len(data) != size:
                raise ValueError(f"Tamanho diverge para {name}")
            if (asset_id, role) in pinned and pinned[(asset_id, role)] != hash_observed:
                raise ValueError(f"Hash local diverge do recibo de {name}")
            if not target.exists():
                with target.open("xb") as output:
                    output.write(data)
            parsed = verify_url(url)
            files.append({
                "asset_id": asset_id,
                "role": role,
                "filename": name,
                "download_reference": urlunsplit(parsed._replace(query="", fragment="")),
                "bytes_observed": len(data),
                "bytes_declared_by_api": size,
                "sha256_observed": hash_observed,
                "sha256_declared_by_api": checksum,
                "http": headers or None,
            })
            seen_bytes += len(data)
    return {"assets": assets, "files": files, "bytes_observed_total": seen_bytes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("--expected", type=Path, help="Recibo publicado para fixar os hashes")
    parser.add_argument("--cached-meta", type=Path, help="Pasta opcional com as cinco respostas oficiais já colhidas")
    opts = parser.parse_args()
    result = observe(opts.scratch, opts.cached_meta, expected=opts.expected)
    print(json.dumps(result, ensure_ascii=False, indent=2))
