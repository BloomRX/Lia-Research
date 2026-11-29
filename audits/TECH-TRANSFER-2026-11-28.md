# Consolidação tecnológica e transferência para os produtos — 2026-11-28

| Campo | Valor |
|---|---|
| Data | 2026-11-28 |
| Rodada | consolidação das **Rodadas 01, 02 e 03** da `BloomRX/Lia-Research#1` em oportunidades por frente |
| Fonte primária | issue #1 (*Triagem de workflows de IA de 3D, Live2D, Godot e agentes*), lida inteira nesta sessão via `fetch_page` em 2 chunks (body de 9.523 caracteres, 0 comentários, estado `open`) |
| Fontes próprias | `catalog/catalog.tsv` (61 × 18) · 61 dossiês em `repositories/` · 6 `projects/*/INDEX.md` · 4 documentos em `ecosystem/` · `audits/REAUDIT-2026-11-28.md` · `RESEARCH-INDEX.md` §1/§3/§4/§6 · `decisions/PENDING/` (12) |
| Fontes externas | `gh api` em **15 objetos** públicos citados pela issue — metadados, releases/tags e **conteúdo de 7 arquivos lidos**: `LICENSE` de `PixelArtistry-Split-Character`, `PixelArtistry-UltraTex`, `toyxyz_RGBMocap`, `facebookresearch/meshflow`, `JannisX11/blockbench`, o `Cargo.toml` do `rtk-ai/rtk` e o §`License` do `README.md` do `PixelArtistry-UltraTex`. 1 caminho tentado devolveu 404 (`godot-collective/gltf-all-in-one`). Nenhuma releitura de código-fonte, nenhum clone, nenhuma execução |
| O que foi verificado | cobertura de cada nome citado na base (`grep -rliE` sobre `*.md`); existência, branch padrão, `pushed_at`, licença pela API, releases/tags, estrelas, contribuidores e presença de `LICENSE` nos 15 objetos; as tabelas de lacuna e de conferência de cada projeto |
| O que **não** foi verificado | conteúdo interno (código, testes, docs técnicas) dos 15 objetos — só metadados e os 7 arquivos acima (lidos em 6 objetos, mais a ausência conferida no 7º); **nenhum** número das rodadas foi reexecutado aqui — os ~15 valores de ensaio desta síntese são `REPORTED` da issue, executados na máquina do dono em Linux |
| Escopo | **pesquisa apenas**: nenhum produto foi modificado; nenhuma adoção; nenhum material privado, `J:\CleanRoom` ou pacote proprietário foi solicitado |
| Status | CURRENT |
| Saída | este digest + fila de triagem em §7 → **5 itens** novos em `RESEARCH-BACKLOG.md` §5 (16–20), **6** lacunas novas em `RESEARCH-INDEX.md` §6, linha da rodada no `README.md` e em `audits/README.md` |

> **O que é isto.** Para cada frente: o que o produto já tem, onde a lacuna é real, qual referência
> pública autorizada se aplica, se a saída é **reutilizar**, **adaptar** ou **desenvolver**, com requisito
> verificável, critério de aceite, encaminhamento experimental e o risco de licença/dependência.
> **O que não é.** Não é adoção (decisão do dono, `MISSION.md` §3), não é especificação de produto e
> não é novo catálogo. A implementação é dos agentes implementadores.

---

## 1. Duas contagens que definem o resto do documento

### 1.1 A camada "o que existe no mundo" já está fechada — não se refaz

| Estrutura existente | O que já entrega | Estado medido |
|---|---|---|
| `catalog/catalog.tsv` + `tools/build_catalog.py` | 61 objetos × 18 colunas com `pin`, `licenca`, `estado_pesquisa`, `divergencia_upstream` | em dia |
| `tools/check_upstream.py` + `audits/REAUDIT-2026-11-28.md` | varredura dos 61 ponteiros (commit + release + licença) | 61/61 · 29 dossiês com seção `## Reavaliação de ponteiro — 2026-11-28` |
| `tools/validate.py` + `tools/test_validate.py` | as **18** checagens do validador (títulos, segredos, diretórios, tamanho, caminhos, links, IDs, relatórios, índice, catálogo, testes, decisões, digests, caches, contagens, licenças, órfãos, vencidas) e os 78 testes | verdes antes desta rodada |
| `data/inventory/` (12 arquivos) | bruto de cada varredura: `license-matrix.tsv`, `upstream-reaudit-2026-11-28.tsv` (61 × 14), `provenance-2026-11-20.tsv`, `skills-provenance.tsv`, `corpus-manifest.tsv`, `provider-tasks.tsv`, `artcraft-automation-surface.tsv` e 3 `.tsv.gz` do corpus | números vêm daqui, não de memória |
| `data/testing/test-log.tsv` | ensaio com pin e comando de reprodução | **56 registros** (`wc -l` = 57 com o cabeçalho) · **36 `object_id` distintos** contra **61 dossiês** |
| `ecosystem/CROSS-PROJECT-CAPABILITIES.md` | matriz *capacidade → onde já existe → onde falta* + duplicações que custam manutenção | ponto de partida de toda frente abaixo |
| `ecosystem/SHARED-TECHNOLOGY-MAP.md` | hardware de referência: Windows 11 x64, Ryzen 5 5500, **RX 580 8 GB (gfx803)**, 16 GB RAM, backend viável **Vulkan**; restrições Windows-first, offline parcial, desktop sempre ativo | **toda proposta tem de caber aqui** |
| `governance/INVESTIGATION-PROTOCOL.md` | Etapas 0/A–E, credibilidade de fonte, ensaio reproduzível, regra anti-duplicação, parcimônia documental (`DR-0019` §4.6) | vigente |
| `decisions/PENDING/` (12 DRs) | as decisões que **já esperam o dono**: `DR-0001` licenciamento de Skills · `DR-0004` destino do ZIP do Studio · `DR-0007` Skills duplicadas · `DR-0008` matriz de risco R0–R3 · `DR-0009` retenção de log de auditoria · `DR-0011/0012` registro e instalação de MCP · `DR-0013` parecer sobre GPL | **a transferência aponta para elas em vez de criar mecanismos novos** |

### 1.2 A camada "o que as rodadas tocaram" não tem registro por objeto

Contagem por termo sobre `--include="*.md"` no repositório inteiro:

| Termo citado pela issue | Arquivos | Linhas | Leitura honesta |
|---|---:|---:|---|
| `Pixal3D` | **0** | 0 | sem registro |
| `MeshFlow` | **0** | 0 | sem registro |
| `SkinTokens` | **0** | 0 | sem registro |
| `rtk` / `RTK` | **0** | 0 | sem registro |
| `MoCapAnything` | **0** | 0 | sem registro |
| `RGBMocap` · `RGB MoCap` | **0** | 0 | sem registro |
| `AStarGrid2D` | **0** | 0 | sem registro |
| `Blockbench` | **0** | 0 | sem registro |
| `GLTFExporter` | **0** | 0 | sem registro |
| `gltf-transform` | **0** | 0 | sem registro |
| `tiktoken` · `o200k` | **0** | 0 | sem registro |
| `PixelArtistry` | 1 | 1 | só o nome na lista do §3 do INDEX do Forge — sem dossiê |
| `UltraTex` | 1 | 1 | idem (`yiboz2001/UltraTex`) |
| `Motion2MixamoRig` | 1 | 1 | idem |
| `MagmaDev` | 4 | 4 | **autoria de vídeo** em `cross-project/character-creation/*` e `CORE-LOOP-MAGMADEV.md`, nunca objeto técnico |
| `Stefan 3D` | 1 | 2 | idem (`repositories/mr-mak-workspace/REPORT.md`) |
| `alethe` | **29** | 59 | cobertura real: `LR-LIC-003` auditoria de proveniência, `LR-CMP-005` e a duplicação tripla em `CROSS-PROJECT-CAPABILITIES.md` §3 |
| `godot` (a engine das provas) | 15 | 47 | aparece como **dependência** de outros objetos; `grep -niE godot RESEARCH-INDEX.md` devolve **0 linhas** nos 61 |

**Consequência.** Não havia dossiê a atualizar, e escrever 11 dossiês às pressas violaria a parcimônia
documental (`DR-0019` §4.6: linha em inventário acima de dossiê). A entrega correta é **esta síntese de
transferência** + a **fila** de §7. As conclusões dos vídeos já estão destiladas na base (pipelines de
`cross-project/character-creation/`, `CORE-LOOP-MAGMADEV.md`); o que falta são os **objetos técnicos
nomeados**, que viram fila, não texto.

**Dedupe cumprido.** `yiboz2001/UltraTex`, `MaxLiu22/Motion2MixamoRig`,
`pixelartistry/PixelArtistry-Animated-Characters`, `nanocle/Charakuru`, `hyz317/HairDeck`,
`ahujasid/mcp-for-blender`, `zju3dv/GVHMR`, `vchoutas/smplx`, `nv-tlabs/kimodo`, `link-ding/doll-studio`
estão na lista do §3 do INDEX do Forge com a regra *"nenhum deles foi re-pesquisado nesta fundação — e não
deve ser, sem motivo novo"*. O motivo novo que as rodadas dão é **ensaio executado**, não catálogo: por isso
aparecem aqui como encaminhamento, e não como dossiê.

---

## 2. Frente A — Lia Forge

### A.1 Capacidades que já existem

| Capacidade | Onde | Estado |
|---|---|---|
| 49 capacidades de produção registradas | `shared/capabilities/registry.mjs` (contado em `CROSS-PROJECT-CAPABILITIES.md` §2) | 16 `implemented` · 5 `partial` · 5 `proposed` · **24 `planned` nunca implementadas** |
| Servidor MCP próprio | `scripts/spriteforge-mcp.mjs`, servidor `lia-forge`, 10 tools | `CONFIRMED` por código |
| Ordem de composição **como portão** | `configs/layer-map.json` + `scripts/inspect_layers.py` (`LR-FORGE-025` §6) | já é gate: `neck` atrás de `face`, expressões atrás de `front hair` |
| Fixture negativa obrigatória | `configs/motion-qa-contract.json` §6 — `motion-qa --negative-fixture` **tem de falhar** | formato de gate que a casa já pratica |
| Limites de arte declarados | `docs/quality-gates.md` ("uma camada não representa duas profundidades") | contrato, não gosto |
| Contrato de bundle com manifesto | `LR-FORGE-025` §5/E9: `run-manifest.json` com `schemaVersion`, `producer`, `input.sha256`, revisão do motor e `artifacts[]` com `bytes` + `sha256` | **já especificado** — é o "contrato funcional de asset" pedido |
| Proveniência de asset por versão | `DR-0021 (proposto)` = adotar `schemaVersion: 3` de proveniência, descrito em `LR-LIC-004` §10, dono Forge | aberto, aguardando o dono |
| Rig/expressão a partir de imagem | `LR-FORGE-025` (still2rig, MIT, 179/180 testes rodados na casa) e `LR-FORGE-024` (animama-avatar-converter: validador de pré-requisitos + reparo de esqueleto + CLI) | executados |
| Camada de textura/UV/retopo | `LR-FORGE-017`, `LR-FORGE-018`, `LR-FORGE-019` | triagem `PARCIAL`, `UNVALIDATED` no hardware do dono |
| Cabelo como código de artigo | `LR-FORGE-021` (`hyz317/HairDeck`): 106 testes, **28 rodam sem GPU**, peso com `sha256` e licença ao lado | o melhor precedente de "geração viável aqui" |
| Blender assistido | `LR-FORGE-005` (digest Blender + MCP) e o dossiê `mcp-for-blender` | pesquisado |
| Efeitos/sprites 2D | `LR-FORGE-004` (244 efeitos pixel art), `LR-AGENT-010` (pacote ArtCraft) | pesquisado |
| Padrão de fluxo para verificação visual | `LR-FORGE-009` (`live2d-add-motion-sample-web-ui`): o valor é **gerador + validador independente + verificação visual headless + Definition of Done** | é o modelo da "revisão visual automatizada" |
| Custo de tokens declarado por Skill | `docs/TOKEN_COST.md` do `img2threejs` (citado no INDEX do Forge): ~80k–180k tokens por objeto, **declaradamente estimativa, não benchmark** | já existe formato; falta generalizar |

### A.2 Lacunas reais

| # | Lacuna | Evidência |
|---|---|---|
| A-L1 | O contrato de bundle existe como **especificação de terceiro**, não como saída do Forge: nada produz o `run-manifest.json` ao lado do GLB, e o buraco conhecido (`artifacts: []` passou no import como `verified: true`, reproduzido 3× em `LR-FORGE-025` §5/R4) não tem teste na casa | `grep` de `run-manifest` nos produtos não é escopo daqui; na base, só o dossiê |
| A-L2 | **Receita declarativa multibackend não é capacidade implementada** — é o que as 24 `planned` significam | A.1, linha 1 |
| A-L3 | A **divergência de triangulação por backend** (achado da issue) não tem registro, gate nem vocabulário | 0 arquivos |
| A-L4 | Benchmark de render no hardware do usuário: **`BLOCKED`** declarado no INDEX do Forge e em `RESEARCH-INDEX.md` §6 (linha "Benchmarks de GPU na RX 580", `LR-HW-001` §6); o INDEX do Forge conclui *"image-to-3D de qualidade não roda em RX 580 8 GB"* | já medido como restrição, não como tarefa |
| A-L5 | 10 de 13 documentos de pesquisa do projeto fora de `main` (risco de perda) | INDEX do Forge §5 |
| A-L6 | `LR-FORGE-010` (`mcp-for-blender`) está **9 commits atrás** com 4 releases não lidas; `LR-FORGE-013` (`anymachine`) tem o commit analisado **fora da história** do `main` (fila 15) | `audits/REAUDIT-2026-11-28.md` §2/§7 |

### A.3 Referências públicas autorizadas (15 sondados; os 12 do Forge abaixo)

| Objeto | `pin`/empurrão | Licença pela API | ★ | Nota que muda a decisão |
|---|---|---|---:|---|
| `TencentARC/Pixal3D` | `master` @ 2026-09-01 | **MIT** (`LICENSE` 1.065 B) | 2.700 | "[SIGGRAPH 2026] Pixal3D: Pixel-Aligned 3D Generation from Images" · **2 contribuidores, 0 releases, 0 tags** → pin só por commit |
| `pixelartistry/PixelArtistry-Pixal3D-Multiview` | `main` @ 2026-11-27 | **MIT** | 34 | "Free local ComfyUI workflow: one prompt to a 4-view turnaround sheet" · 1 contribuidor |
| `pixelartistry/PixelArtistry-Split-Character` | `main` @ 2026-11-27 | API diz **NOASSERTION**; o `LICENSE` (1.447 B) é **MIT com escopo declarado** | 26 | lido: cobre **só os arquivos autorais** (instalador, `pa_helper.py`, docs e `workflows`); "Third-party node packs and models used by the workflows are not included here and keep their own licenses" |
| `pixelartistry/PixelArtistry-UltraTex` | `main` @ 2026-11-27 | API **NOASSERTION**; `LICENSE` = MIT parcial (1.377 B) | 66 | §`License` do `README.md` **lido**: código UltraTex e node pack de `visualbruno` = MIT; **node pack de `MostAadTech` = GPL-3.0 desde v2.0** (antes MIT); **`FLUX.2 Klein base 9B` (e os GGUF) sob a `FLUX Non-Commercial License v2.1`** da Black Forest Labs; **as saídas** podem ser usadas inclusive comercialmente, exceto para treinar modelo concorrente; **rodar o modelo** é não-comercial |
| `yiboz2001/UltraTex` | `main` @ 2026-10-07 | **MIT** | 171 | repo oficial do método — **licença do código ≠ licença dos pesos** |
| `facebookresearch/meshflow` | `main` @ 2026-09-02 | API **NOASSERTION**; o `LICENSE` (11.485 B) lido é a **“FAIR Noncommercial Research License” v1 (26-05-2026)** com a *FAIR Acceptable Use Policy* incorporada | 533 | "Repository for the CVPR 2026 paper MeshFlow Efficient Artistic Mesh Ge…" · **não comercial confirmado na origem** · VRAM é por configuração (issue) |
| `Aero-Ex/ComfyUI-SkinTokens` | `main` @ 2026-08-29 | **MIT** | 89 | sem descrição no repo; 2 contribuidores; só existe registro porque a issue citou |
| `MaxLiu22/Motion2MixamoRig` | `main` @ 2026-10-24 · release `v0.1.8` @ 2026-10-24 | **Apache-2.0** (11.357 B) | 2.090 | "Retarget human motion from video to an Adobe Mixamo-rigged 3D character" |
| `toyxyz/toyxyz_RGBMocap` | `main` @ 2026-11-27 · release `unreal-rgbmocap-connect-v0.5.0` @ 2026-11-20 | API **NOASSERTION**; o `LICENSE` (1.753 B) lido é **MIT** ("Copyright (c) 2026 RGB MoCap contributors") | 3.922 | "Native **Windows** video motion capture with ExMR, FlowHMR and GVHMR"; as tags apontam para **Unreal** (`unreal-metahuman-connect-v0.4.0`, `unreal-live-link-win64-v0.5.1`) |
| `AniMotionLab/MoCapAnythingV2` | `main` @ 2026-09-14 | **sem licença em lugar nenhum** — conferido por três vias: 404 em `contents/LICENSE`, raiz sem arquivo de licença (`README.md`, `package.json`, `src/`, `public/`, configs) e **`package.json` sem campo `license`** | **2** | 2 contribuidores, TypeScript, `version: "0.0.0"` → maturidade baixíssima. Não é pendência a esclarecer: **a obrigação não existe na origem** |
| `JannisX11/blockbench` | `master` @ 2026-11-25 · release `v5.2.2` @ 2026-10-08 | **GPL-3.0** (cabeçalho do `LICENSE.MD` lido: "GNU GENERAL PUBLIC LICENSE Version 3") | 6.261 | 50 contribuidores, 693 issues abertas — editor maduro |
| `godotengine/godot` | `master` @ 2026-11-26 | **MIT** | 120.983 | é de onde vêm `GLTFExporter` e `AStarGrid2D` usados nas provas — **0 linhas no índice da casa** |

### A.4 Reutilizar × adaptar × desenvolver

| Saída | Itens |
|---|---|
| **Reutilizar** | o ensaio já feito (Blender 4.3.2 → 2 GLB → conferência headless no Godot 4.7.2 de altura, 3 malhas, 2 materiais e UV0) como **validador padrão de saída do Forge**; `three.js` r187 (coberto em `LR-STUDIO-013`) como segundo backend; `godotengine/godot` `GLTFExporter` como saída de teste; Blockbench como **aplicação externa**; o padrão de gate de `LR-FORGE-009` (gerador + validador independente + verificação visual headless + DoD) |
| **Adaptar** | o `run-manifest.json` de `LR-FORGE-025` (A.1) acrescido do bloco de geometria `{dimensoes, posicao, nomes, materiais, uv0, contagem_malhas}`; a "receita declarativa" como **entrada do `spriteforge-mcp.mjs` que já existe**, não um serviço novo; `configs/layer-map.json` como precedente de formato para "ordem/portão" de exportação; a decisão `DR-0021 (proposto)` como casa do `schemaVersion` |
| **Desenvolver (mínimo)** | (i) *harness de divergência por backend* — mesmo GLB em three.js e Blender, comparado por triângulos/UV/nomes, com reporte numérico; (ii) checagem mínima do manifesto: **presença obrigatória por camada**, que é exatamente o buraco `artifacts: []` documentado |
| **Não desenvolver** | geração multiview própria; retopologia própria (a casa já tem `LR-FORGE-017/018/019`); editor de malha (Blockbench); servidor MCP novo (o `lia-forge` tem 10 tools e a lacuna é **execução de teste**, não superfície); aquisição manual de pesos (usar `LR-FORGE-006` de aquisição de arquivos grandes e o formato `sha256` + licença ao lado de `LR-FORGE-021`) |

### A.5 Requisitos funcionais

- **RF-A1** — Uma receita declarativa roda em `three` e `blender` a partir da mesma entrada e produz a mesma
  contagem de vértices, malhas e materiais **dentro do mesmo SO**; *método:* diff do JSON de contrato.
- **RF-A2** — Todo GLB exportado vem com o manifesto `{schemaVersion, producer, input.sha256, engine_rev,
  artifacts[] + geometria}`; **ausência do manifesto ou `artifacts: []` é falha de build**, não aviso (fecha A-L1).
- **RF-A3** — O import headless reporta **a divergência de triangulação com números** e o teste fica vermelho até
  decisão; é vetado "normalizar" a divergência.
- **RF-A4** — Toda capacidade do `registry.mjs` passa a exigir `evidence: <arquivo#linha>`; as 24 `planned` sem
  evidência continuam declaradamente não implementadas.
- **RF-A5** — Artefato editável preservado (`.blend` com camadas, projeto do editor, PSD por parte): a trilha
  Image-to-PSD da issue (6 camadas com nomes, ordem e RGBA) entra como teste de round-trip.
- **RF-A6** — Nenhum workflow que dependa de pesos não comerciais pode ser promovido a `implemented` sem linha
  `HARDWARE:` e `LICENÇA-PESOS:` preenchidas.

### A.6 Critérios de aceite

1. em **Windows**, 4 GLB (2 variantes × 2 backends) passam nos 6 checks do contrato — a issue só provou Linux;
2. a divergência de triangulação aparece numerada no relatório e derruba o build;
3. `Lia.bat` build+test verde no branch do produto com o manifesto no pipeline;
4. round-trip de um `.blend` editável sobrevive a exportar/reimportar sem perder camadas (caso `docs/quality-gates.md`);
5. `grep` final: zero `implemented` em capacidade sem `evidence`;
6. cada ensaio vira linha em `data/testing/test-log.tsv` com pin e comando — sem isso, o número continua `REPORTED`.

### A.7 Encaminhamentos experimentais

| ID | Ensaio | Condição |
|---|---|---|
| **EXP-A1** | Repetir em **Windows** o ensaio Blender 4.3.2 → GLB → Godot 4.7.2 headless com os 6 checks, na entrada normal do produto | é a pendência explícita da Rodada 01(a); a casa já tem o análogo no Studio (§C.1, "validação aberta") |
| **EXP-A2** | Porta de import: um script que chama os dois backends e compara byte-estabilidade do GLB dentro do mesmo SO | Linux reproduziu bytes; Windows é a variável |
| **EXP-A3** | Medir `Pixal3D` de 4 vistas e `MeshFlow` em **GPU alugada**, só para qualidade/VRAM por configuração | nunca na RX 580 (A-L4, `LR-HW-001`); método de `LR-CMP-003`/`LR-BENCH-001` |
| **EXP-A4** | Executar os 28 testes sem GPU de `LR-FORGE-021` como **sonda do formato** "geração que roda aqui" | CPU-only, material sintético |
| **EXP-A5** | Amostra sintética em `Motion2MixamoRig` `v0.1.8` para separar as 5 camadas da issue: **preparação de arte · rig · expressões · animação · assistência de runtime** | Mixamo é serviço (ver A.8) |

### A.8 Licenças, dependências e limitações

- **Blockbench é GPL-3.0**: usar como app externo é o caminho; linkar no produto exige parecer — e a casa **já
  tem o precedente** de `DR-0013` (parecer sobre GPL do Mister Download Manager). Não repetir o raciocínio do zero.
- **MeshFlow**: o `LICENSE` **foi lido** e é a **“FAIR Noncommercial Research License” v1** (26-05-2026), com a
  *FAIR Acceptable Use Policy* incorporada ao contrato. **Estado: não comercial confirmado na origem** — serve como
  leitura de método, não como peça do Forge. A API do GitHub `NOASSERTION` aqui **erraria** o rótulo: mais um caso
  para o método de `LR-LIC-006` (ler o arquivo, não o badge).
- **UltraTex — afirmação da issue confirmada na origem, com nuance que muda o encaminhamento.** O §`License` do
  `README.md` do `PixelArtistry-UltraTex` diz: MIT só para os arquivos autorais; **`FLUX.2 Klein base 9B` (e os GGUF)
  sob a `FLUX Non-Commercial License v2.1` da Black Forest Labs**, portanto **rodar o modelo** é uso não comercial;
  **o node pack do `MostAadTech` é GPL-3.0 desde a v2.0** (antes MIT); e **as texturas de saída** podem ser usadas
  "para qualquer fim, inclusive comercial", **exceto** treinar modelo concorrente do FLUX. Consequência objetiva para
  o Forge: a *geração* não é produto, mas o *formato do pipeline* (multi-view 2K, packing, ajustes) é documentável e
  as **saídas já produzidas** por um ensaio local não ficam interditadas — registrar a distinção em cada ensaio, porque
  ela é o tipo de linha que se perde. O repo oficial `yiboz2001/UltraTex` declara apenas "This code is released under
  the MIT License": **nada sobre pesos**.
- **`MoCapAnythingV2`**: sem licença **em nenhum lugar** (raiz, `contents/LICENSE`, campo `license` do
  `package.json`, README) — verificação feita nesta rodada, então não é pendência a abrir: é **objeto sem licença**.
  ★2, 2 contribuidores, `version: "0.0.0"` → **não incorporar**; no máximo sinal de tendência.
- **`toyxyz_RGBMocap`**: Windows-nativo e **MIT no `LICENSE`** (a API marcava `NOASSERTION`); o obstáculo não é
  licença, é o **encaixe**: as releases são **Unreal/Live Link** (`unreal-rgbmocap-connect-v0.5.0`,
  `unreal-metahuman-connect-v0.4.0`, `unreal-live-link-win64-v0.5.1`) — Godot não é alvo declarado.
- **`Charakuru`** (`LR-FORGE-020`): licença que **cobra por faturamento** — qualquer pipeline de personagem que o
  use precisa de leitura de contrato antes de produto.
- `godotengine/godot` é MIT, mas a **documentação** tem licença própria: parafrasear, não transcrever.
- **Mixamo é serviço da Adobe** → esbarra na restrição *offline parcial* do mapa de tecnologia.
- Pesos grandes: registrar com `sha256` + licença ao lado, como `LR-FORGE-021` faz; o asset de conta descartável
  que cai em host fora da allowlist do sandbox continua `BLOCKED` (padrão aprendido em rodadas anteriores).

---

## 3. Frente B — Lia Agent Hub

### B.1 Capacidades que já existem

| Capacidade | Onde | Estado |
|---|---|---|
| Auditoria de licença e proveniência de Skills | `LR-LIC-001` + `LR-LIC-003` (`projects/lia-agent-hub/skills/AIRI-AND-ALETHE-PROVENANCE.md`: 22 + 28 skills, 50 `SKILL.md` lidos, nenhum payload executado) | `CONFIRMED` por leitura direta |
| Handoff com **aprovação por projeto** | `projects/lia-agent-hub/INDEX.md` §7 (2026-11-27): o contrato vive na skill | vigente |
| Handoff com a rodada three.js | §8 (2026-11-28) | vigente |
| Modelo de registro e política de instalação de MCP | `DR-0011`, `DR-0012` (PENDING) | decisão do dono, já redigida |
| Auditoria de Skill **como contrato** | `LR-AGENT-016` (`bytedance/deer-flow`: 4 schemas, waiver com `file_sha256` + expiração) e `LR-STUDIO-010` (`NVIDIA/SkillEvaluator`, gate em 3 níveis) e `LR-CMP-004` (dois validadores sobre 173 pacotes: o que um gate verifica e o que escapa) | três materiais lidos, nenhum aplicado |
| Onde mora a licença de uma Skill | `LR-AGENT-017` (`anthropics/skills` + `claude-plugins-official` + tópico `skill-creator`) | `CONFIRMED` |
| Versionamento de Skill | `LR-AGENT-018` (`obra/superpowers`: 15 Skills de processo, 12 manifests de runtime sincronizados por `.version-bump.json`) | precedente público |
| Carregamento progressivo de contexto | `LR-STUDIO-013`: `llms.txt` + 836 páginas de API em Markdown **geradas e testadas** pelo three.js | é o formato a copiar, não a inventar |
| Memória multi-harness | `LR-AGENT-011` (`akitaonrails/ai-memory`, MIT, `ADAPT`) e `LR-AGENT-007` (digest de memória); `LR-AGENT-019` (`MemPalace` 3.12.0) e `LR-MCP-005` (`mcpvault`: 18 ferramentas medidas, 11 em `--read-only`, denylist, `patch_note`) | medidos |
| Permissões e auditoria | `LR-SEC-002` (runtime de agente), `LR-SEC-001` (credenciais/fronteira de confiança), `DR-0009` (retenção de log de auditoria) | material pronto |
| Gates da casa | `tools/validate.py` (18 checagens) e `tools/test_validate.py` (78 testes) | verdes |

### B.2 Lacunas reais

Os nove gaps do INDEX do Hub, lidos hoje (todos **abertos por construção** — fechá-los é implementação no Hub):

| Gap | Situação | Onde a transferência encosta |
|---|---|---|
| **E-1** licença detectada só por arquivo na raiz | **aberto, afeta 47 skills** | `LR-AGENT-017` (onde mora a licença) + `DR-0001` |
| E-2/E-3 perfil de agente e skillsets não modelados | abertos | `LR-AGENT-016` (schemas) |
| **E-4** manifesto de workflow inexistente | aberto; **a proposta já existe** como `LR-AGENT-009` e `DR-0020 (proposto)` | lote, checkpoint e retomada entram aí — não é sistema novo |
| E-5 duplicação de Skill não resolvida | `DR-0007` | ver "duplicação tripla" abaixo |
| E-6 Skills fora de `main` não detectadas pelo catálogo | aberto | `tools/build_catalog.py` já varre a base; falta o do projeto |
| **E-7** sem validação de segurança de Skill importada | aberto | `LR-STUDIO-010` + `LR-CMP-004` + `DR-0012` |
| E-8 proveniência de asset dentro de Skill não modelada | aberto | `LR-LIC-002`/`LR-LIC-004` |
| **E-9** sem versionamento semântico de Skill | aberto | `LR-AGENT-018` (`.version-bump.json`) |

Duas lacunas que o INDEX do Hub **não** lista e que a transferência expôs:

| # | Lacuna | Medição |
|---|---|---|
| B-L10 | **Nenhuma medição de custo de token por skill** na casa | `tiktoken`/`o200k` = 0 arquivos; existe apenas o formato `docs/TOKEN_COST.md` do `img2threejs`, declarado estimativa |
| B-L11 | **Duplicação tripla de contrato de orquestração**: `lia-agent-orchestration` (Project) ≈ `multi-agent-orchestration` (Model-Lab) ≈ `alethe` (terceiro) — "três contratos concorrendo" | `CROSS-PROJECT-CAPABILITIES.md` §3 + `DR-0007` |

### B.3 Referências públicas

| Objeto | Medido nesta rodada (`gh api`) | Leitura |
|---|---|---|
| `rtk-ai/rtk` | `develop` @ **2026-11-28** · release `v1.2.1` @ 2026-11-19 · ★ **88.065** · **1.748** issues abertas · 215 contribuidores · Rust · licença pela API `Apache-2.0` · descrição oficial: "CLI proxy that reduces LLM token consumption by 60-90% on common dev c…" | é **ferramenta de bancada de desenvolvimento** (tem `install.sh`, `Formula` para Homebrew, `hooks/`, `plugin/`, `proxy/` como daemon **fora** do workspace, `DISCLAIMER.md`, `.semgrep.yml`) — não é biblioteca nem runtime |
| — a licença real do RTK | `Cargo.toml` lido: *"Two crates, one binary. `rtk` (Apache-2.0) is the CLI; `engine` (BUSL-1.1) is `rtk-engine`, the pure compression core the CLI LINKS — so the shipped `rtk` binary contains BUSL-1.1 code, and `engine/LICENSE` carries an Additional Use Grant covering production use as part of that binary"* | **dual-license**. O mesmo arquivo registra o custo: `libsqlite3-sys`/`rusqlite 0.34` **pinados à mão em dois lockfiles** ("Do not bump one alone"). A casa tem método para isso: `LR-LIC-006` |
| — divergência não reconciliada | release `v1.2.1` vs `[package] version = "0.49.0"` na `develop` | **declarado não verificado**: exige leitura de `CHANGELOG.md` antes de qualquer pin |
| `Kc1t/alethe-orchestrate-skill` | `main` @ 2026-11-04 · criado 2026-10-19 · ★ **184** · **MIT** · 0 releases · 3 contribuidores | "Agent skill that orchestrates Codex, Claude Code, Antigravity, Kimi an…" — é a skill pública de um sistema que **a casa já auditou** (`LR-LIC-003`) e cuja duplicação está no `DR-0007` |
| `openai/tiktoken` | `main` @ 2026-11-08 · ★ 19.734 · **MIT** | a régua `o200k_base` com que as rodadas mediram; mede **tokens**, não custo nem latência |
| Alternativas já na casa (para não reinventar) | `LR-AGENT-015` (`goose`), `LR-AGENT-016` (deer-flow), `LR-AGENT-018` (superpowers), `LR-AGENT-019` (mempalace), `LR-RAG-001` (ragflow, 3.549 `.go`), `LR-MODEL-001`/`002`/`005` (catálogo, arquitetura neutra de provider, matriz capability × provider com 54 providers lidos) | recuperação seletiva de contexto, roteamento e custo **já têm material** |

### B.4 Reutilizar × adaptar × desenvolver

| Saída | Itens |
|---|---|
| **Reutilizar** | RTK como **binário externo na bancada de quem desenvolve** (compressão da saída de comando) — o único papel que dá para decidir com a licença em mãos; `tiktoken` como régua de medição, nunca como runtime de produto; `llms.txt` + páginas geradas (`LR-STUDIO-013`) como modelo de carregamento progressivo |
| **Adaptar** | a política de compressão do RTK — compactar **preservando alerta, erro, exit code e hash do original** — como regra do Hub (o fixture da issue, 35.630 → 357 bytes, é o caso de teste); `hooks/` do RTK como referência de formato de gancho; o checkpoint que reexecuta **só o item corrompido** vira requisito do manifesto `LR-AGENT-009`; `confirm: true` como JSON Schema + `tools_integrity` (`LR-MCP-004`) como modelo de aprovação por execução; o vocabulário `Grant/Lease/AuditRecord` de `LR-SEC-005` (`DR-0022 (proposto)`) em vez de vocabulário novo |
| **Desenvolver (mínimo)** | (i) medição de **custo de token por skill** (B-L10) na carga real da casa; (ii) fechar E-4 escrevendo o manifesto que **já está proposto** (`LR-AGENT-009`) com lote + checkpoint + retomada; (iii) consolidar a duplicação tripla em **um** contrato — decisão do dono no `DR-0007`, a casa só entrega a matriz de comparação |
| **Não desenvolver** | runtime multiagente próprio; proxy de compressão próprio (a própria issue mostra que a compactação isolada ajuda menos em carga heterogênea — 70.212→26.520 — o que é argumento para **política**, não para produto novo); gateway de provider (há `LR-MODEL-001/002/005`); sistema de memória (há `LR-AGENT-007/011/019` e `DR-0009`) |

### B.5 Requisitos funcionais

- **RF-B1** — Toda skill publicada pelo Hub tem `license_provenance` **por arquivo** (não só raiz) e um
  `token_cost` medido com `encoding` e modelo declarados. *Aceite:* 47/47 skills do gap E-1 reclassificadas
  com evidência ou com `PENDENTE` explícito.
- **RF-B2** — Compactação reversível para auditoria: o log original fica retido com `sha256`; o hash é exigido
  em todo aceite.
- **RF-B3** — Nenhuma regra de compactação descarta `exit code`, linha de erro ou marcador de alerta.
  *Método:* fixture com alerta+erro+exit code ≠ 0 e asserção de presença nos três.
- **RF-B4** — Manifesto (`LR-AGENT-009`) define lote, checkpoint por item e retomada: interromper no item *k*
  ⇒ reexecutar **só** *k*.
- **RF-B5** — Carregamento progressivo tem `pin` próprio por skill (fecha E-9) e passa pelo gate de segurança
  (E-7) com o formato de waiver com `file_sha256` + expiração de `LR-AGENT-016`.
- **RF-B6** — Multiagente só existe sobre **um** contrato de delegação (B-L11/`DR-0007`); permissões e
  aprovação continuam as do §7 do INDEX do Hub e do `DR-0012`.

### B.6 Critérios de aceite

1. redução de tokens medida **na carga real da casa** (saída de `tools/build_catalog.py --check`, `tools/validate.py`,
   `tools/test_validate.py` e um `git diff` grande), com número e comando no `test-log.tsv`;
2. teste de perda zero: alerta, erro, exit code e hash preservados em 100% das execuções;
3. comparação entre duas famílias de modelo com **scaffold, orçamento, prazo, variantes interrompidas, builds e
   avaliação independente idênticos** — sem paridade, o resultado é `INVALID` (é o desenho da issue);
4. checkpoint provado por injeção de falha em 1 item de um lote de N;
5. `tools/build_catalog.py` e `tools/validate.py` verdes com os campos novos;
6. RTK **não** entra no catálogo nem no produto até alguém ler `engine/LICENSE`, `DISCLAIMER.md` e reconciliar
   `v1.2.1` ↔ `0.49.0`.

### B.7 Encaminhamentos experimentais

| ID | Ensaio | Observação |
|---|---|---|
| **EXP-B1** | Medir com `tiktoken` `o200k_base` o custo das 3 rotinas da casa e a variação com saída compactada | só medição; nenhuma instalação de terceiro |
| **EXP-B2** | Matriz de custo por skill: mesma tarefa com 3 skills do Hub | vira TSV novo em `data/inventory/` (nome a definir no backlog) |
| **EXP-B3** | Protótipo **dentro desta casa** do manifesto E-4: lote + checkpoint + hash em script Python, sem tocar no Hub | menor risco, mede ganho antes do produto |
| **EXP-B4** | Ler `Kc1t/alethe-orchestrate-skill` (MIT) e extrair o formato de contrato de delegação, para a matriz do `DR-0007` | fonte pública, licença limpa |
| **EXP-B5** | RTK na bancada de quem desenvolve, **depois** de EXP-B4/leitura de licença | decisão de uso é do dono |

### B.8 Licenças, dependências e limitações

- **BUSL-1.1 no `rtk-engine`**: o binário distribuído contém código BUSL com *Additional Use Grant* para uso em
  produção **como parte daquele binário**. Não afirmar compatibilidade com redistribuição embutida — estado
  `PENDENTE`, resolvido com `LR-LIC-006`.
- Custo operacional do RTK: Rust + `rusqlite` + `libsqlite3-sys` pinado à mão em dois lockfiles — se um dia
  houvesse embed, isso vira manutenção da casa.
- ★88.065 e 1.748 issues abertas são métricas auto-relatadas: sinalizam escala, não qualidade (padrão da casa).
- `tiktoken` é MIT, mas mede só tokens; todo número derivado precisa de `encoding` + versão do modelo.
- `Kc1t/alethe-orchestrate-skill`: 3 contribuidores, 0 releases, 9 semanas de vida → **referência de formato,
  não dependência**; e o `alethe` que a casa auditou tem outro responsável — não confundir os dois.
- A base **não** mede custo monetário nem latência de provider; `LR-MODEL-005` é a matriz a usar para isso.

---

## 4. Frente C — Lia Studio

### C.1 Capacidades que já existem

| Capacidade | Onde | Estado |
|---|---|---|
| Licença do payload | `LICENSE` na raiz = **MIT** ("Copyright (c) 2026 BloomRX e colaboradores da Lia Studio", 1.539 B) | **superada** a lacuna "sem LICENSE" |
| Validadores de terceiros no payload | `docs/licenses/CLAUDE-CODE-GAME-STUDIOS-MIT.txt`, `docs/licenses/MR-MAK-WORKSPACE-MIT.txt` | registro feito |
| Suíte própria | Linux 2026-11-26: `verify_alpha.py --part 1..10` verdes (314 testes + 8 pulados), `test_project_cli.py -q` 21, `test_creation.py -q` 23 | **executado pelo Studio, não por nós** (INDEX §6) |
| Evidência Windows | `docs/windows-evidence/windows-check-20261126T004322Z-a4f81556.json`: partes 1–6 e 8 **PASS**; **7, 9 e 10 FAIL** (`godot/unreal/unity_on_path: false`, 7 chaves `not_tested`) | **validação aberta** — é onde o EXP-A1 pousa |
| Superfície three.js | `LR-STUDIO-013` (r187; `llms.txt`, 836 páginas geradas; `npm run build` 6/6 byte-idêntico; `test-unit` `BLOCKED` por falta de Chromium) | medido |
| Workspace multiagente | `LR-STUDIO-012` (`mr-mak-workspace`, MIT + `img2threejs` Apache-2.0): formato de handoff por arquivo (objetivo, estado, decisões, arquivos, passos) auditado no §2; `img2threejs` com 1.416 testes e `docs/TOKEN_COST.md` | `TESTED`, `ADAPT`; vendoring quebrou o campo `version:` (§13) |
| Design system | `UI-UX-DESIGN-SYSTEM` (fonte única; `LR-UI-004`, `LR-UI-005`, `DR-0023 (proposto)`) | vigente |
| Personagem/engino | `LR-STUDIO-007` (síntese de criação de personagem), `LR-STUDIO-001` (`l0ng-ai/openidea`, `REFERENCE_ONLY`) | pesquisado |

### C.2 Lacunas reais (com as retificações de 2026-11-26 aplicadas)

| # | Lacuna | Estado correto hoje |
|---|---|---|
| C-L1 | **Validação estrutural/funcional de nível gerado não existe como teste** — há geração, não há oráculo | `AStarGrid2D` = 0 arquivos na base |
| C-L2 | **9 dos 10 MCPs/apps de three.js nunca foram executados** (só o exemplo oficial do MCP Apps rodou; entre Skills, apenas `img2threejs`) | `NOT_RUN` declarado em `LR-STUDIO-013` §14.5 |
| C-L3 | Triagem `OpenDots`/`OpenBot` nunca concluída | `PENDENTE` desde 2026-10-17 |
| C-L4 | ZIP de terceiros versionado | **retificado**: o arquivo versionado é `docs/Mr-Mak-Skills-Free.zip` com **3.352.656 B** (`docs/pacote-agentes.zip` 15.652 B); "9,9 MB" é o **extraído**; proveniência estabelecida (tags v0.4.14→v0.5.0, 764 arquivos); resta gravar tag + `sha256` no aviso e decidir reempacotar (`DR-0004`) |
| C-L5 | "16 skills sem licença" | **retificado**: **0** `SKILL.md` na `main` (só `.agents/skills/README.md`); a autoria migrou para o Agent Hub |
| C-L6 | Coordenação de vários agentes sem implementação (formato auditado em `LR-STUDIO-012` §2) | aberto |
| C-L7 | Fronteira Studio↔Forge com dois documentos concorrentes; integração do editor com o contrato e o runtime ainda não validada | `CONFLICTING` |

### C.3 Referências públicas

| Referência | Uso legítimo |
|---|---|
| `godotengine/godot` (MIT, `master` @ 2026-11-26) | `AStarGrid2D`/`AStar2D` para conectividade e custo de caminho; `GLTFExporter` e import headless para validar o contrato do Forge. **Não há objeto da engine no índice (0 linhas)** — é fila, não adoção |
| ensaio da issue (Rodada 03) | oráculo Python × `AStarGrid2D` concordando em **130 casos** (spawn bloqueado, percurso só diagonal) — formato de *property test*, não de snapshot |
| `MaxLiu22/Motion2MixamoRig` (Apache-2.0, `v0.1.8`) | ponte animação → engine, separando mocap de assistência de runtime |
| o que **não** é referência nova | `LR-AGENT-006` (Skills e MCP vistos pelo Studio), `LR-MCP-002` (panorama MCP no ecossistema), `DR-0011`/`DR-0012` (registro e instalação de MCP) — a política de MCP do Studio já tem casa |

### C.4 Reutilizar × adaptar × desenvolver

| Saída | Itens |
|---|---|
| **Reutilizar** | o import headless já exercitado na issue (altura, 3 malhas, 2 materiais, UV0 por asset) como validador padrão de todo asset que vem do Forge; a suíte `verify_alpha.py` como carroceria onde o teste de nível entra; os validadores abertos `LR-AGENT-016`/`LR-STUDIO-010` para os smoke tests de MCP |
| **Adaptar** | o oráculo da issue como *property test* no gerador real do Studio (mesma seed, motor versionado no relatório); a política de "cobertura de topologia **não** é playtest" vira frase obrigatória do relatório; o formato de handoff de `LR-STUDIO-012` §2 vira implementação de C-L6 |
| **Desenvolver (mínimo)** | runner de teste de gameplay objetivo (alcance, caminho, custo, tempo até resolução) — nenhuma das referências públicas faz isso para o fluxo do Studio; e o smoke test que falta aos 9 MCPs (C-L2) |
| **Não desenvolver** | pathfinding (é `AStarGrid2D` da engine); importador GLB próprio; validador de assets paralelo (é o contrato do Forge, §A); sistema de registro de MCP (já é `DR-0011`) |

### C.5 Requisitos funcionais

- **RF-C1** — Todo nível gerado publica `{seed, versao_da_engine, casos, conectados, rejeitados, tempo_de_resolucao}`;
  gerar sem relatório é falha.
- **RF-C2** — Divergência engine × oráculo é **falha de build**, nunca aviso.
- **RF-C3** — Assets entram pelo contrato RF-A2; o Studio reporta o motivo da rejeição com o hash do artefato.
- **RF-C4** — Cada um dos 10 MCPs/apps tem *smoke test* gravado ou estado `UNEXECUTED` no INDEX — proibido
  presumir funcionamento.
- **RF-C5** — O ZIP de terceiros sai do versionamento ou vira registro com `tag` + `sha256` no aviso, no formato
  que `DR-0004` já descreve.
- **RF-C6** — Relatório declara o que **não** cobre (topologia ≠ playtest; `not_tested` no JSON Windows é exemplo
  do formato certo).

### C.6 Critérios de aceite

1. os 130 casos da issue reproduzidos no gerador **real**, com seed declarada e divergência numerada;
2. um caso de *spawn bloqueado* e um de *percurso só diagonal* viram testes permanentes;
3. `pin` da engine e da receita registrados em cada relatório, com `--check` da casa verde;
4. zero asset importado sem contrato e zero MCP sem estado explícito;
5. as partes 7, 9 e 10 da evidência Windows **deixam de ser `FAIL`** ou passam a ter motivo documentado por chave;
6. linha nova em `data/testing/test-log.tsv` para cada um dos itens acima.

### C.7 Encaminhamentos experimentais

| ID | Ensaio |
|---|---|
| **EXP-C1** | Porta Windows do ensaio Blender→GLB→Godot headless (6 checks) dentro do fluxo real do Studio — mesmo eixo que fecha as partes 7/9/10 (`godot_on_path: false`) |
| **EXP-C2** | *Property test* de conectividade: 200 níveis, oráculo Python × `AStarGrid2D`, relatório com divergência |
| **EXP-C3** | Smoke test dos 10 MCPs/apps com captura nomeada `studio-<caso>-<pin>.png` |
| **EXP-C4** | `Motion2MixamoRig` `v0.1.8` em amostra sintética: o que é engine, o que é serviço Adobe |

### C.8 Licenças, dependências e limitações

- Godot é MIT; documentação sob licença própria (parafrasear).
- Mixamo = serviço Adobe → conflita com *offline parcial*; registrar como dependência externa, não como capacidade.
- As skills que o Studio consumia saíram do payload (C-L5): o risco de licença migrou para o Hub (E-1) e continua
  coberto pelo `DR-0001`.
- `RGBMocap` é **MIT no `LICENSE`** (a API marcava `NOASSERTION`), mas **Windows/Unreal-first** nas releases — o
  obstáculo é o encaixe com Godot, não a licença.
- `test-unit` do three.js exige Chromium; no sandbox é `BLOCKED` e assim permanece até outra máquina.

---

## 5. Frente D — Lia Desktop (Lia-Project / Stage)

### D.1 Capacidades que já existem

| Capacidade | Onde | Estado |
|---|---|---|
| Stack desktop | **Electron** (Lia-Project), com Tauri/Rust estudado em `openidea`; evidência `ADR-0001` de runtime desktop | `CONFIRMED` por doc do projeto |
| Memória implementada em código | `lia/core/src/memory/{contracts,store,context}.ts` + `lia/core/test/memory-store.test.ts` (1.355 / 8.791 / 2.132 / 6.811 B), **presentes na `main` e lidos como código** | **existe contrato** — a transferência é sobre checkpoint/retomada, não sobre "criar memória" |
| Voz supervisionada | `LR-VOICE-001` (stack PT-BR), `LR-VOICE-003` (`VoiceStudio`: **931 testes**, 262/262 pins em SHA, `AGPL-3.0-only` + `LICENSE-NOTICE.md`), `LR-VOICE-004` (`openwhispr`: transcrição local com allowlist de rede), `LR-VOICE-005` (`pipecat`) e `LR-SEC-003` (auditoria de segurança de STT) | pesquisado e, em parte, testado |
| Avatar expressivo | `LR-UI-006` (`raymond-van/animama`: Electron + FastAPI, avatar VRM/Three.js, **24 emoções persistentes**, memória Markdown) e `LR-FORGE-024` (conversor VRChat→VRM com validador de pré-requisitos e reparo de esqueleto) | material lido na origem |
| Live2D | `LR-FORGE-009` (padrão de fluxo) + a restrição documentada da casa: `.motion3.json` é autoral por JSON **sem** Cubism Editor, e **Cubism Core ≠ Cubism Web Framework**, `pixi-live2d-display` (MIT) ≠ MediaPipe (Apache-2.0 + `POSE-LICENSE`) | `CONFIRMED` no changelog (linhas 1373–1382) |
| Automação e fronteiras | `LR-AGENT-008` (fronteiras de automação), `LR-SEC-002`, `DR-0009` (retenção de log), `DR-0010` (câmera por padrão?) | material pronto |
| Desktop sempre ativo / idle | `LR-HW-002` (pesquisa de recurso de runtime) | medido |
| Skills do projeto | **21 `SKILL.md` na `main`, 1 com `LICENSE`** (`alethe/LICENSE`, 1.069 B) → restam 20 sem | **retificado** em 2026-11-26 |
| Gates de fronteira entre processos | `LR-FORGE-022` (`parallel-code`): o **gate de IPC** (manifesto + allowlist) que o Studio não tem; agentes em worktrees | lido |
| Anúncio supervisionado de eventos | ensaio da issue: **7 casos sintéticos** passaram em opt-in, dedupe, exclusão de payload e aviso de aprovação; **áudio e integração pendentes** | `REPORTED` |

### D.2 Lacunas reais

| # | Lacuna | Evidência |
|---|---|---|
| D-L1 | O gancho de eventos não foi ligado ao runtime real nem ao Hub (só 7 casos sintéticos; áudio pendente) | issue, Rodada 01(d) |
| D-L2 | **Recuperação de atividade por checkpoint não modelada** — o contrato de memória existe, o ponto de retomada não | depende de E-4 (`LR-AGENT-009`) |
| D-L3 | **Percepção visual**: o índice §6 diz `NOT RUN` ("Visão/multimodal como tema próprio", `RESEARCH-ROADMAP.md` R-4) e o INDEX do Model Lab registra `sem pesquisa dedicada de visão/multimodal (diretório não criado)` | lacuna declarada, não inferida |
| D-L4 | Nenhum catálogo validado no hardware: **44 catalogados, 0 medidos** (`LR-MODEL-004`), critério de "validado" em `DR-0014` | aberto |
| D-L5 | Autonomia sem orçamento: a casa tem fronteiras (`LR-AGENT-008`) e permissões propostas (`LR-SEC-005`/`DR-0022`), mas **não tem limite de tokens/tempo/custo por tarefa** | B-L10 do lado da Desktop |
| D-L6 | 20 `SKILL.md` sem licença no payload | `DR-0001` |
| D-L7 | ~300 MB de download do embedder para busca vetorial local (`sqlite_exact` do `MemPalace` não elimina) | `RESEARCH-INDEX.md` §6, `LR-AGENT-019` |

### D.3 Referências públicas

| Referência | Aplicação |
|---|---|
| `LR-FORGE-022` (gate de IPC: manifesto + allowlist) | o padrão de fronteira que a Desktop precisa — **já lido pela casa**, é implementação no produto |
| `LR-MCP-004` (`confirm: true` como JSON Schema + `tools_integrity`) | aprovação por execução com verificação de integridade, sem inventar formato |
| `LR-AGENT-016` (auditoria de Skill como contrato, waiver com `file_sha256` + expiração) | portão do que a Desktop executa em nome do usuário |
| `LR-AGENT-011` / `LR-AGENT-019` / `LR-MCP-005` | memória de trabalho, retomada e `patch_note` como registro auditável |
| `LR-SEC-001`/`LR-SEC-002`/`LR-SEC-009` (credenciais, runtime de agente, fila de triagem GHSA do chatwoot) | permissões e auditoria |
| `LR-VOICE-003`/`004`/`005` e `LR-UI-006` | voz e avatar — o que já está medido, inclusive 931 testes e as 24 emoções persistentes |
| `rtk-ai/rtk` (`hooks/`) e `Kc1t/alethe-orchestrate-skill` (MIT) | na **bancada de dev** da Desktop (reduzir ruído antes do modelo; contrato de delegação) — não no payload |
| `LR-MCP-001` (`ha-mcp`, MIT, `ADAPT`) e `DR-0003` | automação residencial supervisionada — a base tem **26 arquivos** mencionando o objeto |

### D.4 Reutilizar × adaptar × desenvolver

| Saída | Itens |
|---|---|
| **Reutilizar** | a memória já em `lia/core/src/memory/`, a voz supervisionada, o `Lia.bat`/`pnpm workspaces` para CI local, e o contrato de gancho da issue (opt-in, dedupe, exclusão de payload, aviso de aprovação) |
| **Adaptar** | o contrato de gancho para o fluxo **Hub → Desktop** (o Hub cataloga e autoriza; a Desktop executa e anuncia); o gate de IPC de `LR-FORGE-022` como fronteira de tool-call; `Grant/Lease/AuditRecord` (`LR-SEC-005`, `DR-0022`) como vocabulário das permissões |
| **Desenvolver (mínimo)** | (i) **orçamento de autonomia** por tarefa (`max_tokens`, `max_tempo`, `max_chamadas`) com pausa para aprovação — o item que nenhuma referência cobre; (ii) retomada de atividade sobre o contrato de memória existente (D-L2); (iii) expressividade de avatar autoral em JSON, sem depender de Cubism Core |
| **Não desenvolver** | framework de memória (há `LR-AGENT-007/011/019` + código no produto); orquestrador multiagente (ver §B.4); pipeline de visão do zero **antes** de abrir o tema `R-4`; adaptador residencial (é `DR-0003`) |

### D.5 Requisitos funcionais

- **RF-D1** — Todo evento supervisionado declara `opt-in`, `dedupe` por chave, `exclusao_de_payload` e
  `aviso_de_aprovacao`; os 7 casos sintéticos viram testes no runtime real **com áudio**.
- **RF-D2** — Orçamento de autonomia com pausa e aprovação ao estourar; a política de permissão é a do Hub, não
  uma segunda política.
- **RF-D3** — Recuperação: matar o processo no item *k* ⇒ retomar exatamente em *k* (assert no teste).
- **RF-D4** — Percepção visual só vira capacidade com medição em **CPU/Vulkan na RX 580 8 GB**; sem medição, `UNVALIDATED`.
- **RF-D5** — Nenhum binário/asset de licença proibitiva no payload: `AGPL-3.0-only` da voz (com `LICENSE-NOTICE.md`
  de assets), Cubism Core e `POSE-License` do MediaPipe são verificados por lista, como a casa já faz.

### D.6 Critérios de aceite

1. os 7 casos passam no runtime real com áudio gravado e transcrição;
2. teste de recuperação com injeção de falha: exatamente 1 reexecução;
3. `grep` de log: nenhum payload sensível persistido depois da exclusão;
4. uma tarefa acima do orçamento é pausada e retomada por aprovação manual, com registro no formato `AuditRecord`;
5. 20 `SKILL.md` sem licença reduzido a 0 no payload distribuído, ou com exceção escrita no `DR-0001`;
6. `pnpm build` e a suíte do projeto verdes **no branch do produto** — quem roda é o agente implementador, e o
   resultado volta como linha de teste nesta base.

### D.7 Encaminhamentos experimentais

| ID | Ensaio |
|---|---|
| **EXP-D1** | Ligar o gancho ao Hub real (fora do sintético), medindo atraso, taxa de dedupe e exclusão de payload |
| **EXP-D2** | Orçamento de tokens por sessão com `tiktoken` `o200k_base` numa janela de trabalho real |
| **EXP-D3** | Extrair de `Kc1t/alethe-orchestrate-skill` e `LR-FORGE-022` uma proposta única de contrato de delegação para o `DR-0007` |
| **EXP-D4** | Avatar: ensaio de expressividade só por JSON, provando que a restrição Cubism conhecida não trava o produto |

### D.8 Licenças, dependências e limitações

- Electron é MIT; o risco está no **payload** (20 `SKILL.md` sem licença) e nos pacotes de voz `AGPL-3.0-only` —
  a casa já trata `NÃO PODE EMBED` como regra e tem `LR-CMP-001` para como expressar licença em projeto com terceiros.
- Live2D/Cubism: Core é proprietário e vem de CDN; Web Framework é licença própria. Expressividade que exigir Core
  é decisão de produto, não de pesquisa.
- Serviços externos (voz paga, Mixamo, vetorização) esbarram em *offline parcial* e em contratos que proíbem uso
  de entradas/saídas em benchmark (precedente `PerfectVector` no §6 do índice) — não prometer medição onde o contrato proíbe.
- O índice §6 registra que `BloomRX/Lia-Forge` é ilegível (403) e `BloomRX/Lia-Model-Lab` ausente (404) para o token
  da sessão: **28 linhas de ponteiro não conferidas** — qualquer aceite aqui depende do dono fornecer acesso.

---

## 6. Frente E — qualidade transversal (método comum, sem sistema novo)

### E.1 O que já existe e já resolve metade do pedido

| Peça da casa | Papel no aceite | Estado |
|---|---|---|
| `governance/INVESTIGATION-PROTOCOL.md` Etapas 0/A–E | pergunta → fonte → evidência → ensaio reproduzível com `pin` → credibilidade → lacuna → encaminhamento com portões | vigente |
| `data/testing/test-log.tsv` (**56 registros**, 10 colunas: `date object_id version level environment procedure result evidence not_tested repro`) | ensaio com comando e `not_tested` explícito | em uso |
| `tools/validate.py` — 18 checagens, incluindo `contagens`, `licenças`, `órfãos`, `vencidas` e **`caminhos`** (é esta que acusou os caminhos inexistentes deste documento) | gate de forma e de verdade documental | verde fora desta rodada |
| `tools/build_catalog.py` / `tools/check_upstream.py` | catálogo 61 × 18 e conferência de ponteiro | em uso |
| `templates/` (15 formatos + `README.md`) | `repository-research.md`, `license-audit.md`, `skill-research.md`, `benchmark-report.md`, `mcp-research.md`, `model-research.md`, `security-audit.md`, `decision-record.md`, `source-inventory.md`, `technology-evaluation.md`, `comparative-analysis.md`, `architecture-analysis.md`, `api-service-research.md`, `paper-research.md` | não falta template — falta **amarração** |
| `LR-BENCH-001` + `LR-CMP-003` | disciplina de benchmark reproduzível e como medir modelo/hardware sem virar fé | o método de medição já está escrito |
| Padrões de gate já adotados | `motion-qa --negative-fixture` **tem de falhar** (Forge), `LR-AGENT-014` (gate de declaração de envolvimento de IA do OpenProject, script de 129 linhas), `LR-MCP-005` (`--read-only`, denylist), `LR-MCP-004` (`confirm: true` + `tools_integrity`) | **não propor gate novo**: propor aplicar um destes |
| `DR-0008` (matriz de risco R0–R3) e `DR-0014` (critério de "modelo validado") | decisão do que conta como evidência suficiente | PENDING |
| Revisão visual | padrão `LR-FORGE-009`: verificação visual headless; e a exigência da casa de captura nomeada por caso | prática, sem contrato |

### E.2 As três lacunas de método que a transferência expôs

| # | Lacuna | Medição |
|---|---|---|
| E-M1 | **Nada amarra requisito → evidência → aceite em trabalho interno.** O protocolo regula dossiê de terceiro; não há campo que ligue um `EXP-*` a uma linha de teste | os ~15 números desta síntese são `REPORTED`: nenhum tem linha no `test-log.tsv` |
| E-M2 | **Cobertura de ensaio: 36 objetos testados contra 61 dossiês** — 25 sem linha de ensaio; 9 MCPs do Studio `NOT_RUN`; 24 capacidades do Forge sem evidência; 44 modelos sem medição | `tail -n +2 data/testing/test-log.tsv \| cut -f2 \| sort -u \| wc -l` = 36 |
| E-M3 | **Sem registro de custo** (tokens/tempo) em lugar nenhum; e a régua (`tiktoken`) nem está na base | 0 arquivos com `tiktoken`/`o200k` |

Dois achados de consistência desta própria rodada (não são lacunas novas; são as que o backlog já mira):

- **colisão de ID proposta**: `RESEARCH-INDEX.md` §4-bis registra `DR-0019` como "matriz capability × provider como
  gate de CI (proposto)", mas `DR-0019` em `decisions/ACCEPTED/` é o *protocolo contínuo de links* — a §4-bis
  precisa de número novo (a série tomada vai até `DR-0016`/`DR-0018`, e as propostas usam `DR-0019`…`DR-0023`);
- **ponteiro de proposta de manifesto**: o INDEX do Hub liga E-4 a `LR-AGENT-002`, que no índice é
  `tradermonty/claude-trading-skills`; a proposta de manifesto é `LR-AGENT-009` (`DR-0020 (proposto)`). Corrigir
  o ponteiro é da alçada do Hub; aqui fica registrado.

### E.3 Proposta (3 colunas, 0 sistemas)

- **Adaptar** `data/testing/test-log.tsv` com mais três colunas — `front`, `requirement`, `verdict` — para que
  requisito e aceite tenham onde morar; manter `not_tested` obrigatório quando houver lacuna de ambiente;
- **Adaptar** o `tools/build_catalog.py` para acusar linha de aceite sem requisito declarado quando o índice §6
  apontar para um `EXP-*` concluído;
- **Reutilizar** `templates/benchmark-report.md` como corpo do critério de aceite interno — os campos já são os
  que a Etapa C exige (máquina, pin, comando, resultado, o que não foi testado);
- **Desenvolver** no máximo um parágrafo no `governance/INVESTIGATION-PROTOCOL.md` (Etapa E) definindo o
  *aceite de encaminhamento* — uma seção, não um arquivo novo;
- **Não desenvolver**: tracker de requisitos, painel, CI novo, formato de log alternativo.

### E.4 Regras de aceite que valem para todas as frentes

1. **nenhum número em documento sem** linha no `test-log.tsv` ou TSV bruto em `data/inventory/`; o que não tem é
   marcado `REPORTED (ensaio externo à base)`;
2. **filtro anti-duplicação antes de propor capacidade**: ler o `INDEX.md` do produto e
   `ecosystem/CROSS-PROJECT-CAPABILITIES.md` (é o que este documento faz em §1.2);
3. **gate de licença no aceite**: `NOASSERTION` ou ausência de `LICENSE` ⇒ `NÃO PODE EMBED` até leitura
   (`LR-LIC-006` para dividida, `LR-LIC-005` para prontas);
4. **hardware-alvo first**: se exige CUDA ou > 8 GB de VRAM, o aceite declara `UNVALIDATED` local
   (`LR-HW-001`/`LR-HW-002`);
5. **revisão visual com captura nomeada** `<frente>-<caso>-<pin>.png`;
6. **fixture negativa obrigatória** em todo gate novo, no formato `motion-qa`;
7. divergência entre o que o produto tem e o que a pesquisa diz vira **retificação pública** (é o que §C.2 faz com
   "9,9 MB" e "16 skills");
8. fim de rodada: `tools/build_catalog.py`, `tools/validate.py` e `tools/test_validate.py` verdes, `__pycache__`
   removido e contagem de `.md` do `README.md` batendo com a real.

### E.5 Consequência imediata

A casa não precisa de infraestrutura de qualidade nova: precisa de **cobertura** (E-M2) e de **amarração**
(E-M1, E-M3). Fechar 25 dossiês sem ensaio, 9 MCPs sem smoke test, 24 capacidades sem evidência e a duplicação
tripla custa menos — e rende mais — do que qualquer sistema novo.

---

## 7. Fila de triagem resultante (5 itens, 14 objetos nomeados; 0 dossiês escritos nesta rodada)

Cada linha é **fila de trabalho**, não conclusão. O "motivo novo" é o que a regra anti-duplicação exige: as
rodadas provaram execução onde a base tinha só menção de nome — ou nada.

| # | Objeto | Frente | Motivo novo | Custo |
|---:|---|---|---|---|
| 16 | `rtk-ai/rtk` | Hub | ★88.065, `v1.2.1` @ 2026-11-19, **dual-license Apache-2.0 (CLI) + BUSL-1.1 (núcleo linkado)** que exige decisão informada; números da issue: 100.872→18.216 (repetitivo), 70.212→26.520 (heterogêneo), chamadas 72→48, fixture 35.630→357 bytes com alerta/erro/exit code | média — `engine/LICENSE`, `DISCLAIMER.md`, `INSTALL.md`, `CHANGELOG.md` (reconciliar `v1.2.1` ↔ `0.49.0`) |
| 17 | `TencentARC/Pixal3D` + `pixelartistry/PixelArtistry-Pixal3D-Multiview` | Forge | geração 3D a partir de imagem (MIT) sem release/tag + o workflow ComfyUI de 4 vistas que a issue executou | média |
| 18 | `pixelartistry/PixelArtistry-UltraTex` + `yiboz2001/UltraTex` | Forge | **lido nesta rodada**: MIT parcial, `FLUX.2 Klein base 9B` sob **FLUX Non-Commercial v2.1**, node pack `MostAadTech` **GPL-3.0 desde v2.0**, saídas comerciais exceto treino concorrente — o que resta é decidir **o que a casa pode registrar** (formato do pipeline × não o uso do modelo) | baixa — a pergunta de licença está respondida |
| 19 | `facebookresearch/meshflow` · `Aero-Ex/ComfyUI-SkinTokens` · `JannisX11/blockbench` · `AniMotionLab/MoCapAnythingV2` · `toyxyz/toyxyz_RGBMocap` | Forge/Studio | triagem curta em bloco, já **resolvida em licença** (não-comercial / MIT / GPL-3.0 / sem licença / MIT-Unreal-first): quatro decisões de **encaixe**, nenhuma delas "construir" | baixa |
| 20 | `godotengine/godot` · `openai/tiktoken` · `MaxLiu22/Motion2MixamoRig` · `Kc1t/alethe-orchestrate-skill` | Studio/Hub/Desktop | **não são adoção**: são APIs/réguas/contratos usados por requisitos (RF-A2, RF-B1, RF-C1/C2, RF-D3). Recomendação explícita: **linha de inventário, não dossiê** (`DR-0019` §4.6) | baixa |

**Auto-limitação declarada:** dos 14 objetos da fila, **5** tiveram arquivo lido no inteiro — `rtk-ai/rtk`
(`Cargo.toml`), `pixelartistry/PixelArtistry-UltraTex` (`LICENSE` + §`License` do `README.md`),
`facebookresearch/meshflow` (`LICENSE`), `toyxyz/toyxyz_RGBMocap` (`LICENSE`) e `JannisX11/blockbench`
(`LICENSE.MD`) — e a **ausência** de licença em `AniMotionLab/MoCapAnythingV2` foi atestada por três vias
(raiz, `contents/LICENSE`, campo `license` do `package.json` + README); dos outros 8, só metadados da API.
**Nenhuma** afirmação de qualidade interna, desempenho ou corretude é feita aqui, e **nenhum** ensaio da issue foi
reexecutado nesta base (é pesquisa, não validação de produto). **Nenhuma** afirmação
sobre qualidade interna, desempenho ou corretude é feita aqui, e **nenhum** ensaio da issue foi reexecutado nesta
base (é pesquisa, não validação de produto).

---

## 8. Riscos e recomendações de não-fazer

| Risco | Recomendação |
|---|---|
| Trocar "ferramenta popular" por "peça do produto" — ★88.065 do RTK e 120.983 do Godot medem popularidade auto-relatada | decisão só com ensaio reproduzível + licença lida; ★ é contexto (`LR-CMP-003`) |
| Adotar workflow que só roda em CUDA/>8 GB e descobrir depois que a RX 580 não tem caminho | `TRELLIS` exige NVIDIA ≥ 16 GB e `TRELLIS.2` ≥ 24 GB com CUDA 12.4 (`cross-project/character-creation/CHARACTER-GENERATION-MODEL-CATALOG.md`); o INDEX do Forge já conclui "não roda em RX 580 8 GB" — marcar `HARDWARE: RX580-BLOCKED` |
| Embeber GPL/BUSL/`NOASSERTION` por pressa de protótipo | gate no aceite (§E.4-3); precedente de parecer GPL já existe em `DR-0013` |
| Reconstruir o que existe (editor de malha, pathfinding, importador GLB, runtime multiagente, memória, tracker) | cada frente tem uma linha "não desenvolver"; a duplicação tripla se resolve **consolidando** (`DR-0007`), não adicionando |
| Confundir cobertura de topologia com playtest, ou silenciar triangulação divergente | RF-C6 e RF-A3: nomeia o que não cobre e mantém o build vermelho |
| Aceitar número de ensaio externo como se fosse da casa | §E.4-1: sem linha no log, é `REPORTED (ensaio externo à base)` |
| Escrever 11 dossiês para "cobrir" a issue | §1.2 + parcimônia (`DR-0019` §4.6): fila com pin e licença vale mais que texto apressado |

---

## 9. Propagação desta rodada

- `RESEARCH-BACKLOG.md` §5 — itens **16–20** (§7 deste documento) e o gatilho de medição de custo (§E.2/E-M3).
- `RESEARCH-INDEX.md` §6 — **6** lacunas novas: custo de token (§B-L10), ausência de gate interno (§E-M1),
  cobertura de ensaio 36/61 (§E-M2), a fila dos nomes sem objeto (§1.2), e as duas divergências de ponteiro
  (`LR-AGENT-002` ↔ `LR-AGENT-009`; `DR-0019` duplicado em §4-bis).
- `audits/README.md` — linha da rodada no índice de digests.
- `RESEARCH-CHANGELOG.md` — entrada da rodada com método e contagens.
- Este documento **não** altera `estado_pesquisa` de objeto algum, não cria dossiê, não toca nos produtos e não
  solicita material privado.
