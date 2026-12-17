#!/usr/bin/env python3
"""Re-auditoria de upstream: confere cada objeto do catálogo contra o GitHub.

    python3 tools/check_upstream.py write                 # escreve data/inventory/upstream-reaudit-<hoje>.tsv
    python3 tools/check_upstream.py write --date 2026-11-28
    python3 tools/check_upstream.py          # imprime na tela
    python3 tools/check_upstream.py snapshot --input fontes.tsv --output checkpoint.json

Faz só leitura pública (`gh api`, sem credencial pessoal, sem clone). Registra
existência, branch padrão, SHA atual, licença declarada pela API, data do último
push, se o objeto mudou desde a versão analisada e — desde 2026-11-28 — duas colunas
novas: `commits_desde` (quantos commits entraram desde a `Última verificação` do
relatório, com teto de uma página de 100) e `release_mais_nova` (`tag@data`). Isso
existe porque 36 dos 61 objetos não têm SHA no cabeçalho: sem `commits?since`, a
conferência deles seria muda. Não altera nenhum relatório:
a atualização de `Última verificação` é decisão humana.
"""
from __future__ import annotations

import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# A data sai do argumento `--date` ou de hoje; o nome do arquivo é o registro.
DATE = dt.date.today().isoformat()
OUT = os.path.join(ROOT, "data/inventory/upstream-reaudit-%s.tsv" % DATE)

EXTRA = {
    "ai-memory": "akitaonrails/ai-memory",
    "cloudflare-security-audit-skill": "cloudflare/security-audit-skill",
    "freellmapi": "tashfeenahmed/freellmapi",
    "rescript-lang": "rescript-lang/rescript",
    "routerhub": "routerhubSI/litellm",
}
# Onde a pasta usa outro nome que o repositório analisado.
NOTE = {"artcraft": "pasta 'artcraft', upstream storytold/photocraft"}
# Slugs cujo upstream veio de `Fonte oficial` (URL), não de `owner/repo@sha` no campo
# `Fontes` — sem SHA registrado, então só existência e movimento são conferíveis.



def last_check() -> dict[str, str]:
    """Janela da conferência: a data em que cada objeto foi visto pela última vez.

    Lida primeiro de `catalog/catalog.tsv` (que é gerado e só muda quando a propagação
    roda) e só depois do cabeçalho. A ordem importa: `Última verificação` é justamente a
    linha que esta rodada atualiza, e medir "commits desde" a data que ela passou a conter
    daria uma janela de horas — circular, e o número sai falso. O catálogo dá a janela que a
    base tinha registrada antes da varredura.
    """
    out: dict[str, str] = {}
    cat = os.path.join(ROOT, "catalog/catalog.tsv")
    if os.path.exists(cat):
        with open(cat, encoding="utf-8") as fh:
            head = fh.readline().rstrip("\n").split("\t")
            if "objeto" in head and "ultima_verificacao" in head:
                i, j = head.index("objeto"), head.index("ultima_verificacao")
                for line in fh:
                    c = line.rstrip("\n").split("\t")
                    if len(c) > max(i, j):
                        m = re.search(r"\d{4}-\d{2}-\d{2}", c[j])
                        if m:
                            out[c[i]] = m.group(0)
    for p in sorted(glob.glob(os.path.join(ROOT, "repositories/*/REPORT.md"))):
        slug = os.path.basename(os.path.dirname(p))
        text = open(p, encoding="utf-8").read()[:3000]
        for fld in ("Última verificação", "Data"):
            # A célula pode começar com texto ("2026-11-25 · `gh api …`" ou "**2026-11-25** · …"),
            # então a data é procurada em qualquer ponto da linha, não só depois do `|`.
            line = re.search(r"^\|\s*\*?\*?%s\*?\*?\s*\|[^\n]*" % fld, text, flags=re.M)
            m = re.search(r"\d{4}-\d{2}-\d{2}", line.group(0)) if line else None
            if m:
                out.setdefault(slug, m.group(0))   # o catálogo já registrado vence o cabeçalho
                break
    return out


def gh(args: list[str]) -> str:
    try:
        return subprocess.run(["gh"] + args, capture_output=True, text=True, timeout=60).stdout
    except subprocess.TimeoutExpired:
        return ""


# Prefixos de URL do GitHub que não são repositórios.
NOT_A_REPO = ("orgs", "topics", "teams", "sponsors", "settings", "features", "about", "collections")


def resolve(text: str, slug: str) -> tuple[str, str, str]:
    """(upstream, sha, como foi resolvido) — escada de resolução, medida no cabeçalho.

    O `owner/repo@sha` do campo `Fontes` é o único que traz commit junto; um `owner/name@sha`
    achado no **corpo** do relatório é outra coisa (ex.: `actions/checkout@…` dentro de um
    workflow citado) — foi o que uma conferência anterior confundiu, e o `nota` abaixo existe
    para a origem do nome ficar legível na saída.
    """
    head = text[:3000]
    for line in head.split("\n"):
        if not line.startswith("| Fontes") and not line.startswith("| Versão analisada"):
            continue
        m = re.search(r"`([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)@([0-9a-f]{7,40})", line)
        if m and m.group(1) not in NOT_A_REPO:
            return f"{m.group(1)}/{m.group(2)}", m.group(3), "por `Fontes` (com SHA)"
    m = re.search(r"^\|\s*Nome\s*\|\s*`?([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)`", head, flags=re.M)
    if m and m.group(1) not in NOT_A_REPO and not m.group(2).endswith((".app", ".com", ".dev")):
        return f"{m.group(1)}/{m.group(2)}", "", "por `Nome` (sem SHA no cabeçalho)"
    m = re.search(r"github\.com/(?!%s)([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:[?#/]|\s|\||$)"
                  % "|".join(NOT_A_REPO), head)
    if m:
        return f"{m.group(1)}/{m.group(2)}", "", "por `Fonte oficial` (URL, sem SHA)"
    if slug in EXTRA:
        return EXTRA[slug], "", "por `EXTRA` (mapeamento manual desta ferramenta)"
    return "", "", "sem upstream único (org, serviço ou paisagem)"


def objects() -> dict[str, tuple[str, str, str]]:
    out: dict[str, tuple[str, str, str]] = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "repositories/*/REPORT.md"))):
        slug = os.path.basename(os.path.dirname(p))
        out[slug] = resolve(open(p, encoding="utf-8").read(), slug)
    return out


def main() -> int:
    global OUT
    args = sys.argv[1:]
    if args[:1] == ["snapshot"]:
        from upstream_snapshot import main as snapshot_main

        return snapshot_main(args[1:])
    for i, a in enumerate(args):
        if a == "--date" and i + 1 < len(args):
            OUT = os.path.join(ROOT, "data/inventory/upstream-reaudit-%s.tsv" % args[i + 1])
    ult = last_check()
    rows = [["pasta", "upstream", "existe", "branch", "sha_analisado", "sha_atual",
             "mudou", "licenca_api", "pushed_at", "arquivado", "estrelas", "nota",
             "commits_desde", "release_mais_nova"]]
    for slug, (repo, sha, how) in objects().items():
        print(f"  {slug} …", end="", flush=True, file=sys.stderr)
        if not repo:
            rows.append([slug, "—", "sem-upstream-unico", "", sha[:12], "", "—", "", "", "", "", how, "", ""])
            continue
        raw = gh(["api", f"repos/{repo}"])
        try:
            meta = json.loads(raw) if raw.strip() else {}
        except json.JSONDecodeError:
            meta = {}
        if not meta or meta.get("message"):
            rows.append([slug, repo, "NAO", "", sha[:12], "", "", "", "", "", "",
                         "; ".join(x for x in ("API: " + str(meta.get("message", "sem resposta")), how) if x),
                         "", ""])
            continue
        branch = meta.get("default_branch", "")
        cur = ""
        if branch:
            j = gh(["api", f"repos/{repo}/commits/{branch}", "--jq", ".sha"])
            cur = j.strip()
        lic = (meta.get("license") or {}).get("spdx_id") or "SEM_LICENCA_DETECTADA"
        mudou = "SIM" if sha and cur and not cur.startswith(sha[:7]) else ("nao" if sha else "sem-sha")
        pushed = (meta.get("pushed_at") or "")[:10]
        # `commits?since=<nossa última verificação>`: mede movimento mesmo sem SHA
        # registrado. A API devolve no máximo uma página (100) — "100" quer dizer ≥100.
        since = ""
        if ult.get(slug):
            j = gh(["api", f"repos/{repo}/commits?since={ult[slug]}T00:00:00Z&per_page=100",
                    "--jq", "length"])
            since = j.strip() if j.strip().isdigit() else ""
        rel = gh(["api", f"repos/{repo}/releases/latest", "--jq",
                  '((.tag_name // "?") + "@" + ((.published_at // "")[0:10]))'])
        rel = rel.strip() if rel.strip() and "@" in rel else ""
        print(f" {mudou}", file=sys.stderr)
        rows.append([slug, repo, "SIM", branch, sha[:12], cur[:12], mudou, lic,
                     pushed, "SIM" if meta.get("archived") else "nao",
                     str(meta.get("stargazers_count", "")),
                     "; ".join(x for x in (NOTE.get(slug, ""), how) if x),
                     since, rel])
    text = "\n".join("\t".join(r) for r in rows) + "\n"
    if "write" in sys.argv:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        open(OUT, "w", encoding="utf-8").write(text)
        print(f"escrito: {os.path.relpath(OUT, ROOT)} ({len(rows) - 1} objetos)")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
