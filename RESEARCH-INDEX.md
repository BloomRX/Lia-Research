# RESEARCH-INDEX

Índice canônico de tudo que esta base pesquisa. Uma linha por item, com ID estável,
veredito e caminho. **Este arquivo é a fonte de verdade dos IDs**: se um ID aparece em
outro documento e não aqui, o outro documento está errado.

- **Data de referência:** 2026-11-28 (1 objeto novo auditado nesta data — `mrdoob/three.js`, a primeira biblioteca desta base auditada **como dependência alheia**: o `build/` e a documentação de agente foram **regenerados aqui e comparados byte a byte** com o que está versionado, e o servidor de MCP oficial de three.js foi handshakeado em stdio; na data anterior, 2026-11-27, foi auditado `shinshin86/still2rig-psd`, o primeiro repositório da base cuja **suíte inteira do próprio autor** foi executada aqui, com o pipeline local rodado de ponta a ponta; a rodada anterior, de 2026-11-26, trouxe 3 objetos — o produto Animama, o conversor de avatares e o serviço PerfectVector, o primeiro `Tipo: serviço` do catálogo — e 1 matriz de recomendação; a rodada anterior, de 2026-11-25, trouxe 10 objetos e 1 digest de comparação; reauditoria técnica dos 22 objetos anteriores segue em `data/inventory/upstream-reaudit-2026-11-20.tsv`)
- **Itens:** 104 objetos externos (108 linhas com sub-documentos) + 5 dossiês internos + 41 digests transversais + **11 comparações** + 21 arquivos de governança (contados em `decisions/`: 12 `PENDING` + 4 `ACCEPTED` + 3 `REJECTED` + 2 `REFERENCE-ONLY` + 0 `ADAPTED`; o índice de `decisions/README.md` lista 22 `DR-` porque `DR-0020`–`DR-0023` estão reservados ali sem arquivo + **10 documentos de criação de personagens e 1 matriz de execução** + 10 relatórios de 2026-11-17 (na seção própria)
- **Pouco foi executado.** Existem **56 linhas** em `data/testing/test-log.tsv` (contagem de 2026-11-28,
  36 objetos): **34** execuções locais com resultado positivo (22 suítes completas + 12 smokes de script),
  **9** execuções parciais (`PARTIAL`) e **13** tentativas bloqueadas com motivo — a soma fecha em 56.
  As linhas anteriores (43, com 14 suítes e 6 parciais) já não batiam com o arquivo desde 2026-11-26: a
  linha do `mcpvault` entrou sem que a frase do índice fosse revista. Corrigido por contagem direta. Nas criações de personagem e em tudo que exige GPU AMD,
  **nada foi executado** — não há GPU nesta sessão e nenhum peso foi baixado. Nas duas últimas rodadas entraram
  6 linhas: os dois validadores de Skill abertos (**346 análises + 177 validações**) executados sobre corpus
  próprio, em `LR-CMP-004`, `LR-AGENT-016`, `LR-AGENT-017` e `LR-AGENT-018`; e os dois gates de licença/
  empacotamento do Animama e do conversor (**12 testes + `check_source.py`** e **46 testes + `check.mjs`**),
  em `LR-UI-006` e `LR-FORGE-024`. Nenhum dos dois executou o produto.
  Na rodada do PerfectVector entrou a linha do **ensaio local** (`LR-VEC-001`, nível 2, `PARTIAL`):
  o serviço em si continua sem execução — o que foi registrado é a medição da alternativa aberta, que
  o dossiê cita em §8 e por isso precisava das dez colunas do `governance/TESTING-PROTOCOL.md` §2.
  Na rodada do `still2rig-psd` entraram **6 linhas** do mesmo objeto (`LR-FORGE-025`): a suíte do autor
  (`PARTIAL` — 179 de 180 com os pré-requisitos declarados), os dois verificadores de governança do repo,
  o pipeline `prepare → import → finalize` executado com material sintético, as sondas de portão e as
  sondas de entrada/ZIP (4 × `LOCAL_TESTS_PASS`), e o bloqueio do que exige navegador, Go, GPU e conta
  (`BLOCKED`). É a primeira vez que um objeto desta base tem a suíte inteira dele executada aqui.
  Na rodada do three.js entraram **6 linhas** (`LR-STUDIO-013`): duas de reprodutibilidade (`npm run build` e
  o gerador de `llms.txt`/`docs/pages/*.html.md`, ambos byte-idênticos ao versionado), uma de medição de
  superfície e custo de bundle (`test-treeshake` + `import` em Node), uma de handshake MCP real contra o
  `@modelcontextprotocol/server-threejs` (2 tools, 1 resource, `learn_threejs` de 2.849 caracteres), a suíte
  do `img2threejs` v2.0.1 (**1.416 testes OK, 64 skipped**, sem instalar dependência) e o bloqueio de tudo que
  exige Chromium (`test-unit`). Não foi executada nenhuma renderização — ver `LR-STUDIO-013` §14.
- **Conferência de upstream (2026-11-28):** os **61** objetos do catálogo foram conferidos por `tools/check_upstream.py` — 54 existem, 2 devolvem 404 (`blender-ai-mcp-addon`, `routerhubSI/litellm`), 2 estão arquivados (`daytona`, `AppFlowy-Cloud`), 22 têm ≥30 commits desde a última verificação, 1 tem o commit analisado fora da história do branch — e **0 recomendações mudaram**. Digest: `audits/REAUDIT-2026-11-28.md`; bruto: `data/inventory/upstream-reaudit-2026-11-28.tsv`.

- **Transferência de 2026-12-10.** [Plano por produto](audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) e [matriz de capacidades](ecosystem/CROSS-PROJECT-CAPABILITIES.md#5-reconciliação-de-2026-12-10). Os IDs e resultados dos pinos históricos são preservados.
- **Consolidação de 2026-12-11.** As três fichas `LR-FORGE-055` a `057` têm fontes primárias, gates de produto e provas próprias no [pacote de transferência](audits/TRANSFER-PACKAGE-2026-12-11.md). A [reconciliação de produtos](audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11) orienta a retomada.

- **LR-BENCH-002 · Reauditoria de upstreams de 2026-12-16.** [Cobertura, matriz e handoff](audits/upstream-2026-12-16/README.md) · [monitor diário/semanal](audits/upstream-2026-12-16/MONITORAMENTO.md).

- **Adendo de 2026-12-17.** [Oito upstreams, pinos e handoff](audits/upstream-2026-12-16/ADENDO-2026-12-17.md).

- **Adendo P0 echan de 2026-12-17.** [Companhia, Assets 2D, Cubism e checkpoint](audits/upstream-2026-12-16/ADENDO-ECHAN-2026-12-17.md).

## Legenda
> **Contagem dos títulos de seção (2026-11-29).** `(61 objetos)` em §1 e `(34)` em §3 eram os valores
> anteriores à contribuição da rodada 06: §1 passou a 87 linhas (65 + as 22 fichas novas; 83 objetos e
> 4 sub-documentos de `LR-MCP-001`, que nunca tiveram linha própria no catálogo) e §3 a 35 com a
> `LR-LIC-007`. Contado no arquivo entre os títulos de seção: os IDs do catálogo estão todos em §1, e a diferença nos dois
> sentidos é zero além dos 4 sub-documentos (`catálogo − §1` = ∅). É o mesmo número que a linha “Itens” deste
> cabeçalho já declarava — o título de §1 e o de §3 é que estavam atrasados. Em 2026-11-29 a trilha do
> Forge Engine soma uma linha a §1 (`LR-FORGE-050`, ficha de repositório) e uma a §3 (`LR-FORGE-051`, digest
> transversal): 84 objetos e 88 linhas em §1, com o catálogo regenerado por `tools/build_catalog.py` e as contagens do
> `README.md` refeitas. Em 2026-12-03 a retomada do Work soma uma linha a §3 (o estudo do acervo, `LR-AGENT-020`) e o
> par de direitos na tabela-mestra (85 linhas, 85 linhas com `LR-` no `READY-TO-USE-LICENSES.md`); §3 fica em 37.
> Conferido em `3b6880c`: §3 tinha **36** linhas com o cabeçalho em **(36)** — o par estava certo; o número atrasado era o da
> linha de resumo acima ("35 digests"), e o de governança ("19 registros", quando `decisions/` já tinha 21 arquivos).
> Ambos foram refeitos por medição nesta rodada, não de memória.

`Estado` — DISCOVERED · TRIAGED · INVESTIGATING · DOCUMENTED · TESTED · PARTIALLY_TESTED ·
NOT_TESTED · BLOCKED · STALE · SUPERSEDED · CONFLICTING
`Recomendação` — DIRECT_INTEGRATION_CANDIDATE · ADAPT · FORK_CANDIDATE ·
INDEPENDENT_REIMPLEMENTATION · REFERENCE_ONLY · REJECT · INSUFFICIENT_EVIDENCE
`Decisão de adoção` — só existe se um projeto decidiu; **pesquisa não preenche este campo**
`Confiança` — quão sólida é a evidência coletada (não a recomendação)
`Evidência` — CONFIRMED · OBSERVED · REPORTED · INFERRED · UNVERIFIED · BLOCKED

Definições: `catalog/CATALOG-SCHEMA.md`. Máquina: `catalog/catalog.tsv`.

---

## 1. Tecnologia externa — auditoria (104 objetos · 108 linhas, sendo 4 sub-documentos de `LR-MCP-001`)

Colunas separadas por exigência de `MISSION.md` §3: **estado** (quanto já se sabe),
**recomendação** (opinião técnica) e **decisão de adoção** (não existe, e esta base não
tem autoridade para criar).

| ID | Objeto | Licença | Estado | Recomendação | Decisão de adoção | Confiança | Documento |
|---|---|---|---|---|---|---|---|
| `LR-AGENT-030` | `hindsightai/hindsight` | MIT | DOCUMENTED | **ADAPT** | — nenhuma | Alta para código e documentação | `repositories/hindsight/REPORT.md` |
| `LR-AGENT-031` | `mksglu/context-mode` | Elastic-2.0 | DOCUMENTED | **INDEPENDENT_REIMPLEMENTATION** | — nenhuma | Alta para código e documentação | `repositories/context-mode/REPORT.md` |
| `LR-AGENT-032` | `shanraisshan/claude-code-best-practice` | MIT | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para código e documentação | `repositories/claude-code-best-practice/REPORT.md` |
| `LR-AGENT-033` | `magnitudedev/magnitude` | Apache-2.0 | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para código e documentação | `repositories/magnitude/REPORT.md` |
| `LR-FORGE-070` | `Koimsurai/Arke` | AGPL-3.0 | DOCUMENTED | **INDEPENDENT_REIMPLEMENTATION** | — nenhuma | Alta para código e documentação | `repositories/arke/REPORT.md` |
| `LR-FORGE-071` | `OpenMontageInc/OpenMontage` | AGPL-3.0 | DOCUMENTED | **INDEPENDENT_REIMPLEMENTATION** | — nenhuma | Alta para código e documentação | `repositories/openmontage/REPORT.md` |
| `LR-FORGE-072` | `rfgplk/fibmalloc` | MIT | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para código e documentação | `repositories/fibmalloc/REPORT.md` |
| `LR-UI-015` | `saadkamal/opensky` | MIT | DOCUMENTED | **ADAPT** | — nenhuma | Alta para código e documentação | `repositories/opensky/REPORT.md` |
| `LR-UI-016` | `shino369/echan` | MIT para código; runtime MIT separado; arte/modelo restritos | DOCUMENTED | **ADAPT** | — nenhuma | Alta para inspeção estática | `repositories/echan/REPORT.md` |
| `LR-FORGE-073` | `shino369/live2d-from-image` | MIT para código; E-chan e componentes externos separados | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para inspeção estática | `repositories/live2d-from-image/REPORT.md` |
| `LR-UI-017` | `waifucave/Mochi2D` | MIT para código; modelos e terceiros por componente | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para inspeção estática | `repositories/mochi2d/REPORT.md` |
| `LR-MCP-001` | `homeassistant-ai/ha-mcp` | MIT | DOCUMENTED | **ADAPT** | — nenhuma | Alta | `repositories/ha-mcp/REPORT.md` |
| `LR-MCP-001-A` | proposta de arquitetura residencial | — | proposta derivada de `LR-MCP-001` | **ADAPT** | — nenhuma | Alta | `repositories/ha-mcp/ARCHITECTURE-PROPOSAL.md` |
| `LR-MCP-001-B` | matriz de risco R0–R3 | — | proposta derivada de `LR-MCP-001` | **ADAPT** | pendente (decisão do projeto) | Alta | `repositories/ha-mcp/RISK-MATRIX.md` |
| `LR-MCP-001-C` | contrato de servidor MCP de casa | — | proposta derivada de `LR-MCP-001` | **ADAPT** | — nenhuma | Alta | `repositories/ha-mcp/MCP-CONTRACT.md` |
| `LR-MCP-001-D` | plano de implementação em 8 fatias | — | proposta derivada de `LR-MCP-001` | **ADAPT** | pendente (decisão do projeto) | Média | `repositories/ha-mcp/IMPLEMENTATION-PLAN.md` |
| `LR-AGENT-001` | `open-jarvis/OpenJarvis` | Apache-2.0 | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/openjarvis/REPORT.md` |
| `LR-UI-001` | `vercel-labs/ui` | Apache-2.0 + beta | DOCUMENTED | **ADAPT** | — nenhuma | Alta | `repositories/vercel-ui/REPORT.md` |
| `LR-FORGE-001` | `anefzaoui/misterdownloadmanager` | **GPL-3.0** | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/misterdownloadmanager/REPORT.md` |
| `LR-AGENT-002` | `tradermonty/claude-trading-skills` | MIT | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta | `repositories/claude-trading-skills/REPORT.md` |
| `LR-STUDIO-001` | `l0ng-ai/openidea` | Apache-2.0 | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/openidea/REPORT.md` |
| `LR-PROV-001` | `routerhubSI` (organização) | MIT / NOASSERTION | DOCUMENTED | **REJECT** | — nenhuma | Média | `repositories/routerhub/REPORT.md` |
| `LR-FORGE-002` | `islandmed/SculptForge` | **GPL-3.0** | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/sculptforge/REPORT.md` |
| `LR-STUDIO-002` | `Donchitos/Claude-Code-Game-Studios` | MIT | DOCUMENTED | **ADAPT** | — nenhuma | Alta | `repositories/claude-code-game-studios/REPORT.md` |
| `LR-FORGE-003` | `academa-labs/manimgx` | mixed (6) | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/manimgx/REPORT.md` |
| `LR-AGENT-003` | `Ryder-Sun/Meldwork` | Apache-2.0 | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/meldwork/REPORT.md` |
| `LR-UI-002` | `backnotprop/plannotator` | Apache-2.0 | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/plannotator/REPORT.md` |
| `LR-FORGE-004` | `patch-gg/pixelfx` | MIT + NOTICE | DOCUMENTED | **ADAPT** | — nenhuma | Alta | `repositories/pixelfx/REPORT.md` |
| `LR-AGENT-004` | `theclaymethod/unslop` | **nenhuma** | DOCUMENTED | **REJECT** | — nenhuma | Alta | `repositories/unslop/REPORT.md` |
| `LR-STUDIO-003` | `rescript-lang` (org, 39 repos) | LGPL no `compiler/` | DOCUMENTED | **REJECT** | — nenhuma | Alta | `repositories/rescript-lang/REPORT.md` |
| `LR-UI-003` | `elayadesign/ai-design-skills` | MIT | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Média | `repositories/ai-design-skills/REPORT.md` |
| `LR-SEC-006` | `elementalsouls/Claude-BugHunter` | MIT + CC BY 4.0 | PARTIALLY_TESTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/claude-bughunter/REPORT.md` |
| `LR-STUDIO-004` | `storytold` (ArtCraft, 17 apps + 186 crates) | MIT OR Apache-2.0 | DOCUMENTED | **ADAPT** | — nenhuma | Alta | `repositories/artcraft/REPORT.md` |
| `LR-STUDIO-005` | `ahwootech/BRUTAL` (framework C#/Vulkan) | BRUTAL License v1.0 (não OSI) | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/brutal/REPORT.md` |
| `LR-STUDIO-006` | `gamedev-skills/awesome-gamedev-agent-skills` (79 Skills + roteador, 12 engines) | Apache-2.0 | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta | `repositories/awesome-gamedev-agent-skills/REPORT.md` |
| `LR-AGENT-011` | `akitaonrails/ai-memory` (memória multi-harness) | MIT | DOCUMENTED | **ADAPT** | — nenhuma | Alta | `repositories/ai-memory/REPORT.md` |
| `LR-SEC-007` | `cloudflare/security-audit-skill` | MIT | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Média | `repositories/cloudflare-security-audit-skill/REPORT.md` |
| `LR-MODEL-006` | `tashfeenahmed/freellmapi` (free tiers agregados) | MIT (software) | PARTIALLY_TESTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/freellmapi/REPORT.md` |
| `LR-FORGE-011` | `boschresearch/image-render-generative` | Apache-2.0 | PARTIALLY_TESTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/image-render-generative/REPORT.md` |
| `LR-FORGE-012` | `jenalab-com/jena-image-render` (+7 repos da org) | MIT | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta | `repositories/jena-image-render/REPORT.md` |
| `LR-SEC-008` | `bookwjitchieni1986/blender-ai-mcp-addon` ("mcp-for-blender-pro") | MIT com copyright de terceiro | DOCUMENTED | **REJECT** | — nenhuma | Alta | `repositories/blender-ai-mcp-addon/REPORT.md` |
| `LR-FORGE-013` | `apekshik/anymachine` (Blender procedural + `check.json`) | MIT | PARTIALLY_TESTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/anymachine/REPORT.md` |
| `LR-STUDIO-010` | `NVIDIA/SkillEvaluator` (gate de Skills em 3 níveis) | Apache-2.0 | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta | `repositories/skillevaluator/REPORT.md` |
| `LR-STUDIO-011` | `mvanhorn/last30days-skill` (anatomia de Skill grande) | MIT | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta | `repositories/last30days-skill/REPORT.md` |
| `LR-VOICE-002` | `KoljaB/RealtimeTTS` (wrapper de engines + fronteira de licença) | MIT no wheel 0.8.10 / Apache-2.0 na master | PARTIALLY_TESTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/realtimetts/REPORT.md` |
| `LR-MODEL-009` | `BreezeBlue/Breeze-TTS-2` + org `breezeblue-ai` | Apache-2.0 (código) × não comercial (pesos/saídas) | DOCUMENTED | **REJECT** | — nenhuma | Alta | `repositories/breeze-tts-2/REPORT.md` |
| `LR-AGENT-013` | `github.com/skills` + org `waifuai` + topic `stt-tts` | ausente na maioria | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta | `repositories/landscape-skill-noise/REPORT.md` |
| `LR-STUDIO-012` | `witnesstodark/mr-mak-workspace` (workspace local de vários agentes + pack de 20 Skills) | MIT (+ `img2threejs` Apache-2.0) | TESTED | **ADAPT** | — nenhuma | Alta | `repositories/mr-mak-workspace/REPORT.md` |
| `LR-FORGE-014` | `bisqit.app` — Bisqit, app fechado de desktop que fecha abas (o que ele lê, o que sai da máquina, o pipeline de foto → cachorro animado, preço por país) | **nenhuma** (proprietário fechado) | DOCUMENTED | **ADAPT** | — nenhuma | Alta para o que eles afirmam; nenhuma para o binário | `repositories/bisqit/REPORT.md` |
| `LR-FORGE-015` | `AppFlowy-IO` (org — 27 repositórios contados um a um) | AGPL-3.0 no produto; dual no editor; **nenhuma** licença em 6; SelfHost-Commercial sem LICENSE | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para censo e licenças; média para o binário | `repositories/appflowy-io/REPORT.md` |
| `LR-FORGE-016` | `opf` (org OpenProject — 123 repositórios) + o cluster de IA | GPL-3.0 no produto (sem `ee/` na árvore); MIT no pack de Skills e no `recense` | DOCUMENTED | **ADAPT** | — nenhuma | Alta | `repositories/opf-openproject/REPORT.md` |
| `LR-FORGE-017` | `every-app/open-seo` (OpenSEO) — MCP + 12 Skills + suíte executada aqui | **MIT** (um único LICENSE na árvore) | TESTED | **ADAPT** | — nenhuma | Alta (2.130 testes executados) | `repositories/open-seo/REPORT.md` |
| `LR-FORGE-018` | `capsoftware/cap` — gravação de tela; AGENTS.md de 125 linhas com ratchet | MIT só em `cap-camera*`/`scap-*`; **AGPLv3** no resto | DOCUMENTED | **ADAPT** | — nenhuma | Alta nos arquivos; nenhuma execução | `repositories/cap/REPORT.md` |
| `LR-FORGE-019` | `calcom/cal.diy` — fork com o comercial removido; `agents/` + symlinks | **MIT puro** (zero AGPL); licença stubada em `return true` | DOCUMENTED | **ADAPT** | — nenhuma | Alta | `repositories/cal-diy/REPORT.md` |
| `LR-SEC-009` | `chatwoot/chatwoot` — a fila de triagem de GHSA (211 linhas) e `enterprise/` | MIT exceto `enterprise/` (759 blobs, cláusula condicional) | DOCUMENTED | **ADAPT** | — nenhuma | Alta no que foi lido | `repositories/chatwoot/REPORT.md` |
| `LR-VOICE-003` | `debpalash/VoiceStudio` — 931 testes, 262/262 pins em SHA, NOTICE de assets | AGPL-3.0-only + `LICENSE-NOTICE.md` (comercial ok; pesos à parte) | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta (20 testes do fornecedor executados) | `repositories/voicestudio/REPORT.md` |
| `LR-VOICE-004` | `OpenWhispr/openwhispr` — transcrição local com allowlist de rede e 2 Skills | MIT | DOCUMENTED | **ADAPT** | — nenhuma | Alta nos arquivos; nenhuma em PT-BR | `repositories/openwhispr/REPORT.md` |
| `LR-FORGE-020` | `nanocle/Charakuru` — o repo é só documentação; o kit está no ZIP, e a licença cobra por faturamento | **sem SPDX**: `Charakuru Source-Available License v1.2`, 287 linhas; Skills são material coberto | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta no que está no repo (tudo lido), baixa no comportamento do kit (ZIP inacessível) | `repositories/charakuru/REPORT.md` |
| `LR-FORGE-021` | `hyz317/HairDeck` — código de artigo: 106 testes, 28 rodam sem GPU; peso chega com `sha256` e licença ao lado | **Apache-2.0** (código e checkpoints); termos de SAM 3 / DINOv3 não lidos | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta no que executei aqui; média nos números de desempenho (deles, não reproduzidos) | `repositories/hairdeck/REPORT.md` |
| `LR-AGENT-015` | `aaif-goose/goose` (o antigo `block/goose`) — framework de agente em Rust; governança por issue Ready e abandono do diretório próprio de MCP | Apache-2.0 (1 `LICENSE`, 0 `NOTICE`) | DOCUMENTED | **ADAPT** | — nenhuma | Alta no texto; execução `BLOCKED` (sem cargo) | `repositories/goose/REPORT.md` |
| `LR-AGENT-016` | `bytedance/deer-flow` — SuperAgent harness; **auditoria de Skill como contrato** (4 schemas, waiver com `file_sha256` + `expires_on`, CI de review) | MIT no código; marca e Skills fora do LICENSE | DOCUMENTED | **ADAPT** | — nenhuma | Alta nos arquivos; analisador **executado** aqui (346 análises) | `repositories/deer-flow/REPORT.md` |
| `LR-AGENT-017` | `anthropics/skills` + `anthropics/claude-plugins-official` + tópico `skill-creator` — onde mora a licença de uma Skill, e o que o validador deles rejeita | raiz **sem licença** + 18 `LICENSE.txt` por Skill; plugins Apache-2.0 | DOCUMENTED | **ADAPT** | — nenhuma | Alta no censo; validador **executado** aqui (177 arquivos) | `repositories/anthropics-skills/REPORT.md` |
| `LR-AGENT-018` | `obra/superpowers` — 15 Skills de processo, 12 manifests de runtime sincronizados por `.version-bump.json`, política de PR contra agente | MIT (1.070 B na raiz; 0 por Skill) | DOCUMENTED | **ADAPT** | — nenhuma | Alta nos arquivos; gates executados | `repositories/superpowers/REPORT.md` |
| `LR-VOICE-005` | `pipecat-ai/pipecat` — framework de voz que mantém 12 Skills de manutenção, `LICENSE-shadcn.md` por componente e `license-check.yaml` no CI | BSD-2-Clause | DOCUMENTED | **ADAPT** | — nenhuma | Alta no texto; nada executado | `repositories/pipecat/REPORT.md` |
| `LR-DATA-001` | `D4Vinci/Scrapling` — a biblioteca que publica a própria Skill (`agent-skill/` com `LICENSE.txt`, ZIP na `main`, `requires.bins`) | BSD-3-Clause + licença por Skill | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta no pacote; execução `BLOCKED` | `repositories/scrapling/REPORT.md` |
| `LR-FORGE-022` | `johannesjo/parallel-code` — agentes em worktrees (Electron/SolidJS); o **gate de IPC** que o Studio não tem (manifesto + allowlist + teste) | MIT (1 `LICENSE`; `package.json` sem campo) | DOCUMENTED | **ADAPT** | — nenhuma | Alta no `AGENTS.md`; `NOT_RUN` | `repositories/parallel-code/REPORT.md` |
| `LR-FORGE-023` | `dyad-sh` (org, 8 repositórios) + `dyad` — split Apache-2.0 + `src/pro/` sob FSL-1.1-ALv2; workflow que apaga release não autorizada | **NOASSERTION** = split com futuro Apache-2.0 | DOCUMENTED | **ADAPT** | — nenhuma | Alta nos arquivos de licença | `repositories/dyad/REPORT.md` |
| `LR-RAG-001` | `infiniflow/ragflow` — motor de RAG (3.549 `.go`); `AGENTS.md` que trata legado como passivo; 2 pointer-skills | Apache-2.0 (`license.go` é código, não licença) | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta no `AGENTS.md`; `NOT_RUN` | `repositories/ragflow/REPORT.md` |
| `LR-PROV-002` | `daytonaio/daytona` — 71.271 ★ e uma árvore de 3 arquivos: código para um lugar privado, licença só na tag | AGPL-3.0 **apenas em `v0.190.0`**; `main` sem `LICENSE` | DOCUMENTED | **REJECT** | — nenhuma | Alta (3 arquivos, todos lidos) | `repositories/daytona/REPORT.md` |

| `LR-UI-006` | `raymond-van/animama` — companion de mesa (Electron + FastAPI) com avatar VRM/Three.js, 24 emoções persistentes, memória Markdown versionada, formato de animação próprio (`animaPoseClip/2.0`) e inventário de licença por arquivo com gate no CI | **AGPL-3.0-only** no original; 5.953 arquivos com licença própria (ativos **não** são AGPL) | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta no que foi lido em código/doc/issue; **nula** em desempenho (nada do produto executado) | `repositories/animama/REPORT.md` |
| `LR-MCP-005` | `bitbonsai/mcpvault` — MCP local de vault Markdown: 18 ferramentas medidas (11 em `--read-only`), denylist, `patch_note` com contagem prévia, **446/446 testes**, zero chamada de rede no build | MIT | TESTED | **ADAPT** | — nenhuma | Alta | `repositories/mcpvault/REPORT.md` |
| `LR-AGENT-019` | `MemPalace/mempalace` (3.12.0) — memória textual com busca vetorial: arquitetura de palace global + extração por agente, **PT-BR real no produto** (47/47 chaves); mineração e busca não executáveis offline neste ambiente | MIT | PARTIALLY_TESTED | **REFERENCE_ONLY** | — nenhuma | Média | `repositories/mempalace/REPORT.md` |
| `LR-FORGE-024` | `raymond-van/animama-avatar-converter` — invólucro de qualidade em volta do conversor Mochiya (VRChat→VRM 1.0): validador de pré-requisitos, reparo de esqueleto, CLI que dirige o Unity sem `-nographics`, e uma checagem estática que prova que não há código de rede | **MIT** (1.068 B); UniVRM `v0.131.2` e Mochiya em commit fixo, ambos MIT; pacote npm com **zero** dependências | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta na estrutura e nos dois verificadores (executados aqui: 46 testes + `check.mjs`); nenhuma em conversão real (`BLOCKED` — exige Unity) | `repositories/animama-avatar-converter/REPORT.md` |
| `LR-VEC-001` | `perfectvector.com` (Rastrix Inc.) — **serviço** de vetorização PNG/JPEG/WebP→SVG com API em beta (`https://api.perfectvector.com/v1`, **sem CORS**, 1 conversão live simultânea, resultado expira em 24 h) e MCP por OAuth Google cobrando o saldo do site; packs USD 0,08–0,40/conversão; **o §10 do Terms proíbe usar entrada, saída ou preview em avaliação, benchmark ou validação de concorrente** | sem licença de código: só contrato (Terms 2026-11-25 · API Terms v1.1 · MCP Terms v1.3 · API Privacy Notice v1.1) | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta em contrato, limites e preços (12 páginas oficiais lidas na fonte); **nula** em fidelidade relativa — não medido, e medir está proibido pelo fornecedor | `repositories/perfectvector/REPORT.md` |
| `LR-FORGE-025` | `shinshin86/still2rig-psd` — uma imagem estática de personagem → PSD em camadas com QA, por See-through em Colab (L4) ou por geração de imagem do Codex: skill de 462 linhas, contrato de bundle com hash em 5 elos, 22 comandos de CLI e portões numéricos que explicam o porquê | **MIT** (1.068 B) + `NOTICE.md` com 4 terceiros + `LICENSE` de terceiro redistribuído; `ag-psd` MIT; See-through e `colab-mcp-go` Apache-2.0 (orquestrados, não redistribuídos) | TESTED | **ADAPT** | — nenhuma | Alta na suíte executada (179/180), no pipeline local rodado e nos portões medidos com sondas; **média** na metade Colab/Go (lida, nunca executada); **nula** em qualidade visual | `repositories/still2rig-psd/REPORT.md` |
| `LR-STUDIO-013` | `mrdoob/three.js` (r187) — a biblioteca em si e, sobretudo, a **superfície para agentes**: `llms.txt` e 836 páginas de API em Markdown que são **geradas e reproduzíveis byte a byte** (medido aqui, com o `build/` idem), 443/637/819 exports pelos three specifiers, piso real de bundle (124 KB gzip para um hello-world), 17 `@deprecated since rNNN` sem política escrita, e o inventário de Skills/MCP que a base não tinha (servidor oficial de MCP Apps, `img2threejs` com 1.416 testes OK, 3 Skills de r187 já vendidas no `LR-STUDIO-006`) | MIT | TESTED | **ADAPT** | — nenhuma | Alta | `repositories/threejs/REPORT.md` |
### Ferramentas e add-ons de produção, R06

| ID | Objeto | Licença | Estado | Recomendação | Decisão | Evidência | Relatório |
|---|---|---|---|---|---|---|---|
| `LR-FORGE-026` | SKkeeper | GPL-3.0-or-later | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/skkeeper/REPORT.md` |
| `LR-FORGE-027` | Wiggle Bones | GPL-3.0 | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/wiggle-bones/REPORT.md` |
| `LR-FORGE-028` | MMD Tools (mmd_tools) | GPL-3.0-or-later | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/mmd-tools/REPORT.md` |
| `LR-FORGE-029` | VRM Add-on for Blender | MIT OR GPL-3.0-or-later | DOCUMENTED | **DIRECT_INTEGRATION_CANDIDATE** | — nenhuma | documental | `repositories/vrm-addon-blender/REPORT.md` |
| `LR-FORGE-030` | SquishyFX | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/squishyfx/REPORT.md` |
| `LR-FORGE-031` | Voxel Heat Diffuse Skinning | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/voxel-heat-diffuse-skinning/REPORT.md` |
| `LR-FORGE-032` | RetopoFlow | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/retopoflow/REPORT.md` |
| `LR-FORGE-033` | Stylized Asset Suite | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/stylized-asset-suite/REPORT.md` |
| `LR-FORGE-034` | SUPERTABs | NOASSERTION | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | documental | `repositories/supertabs/REPORT.md` |
| `LR-FORGE-035` | Jiggle Maker | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/jiggle-maker/REPORT.md` |
| `LR-FORGE-036` | Braids Generator | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/braids-generator/REPORT.md` |
| `LR-FORGE-037` | Hair Card Studio | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/hair-card-studio/REPORT.md` |
| `LR-FORGE-038` | Goo Physics | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/goo-physics/REPORT.md` |
| `LR-FORGE-039` | Animation Snapper Pro | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/animation-snapper-pro/REPORT.md` |
| `LR-FORGE-040` | MB UE5 Rig Creator Pro | NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/mb-ue5-rig-creator-pro/REPORT.md` |
| `LR-FORGE-041` | Motion2MixamoRig | Apache-2.0 AND NOASSERTION | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | documental | `repositories/motion2mixamorig/REPORT.md` |
| `LR-FORGE-042` | Wiggle 2 (original) | GPL-3.0 | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | documental | `repositories/wiggle-2/REPORT.md` |
| `LR-FORGE-043` | Wiggle 2 RTX Edition | GPL-3.0-or-later | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/wiggle-2-rtx/REPORT.md` |
| `LR-FORGE-044` | Jiggle Physics | GPL-3.0 | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/jiggle-physics/REPORT.md` |
| `LR-FORGE-045` | MPFB2 (MakeHuman Plugin for Blender) | GPL-3.0-or-later AND CC0-1.0 | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/mpfb/REPORT.md` |
| `LR-FORGE-046` | CharMorph | GPL-3.0-or-later AND NOASSERTION | DOCUMENTED | **ADAPT** | — nenhuma | documental | `repositories/charmorph/REPORT.md` |
| `LR-FORGE-047` | Avatar Creator / AVC Wrap | NOASSERTION | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | documental | `repositories/avatar-creator-blender/REPORT.md` |
| `LR-FORGE-050` | `moh4696/open-3d-skills` | MIT | DOCUMENTED | **ADAPT** | — nenhuma | alta para estática (19/19 hashes conferidos), pendente para execução | `repositories/open-3d-skills/REPORT.md` |
| `LR-FORGE-052` | `useapi/google-flow-api` — clientes e fluxos de geração remota | MIT nos exemplos. Serviço com termos próprios | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para leitura estática | `repositories/useapi-google-flow-api/REPORT.md` |
| `LR-FORGE-053` | LangCore Live2D Studio v1.1.0 — exportação PSD/VTS, Agent Driver MCP, lip sync | AGPL-3.0-only no código da v1.1.0 (MIT até v1.0.0). Arte CC BY-NC-ND 4.0 | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para leitura estática na tag | `repositories/langcore-live2d-studio/REPORT.md` |
| `LR-FORGE-054` | `BEIzzI-awa/langcore-vts-kit` v0.1.0 — conversão PSD2Live para VTube Studio | MIT nos scripts. PSD2Live GPL-3.0 e Cubism Core proprietário baixados à parte | DOCUMENTED | **ADAPT** | — nenhuma | Alta para leitura estática; conversão não executada | `repositories/langcore-vts-kit/REPORT.md` |
| `LR-FORGE-055` | `MengTo/Skills` e repositórios públicos — autoria espacial, assets e QA | MIT só para código autoral das skills no pin. Demos, mídias, fontes e JS vendorizado têm escopo separado. 21 repositórios são referência | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta para código e fixtures executadas no Linux | `repositories/mengto-skills/REPORT.md` |
| `LR-FORGE-056` | `egoist/motionscript` · vídeo programático | NOASSERTION. Incorporação bloqueada | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para fonte e licença ausente na revisão | `repositories/egoist-motionscript/REPORT.md` |
| `LR-FORGE-057` | `pjyazdian/MotionScript` · semântica de animação esquelética | README declara MIT, com LICENSE ausente e incorporação bloqueada. Dados e código derivado têm direitos próprios | PARTIALLY_TESTED | **INDEPENDENT_REIMPLEMENTATION** | — nenhuma | Alta para fonte e prova sintética Linux | `repositories/pjyazdian-motionscript/REPORT.md` |
| `LR-FORGE-058` | Free Game 3D Assets e Free Game UI Assets · APIs, CLIs e aquisição sob demanda | CC0 nos assets amostrados e no código dos plugins. Uso dos serviços sob termos próprios | PARTIALLY_TESTED | **ADAPT** | — nenhuma | Alta para arquivos e metadados inspecionados. Unreal e aceite artístico pendentes | `repositories/free-game-assets/REPORT.md` |
| `LR-FORGE-059` | NanoLive2D Studio · investigação P0 de autoria 2D, PSD e runtime | MIT autoral na raiz. Direitos de presets, mídia e origem por módulo pendentes. MediaPipe com escopos próprios | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Alta para código lido e identidade dos binários. RX 580, generalização e regressão VRM pendentes | `repositories/nano-live2d-studio/REPORT.md` |
| `LR-FORGE-060` | OpenAI SVG & 3D Design · autoria Codex/Blender para VRM e VRMA | NOASSERTION para pacote e exemplos. Direitos e termos por artefato | DOCUMENTED | **REFERENCE_ONLY** | — nenhuma | Guia, mídia pública e pontos de integração confirmados. Inventário do plugin e prova na RX 580 pendentes | `repositories/openai-svg-3d-design/REPORT.md` |

## 2. Projetos do ecossistema — dossiês internos (5)

| ID | Projeto | Documentos | Skills | Documento |
|---|---|---:|---:|---|
| `LR-PROJ-001` | Lia-Project | 261 | 22 | `projects/lia-project/INDEX.md` |
| `LR-PROJ-002` | Lia-Forge | 128 | 1 + 49 capabilities | `projects/lia-forge/INDEX.md` |
| `LR-PROJ-003` | Lia-Studio | 109 | 16 | `projects/lia-studio/INDEX.md` |
| `LR-PROJ-004` | Lia-AgentHub | 57 | biblioteca (48 no ecossistema) | `projects/lia-agent-hub/INDEX.md` |
| `LR-PROJ-005` | Lia-Model-Lab | 90 | 9 (únicos em `main`) | `projects/lia-model-lab/INDEX.md` |

Contagens da coluna **Documentos** são o inventário de 2026-11-17. Re-medidas em 2026-11-26 na `main`:
Lia-Project **214** `.md` / 674 blobs / **21** `SKILL.md` (1 com `LICENSE`); Lia-AgentHub **50** `.md` /
165 blobs / **0** skills; Lia-Studio **83** `.md` / 210 blobs / **0** skills e **`LICENSE` MIT (1.539 B)**
novo na raiz. `BloomRX/Lia-Forge` e `BloomRX/Lia-Model-Lab` **não verificáveis** hoje (403 e 404 no token
da sessão). Tabela completa e classificação por linha em `audits/RECONCILIACAO-OPERACIONAL-2026-11-26.md`.

**Sexto diretário em `projects/`, criado em 2026-11-26:** `projects/lia-design-foundation/`
(`README.md` + `INDEX.md`). **Não é dossiê de produto** — é índice de handoff, porque nenhum repositório
do projeto é legível por esta sessão (HTTP 404 em três grafias prováveis). As três linhas acima continuam
valendo como os cinco projetos inventariados.

## 3. Digests transversais (41)

| ID | Tema | Documento |
|---|---|---|
| `LR-HW-001` | Windows 11 + RX 580 (gfx803) | `cross-project/hardware/WINDOWS-AMD-COMPATIBILITY.md` |
| `LR-HW-002` | consumo em desktop sempre ativo | `cross-project/hardware/RUNTIME-RESOURCE-RESEARCH.md` |
| `LR-MODEL-001` | catálogo de modelos e providers | `cross-project/model-routing/MODEL-CATALOG-DIGEST.md` |
| `LR-MODEL-002` | arquitetura neutra de provider | `cross-project/model-routing/PROVIDER-ARCHITECTURE-DIGEST.md` |
| `LR-MODEL-003` | LFM3 (duas avaliações) | `cross-project/ai-models/LFM3-EVALUATION.md` |
| `LR-MODEL-004` | catálogo de capacidades (44/131/0) | `cross-project/ai-models/CAPABILITY-CATALOG-DIGEST.md` |
| `LR-MODEL-005` | **matriz capability × provider** (54 providers lidos) | `cross-project/model-routing/CAPABILITY-PROVIDER-MATRIX.md` |
| `LR-VOICE-001` | stack de voz PT-BR | `cross-project/voice/VOICE-STACK-DIGEST.md` |
| `LR-SEC-001` | credenciais e fronteira de confiança | `cross-project/security/CREDENTIAL-AUDIT-DIGEST.md` |
| `LR-SEC-002` | segurança de runtime de agente | `cross-project/agents/AGENT-RUNTIME-SECURITY.md` |
| `LR-SEC-004` | armazenamento e portabilidade | `cross-project/storage/DATA-PORTABILITY.md` |
| `LR-UI-004` | comportamentos de interface | `cross-project/interfaces/UI-BEHAVIORS.md` |
| `LR-AGENT-005` | orquestração de agentes de asset | `cross-project/agents/ASSET-AGENT-ORCHESTRATION-DIGEST.md` |
| `LR-AGENT-006` | Skills e MCP vistos pelo Studio | `cross-project/agents/SKILLS-MCP-LANDSCAPE.md` |
| `LR-AGENT-007` | memória | `cross-project/memory/MEMORY-LANDSCAPE.md` |
| `LR-AGENT-008` | fronteiras de automação | `cross-project/automation/AUTOMATION-BOUNDARIES.md` |
| `LR-AGENT-009` | **manifesto de workflow para Skills** (proposta) | `cross-project/agents/SKILL-WORKFLOW-MANIFEST.md` |
| `LR-AGENT-010` | **pacote de Skills de edição** (ArtCraft como opção do usuário) | `cross-project/agents/ARTCRAFT-SKILL-PACK.md` |
| `LR-SEC-005` | **permissões por execução** (proposta) | `cross-project/security/PER-EXECUTION-PERMISSIONS.md` |
| `LR-UI-005` | **ADR de interface** (procedimento) | `cross-project/interfaces/UI-DECISION-ADR.md` |
| `LR-LIC-004` | **registro de proveniência de asset** (proposta) | `cross-project/licensing/ASSET-PROVENANCE-REGISTRY.md` |
| `LR-MCP-002` | panorama MCP no ecossistema | `cross-project/mcp/MCP-LANDSCAPE.md` |
| `LR-MCP-003` | automação residencial consolidada | `cross-project/smart-home/SMART-HOME-PROPOSAL.md` |
| `LR-FORGE-005` | Blender e MCP | `cross-project/agents/BLENDER-MCP-DIGEST.md` |
| `LR-FORGE-006` | aquisição de arquivos grandes | `cross-project/downloads/LARGE-FILE-ACQUISITION.md` |
| `LR-LIC-001` | licença e proveniência de Skills | `projects/lia-agent-hub/skills/SKILL-LICENSE-CONSOLIDATION.md` |
| `LR-LIC-002` | proveniência de assets | `cross-project/licensing/ASSET-PROVENANCE.md` |
| `LR-BENCH-001` | disciplina de benchmark reproduzível | `repositories/sculptforge/REPORT.md`, `repositories/manimgx/REPORT.md` |
| `LR-SEC-003` | auditoria de segurança de STT | `cross-project/voice/VOICE-STACK-DIGEST.md` §2 |
| `LR-LIC-003` | **auditoria das 28 skills AIRI + `alethe`** (parecer por Skill) | `projects/lia-agent-hub/skills/AIRI-AND-ALETHE-PROVENANCE.md` |
| `LR-LIC-005` | **licenças prontas para uso** (85 fontes na tabela-mestra, medida em 2026-12-03; 84 na rodada de 2026-11-29) | `cross-project/licensing/READY-TO-USE-LICENSES.md` |
| `LR-AGENT-014` | declaração de envolvimento de IA: o gate do OpenProject (script de 129 linhas) comparado com os outros sete | `cross-project/agents/AI-INVOLVEMENT-DECLARATIONS.md` |
| `LR-MCP-004` | `confirm: true` como JSON Schema e `tools_integrity` — o par de plugins MCP do AppFlowy (verificador executado) | `cross-project/mcp/APPFLOWY-AI-PLUGINS-GATES.md` |
| `LR-LIC-007` | Add-ons e direitos por componente do 3d-create | `cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md` |
| `LR-FORGE-051` | Motor de produção próprio do Forge — mapa de capacidades, cinco arquiteturas, direitos por rota e três provas reproduzíveis | `cross-project/forge-engine/FORGE-ENGINE-DIGEST.md` |
| `LR-LIC-006` | como se lê uma licença dividida: método em 5 passos e os 3 formatos medidos em 13 repositórios | `cross-project/licensing/SPLIT-LICENSE-SCAN.md` |
| `LR-AGENT-020` | exame integral de um vídeo público de fluxo de jogo assistido por IA, com prova própria de planta 2D → colisores, e as quatro trilhas sintéticas anexas (cabelo, projeção, contexto, recibos) | `cross-project/agents/AI-GAMEDEV-VIDEO-STUDY.md` |

## 3-bis. Comparações

| ID | Pergunta | Documento |
|---|---|---|
| `LR-CMP-001` | como expressar licença em projeto com terceiros e assets | `comparisons/LICENSE-MODEL-COMPARISON.md` |
| `LR-CMP-002` | qual servidor MCP de casa usar, se algum | `comparisons/MCP-SERVER-COMPARISON.md` |
| `LR-CMP-003` | como medir modelo/hardware sem virar fé | `comparisons/BENCHMARK-APPROACH-COMPARISON.md` |
| `LR-CMP-004` | o que um gate de Skill verifica, e o que escapa dele (dois validadores executados sobre 173 pacotes) | `comparisons/SKILL-GATE-COMPARISON.md` |
| `LR-CMP-005` | o que a Lia leva do Animama: 15 achados classificados e uma matriz por projeto, com o que **não** está recomendado | `comparisons/ANIMAMA-RECOMMENDATION-MATRIX.md` |
| `LR-CMP-006` | qual é a integração mínima para a Lia ler notas Markdown de um vault do usuário, com seleção explícita, proveniência, escopo, correção e exclusão — e o que o Project ainda não tem | `comparisons/MD-NOTES-INTEGRATION.md` |
| `LR-CMP-007` | coordenação Epic UE 5.9 × Studio, Alethe e Hub em nove critérios · `DOCUMENTED` · 2026-12-12 | [comparisons/UE59-AGENT-SWARM.md](comparisons/UE59-AGENT-SWARM.md) |
| `LR-CMP-010` | Radar X 18/12 · 37 repos e cinco serviços, matriz de capacidade e handoff · DOCUMENTED / NOT_RUN | [Radar dirigido](cross-project/gamedev/RADAR-X-2026-12-18.md) |
| `LR-CMP-011` | Astra 3D Studio · 50 referências e QA Final/Clay/Wire dos bustos F01 · DOCUMENTED / NOT_RUN | [Astra 3D Studio](cross-project/gamedev/ASTRA-3D-STUDIO-2026-12-19.md) |
| `LR-CMP-012` | Radar de criadores · seis repositórios, nove achados, quatro ensaios e adendo ECC · DOCUMENTED / NOT_RUN | [Radar de perfis](cross-project/gamedev/RADAR-PERFIS-2026-12-19.md) |
| `LR-CMP-013` | Radar artístico · handoff P0 e checkpoint | [Relatório](cross-project/gamedev/RADAR-ARTISTICO-2026-12-19.md) |

## 3-ter. Criação de personagens — silhueta primeiro (2026-11-20, ampliada e conciliada em 2026-11-20 UTC)

Pesquisa pedida pelo Lia Forge 2.0. **10 IDs e 10 documentos Markdown**, mais 1 matriz de 51
registros em 16 colunas; nenhum deles autoriza implementação.

Histórico das rodadas, em ordem cronológica (todas em 2026-11-20 UTC):

1. **Rodada 7.1** — correção factual: vídeo de referência reclassificado, contagens, licenças
   Tripo/Meshy, hardware AMD, regra de componente conexo por arquétipo.
2. **Rodada 7.2** — dois objetos novos: `LR-MODEL-008` (AetherAI) e `LR-FORGE-009` (Live2D).
3. **Rodada 7.3** — conciliação: Tripo `CONFLICTING`, Meshy por canal (Web App × API), acesso
   gratuito do Flow, ROCm 7.2.1/Ryzen AI oficial, evidência por dimensão na matriz.
4. **Rodada 7.4** — fechamento: quatro fontes oficiais do Tripo (incluindo as páginas de ajuda),
   Flow promovido a `OFFICIAL_DOCUMENTATION`, restrição de API no Free do Meshy e correções de
   contagem/ordenação.
5. **Rodada 7.5** — correção de fonte: proibição de treinamento do plano pago localizada no
   **§5.3** dos Termos (a ajuda citava §5.2.2), divergências de **visibilidade** e de
   **exclusão/retenção** registradas como itens próprios, e limite de **10 downloads/mês** do
   Meshy Free separado dos créditos.

| ID | Tema | Documento | Natureza |
|---|---|---|---|
| `LR-STUDIO-007` | visão geral, reutilização e conclusões | `cross-project/character-creation/CHARACTER-CREATION-RESEARCH.md` | síntese |
| `LR-STUDIO-008` | silhueta, linguagem de forma e avaliação automática | `cross-project/character-creation/SILHOUETTE-FIRST-DESIGN-RESEARCH.md` | método |
| `LR-STUDIO-009` | character sheet e consistência entre vistas | `cross-project/character-creation/CHARACTER-SHEET-CONSISTENCY.md` | técnica |
| `LR-MODEL-007` | modelos de imagem, controle e 3D; licença de código × pesos | `cross-project/character-creation/CHARACTER-GENERATION-MODEL-CATALOG.md` | catálogo |
| `LR-FORGE-048` | Consolidação por capacidade e critérios de adoção | `cross-project/character-creation/FORGE-FUNCTIONAL-CONSOLIDATION.md` | recomendação e evidência |
| `LR-FORGE-049` | Inspetor de modelos, limitações reproduzidas e QA | `cross-project/character-creation/MODEL-PROBE-QA.md` | recomendação e evidência |
| `LR-FORGE-007` | 2D→3D: 12 critérios e "pronto para jogo" | `cross-project/character-creation/CHARACTER-2D-TO-3D-PIPELINES.md` | comparação |
| `LR-FORGE-008` | produção: blockout a exportação | `cross-project/character-creation/CHARACTER-PRODUCTION-TOOLS-ASSESSMENT.md` | ferramentas |
| `LR-FORGE-010` | arquitetura de referência para o Forge 2.0 | `cross-project/character-creation/CHARACTER-CREATION-ARCHITECTURE-RECOMMENDATIONS.md` | recomendação |
| `LR-AGENT-012` | competências candidatas a skill | `cross-project/character-creation/CHARACTER-CREATION-SKILLS-ANALYSIS.md` | análise |
| `LR-FORGE-009` | Live2D: movimento só com JSON, padrão gerador+validador+verificação, licenças da pilha | `cross-project/character-creation/LIVE2D-MOTION-AUTHORING-RESEARCH.md` | ferramenta |
| `LR-MODEL-008` | AetherAI: serviço de assets 2D (pixel art, sprite animation), direitos e tokens | `cross-project/character-creation/AETHERAI-GAME-ASSET-SERVICE-RESEARCH.md` | serviço |
| — | matriz de evidências (**51 registros** = 46 da 7.0 + 3 da 7.1 + 2 da 7.2; 52 linhas com o cabeçalho) | `cross-project/character-creation/CHARACTER-CREATION-EVIDENCE-MATRIX.tsv` | dado |

Os três pipelines completos estão em `CHARACTER-2D-TO-3D-PIPELINES.md` §4 (IDs de pipeline
não recebem LR próprio: são propostas, não objetos auditáveis).

## 4. Decisões (12 abertas + 8 tomadas)

| Estado | IDs | Pasta |
|---|---|---|
| ACCEPTED (3 + 1 a mover) | DR-0006 (repositório público) · DR-0019 (protocolo contínuo de links) · DR-0024 (consolidação funcional) · DR-0025 (motor próprio do Forge) | `decisions/ACCEPTED/` — o arquivo de DR-0014, promovida em 2026-11-29, ainda está em `PENDING/`; o índice de `decisions/ACCEPTED/README.md` já a lista |
| PENDING (12) | DR-0001…DR-0004, DR-0007…DR-0014 | `decisions/PENDING/` |
| REJECTED (3) | DR-0005, DR-0015, DR-0016 | `decisions/REJECTED/` |
| REFERENCE-ONLY (2) | DR-0017, DR-0018 | `decisions/REFERENCE-ONLY/` |
| ADAPTED (0) | — | `decisions/ADAPTED/` |

## 4-bis. Decisões propostas nas pesquisas de 2026-11-17 (2ª rodada)

Ainda **não** abriram arquivo em `decisions/`: são propostas de pesquisa que só viram DR
quando um projeto decide levá-las adiante. Citadas com o número `(proposto)` nos
documentos, para não perder a referência.

**Colisão conhecida (2026-11-29).** A tabela abaixo reusa `DR-0019`, que também existe como arquivo
aceito (`decisions/ACCEPTED/DR-0019-PROTOCOLO-CONTINUO-DE-LINKS.md`, o protocolo de links), e reserva
`DR-0020`–`DR-0023` sem arquivo. A diretriz transversal do proprietário entrou portanto como
**`DR-0024`** — `decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md` — para não
usurpar nenhum id citado. A colisão do `DR-0019` já estava **declarada** em §6 abaixo (rotulada
`DIVERGÊNCIA` desde a rodada da transferência tecnológica); o que a entrada de `DR-0024` acrescenta é a
fila para fechar as quatro — item **36** de `RESEARCH-BACKLOG.md` §5.

| ID proposto | Decisão | Descrita em | Dono |
|---|---|---|---|
| `DR-0019` | matriz capability × provider como gate de CI | `LR-MODEL-005` §11 | Lia-Project |
| `DR-0020` | adotar manifesto de workflow de Skill | `LR-AGENT-009` §11 | Hub |
| `DR-0021` | adotar `schemaVersion: 3` de proveniência de asset | `LR-LIC-004` §10 | Forge |
| `DR-0022` | aceitar vocabulário Grant/Lease/AuditRecord | `LR-SEC-005` §14 | Hub + Project |
| `DR-0023` | escrever os 3 ADRs de UI piloto | `LR-UI-005` §13 | cada projeto |

## 5. Fontes externas pinadas

`data/external/pinned-targets.tsv` tem **15 linhas**, todas com SHA de 40 caracteres (colunas
`slug · repo · default_branch · pinned_sha · license · stars · pushed · created · language · archived`).
A frase que estava aqui dizia "17 repositórios com SHA no cabeçalho" e **não há como reconciliar 17 com
o arquivo**: contado hoje, 31 relatórios trazem `SHA completo` de 40 caracteres no próprio cabeçalho
(`grep -cE "^\|\s*SHA completo\s*\|\s*\`[0-9a-f]{40}\`"`) e 61 foram conferidos na varredura. O 17 sai
de cena como número não reproduzível, não como correção. Duas conferências de
upstream: 2026-11-20 sobre 22 objetos (`data/inventory/upstream-reaudit-2026-11-20.tsv`) e
**2026-11-28 sobre os 61** (`data/inventory/upstream-reaudit-2026-11-28.tsv`, digest em
`audits/REAUDIT-2026-11-28.md`): 54 existem, 2 devolvem 404, 2 estão arquivados, 22 têm ≥30 commits
novos e **0 recomendações mudaram**.
Organizações (sem SHA de conteúdo), re-contadas em 2026-11-28: `routerhubSI` (11 repos — os dois
forks `litellm*` listados, porém 404 por nome), `rescript-lang` (39), `AppFlowy-IO` (27, com
`AppFlowy-Cloud` arquivado).

## 6. Lacunas declaradas

| Lacuna | Rótulo | Onde está registrada |
|---|---|---|
| Nenhum modelo validado (44 catalogados, 0 medidos) | CONFIRMED | `LR-MODEL-004` |
| Benchmarks de GPU na RX 580 | BLOCKED | `LR-HW-001` §6 |
| WER/latência de voz PT-BR | BLOCKED | `LR-VOICE-001` §4 |
| Termos/retention do RouterHub | BLOCKED | `LR-PROV-001` |
| Visão/multimodal como tema próprio | NOT RUN | `RESEARCH-ROADMAP.md` R-4 |
| Repositório público (deveria ser privado) | BLOCKED (403) | `DR-0006`; a decisão de manter a base pública foi reafirmada na conferência de 2026-11-26 (`audits/RECONCILIACAO-OPERACIONAL-2026-11-26.md` §6) |
| `BloomRX/Lia-Forge` ilegível (HTTP 403) e `BloomRX/Lia-Model-Lab` ausente (HTTP 404) para o token da sessão: **28** linhas de ponteiro não conferíveis (17 na tabela §2 do índice do Forge, 11 nas §2/§3 do do Model Lab) | NOT VERIFIABLE (2026-11-26) | `audits/RECONCILIACAO-OPERACIONAL-2026-11-26.md` §5, `projects/lia-forge/INDEX.md`, `projects/lia-model-lab/INDEX.md` |
| Busca vetorial local para a Lia: o `sqlite_exact` do MemPalace não elimina o download do embedder (~300 MB) | BLOCKED (ambiente sem rede) | `LR-AGENT-019` §5 |
| Fidelidade relativa entre vetorização paga e os vetores abertos: **não mensurável por contrato** — o §10 do Terms do PerfectVector proíbe usar entrada, saída, preview ou metadado em “evaluation, benchmarking” ou em validação de sistema concorrente; só consentimento escrito abre essa porta | BLOCKED (cláusula do fornecedor) | `LR-VEC-001` §5.4, §9 (R10), §11 (E16) |
| Retenção do editor on-line (≈3 meses) e do site (≈30 dias) do PerfectVector, e a **MCP Privacy Notice**: nenhuma das duas foi lida no documento-mestre | NOT RUN (fica para D-1) | `LR-VEC-001` §4 (P13), §11 (E17), `RESEARCH-ROADMAP.md` trilha D |
| QA de movimento (`motion-qa`), preview `webui` e qualquer afirmação sobre qualidade do resultado de camadas | BLOCKED (ambiente) | `LR-FORGE-025` §13 e E17 |
| Tamanho e SHA-256 do `face_landmarker.task` do MediaPipe não conferidos por download (`storage.googleapis.com` fora da allowlist do sandbox) | REPORTED, não CONFIRMED | `LR-FORGE-025` §9 e E18 |
| `Lia Design Foundation` não é projeto legível para esta sessão: HTTP 404 em `BloomRX/Lia-Design-Foundation`, `lia-design-foundation` e `Lia-Design` (2026-11-26), e **0** arquivos desta base o mencionavam antes desta rodada — o índice criado é **handoff**, não dossiê | NOT VERIFIABLE | `projects/lia-design-foundation/README.md`, `LR-VEC-001` §10 |
| Comparção local da alternativa aberta está só no VTracer: `inkscape`, `potrace`, `autotrace` e `vtracer` (CLI) não existem neste sandbox (só ImageMagick 6.9.11-60) | BLOCKED: FALTA_DEPENDENCIA | `LR-VEC-001` §8, `RESEARCH-ROADMAP.md` D-2 |
| Conteúdo novo dos **22** objetos com ≥30 commits desde a última verificação (11 deles no teto de 100 da API) não foi lido, instalado ou executado | `NOT_RUN` — a varredura de 2026-11-28 é conferência de ponteiro, não de conteúdo; gatilhos em `audits/REAUDIT-2026-11-28.md` §6 |
| Render, exemplos e suíte de testes do three.js: `test-unit`, `test-unit-addons`, `test-e2e`, `test-e2e-webgpu` | BLOCKED (sem Chromium no sandbox) | `LR-STUDIO-013` §12 (T8) e §14.1 |
| Taxa de download/adoção de `three` e dos pacotes MCP do entorno (`paprika3d`, `threejs-devtools-mcp`) | NOT RUN (`api.npmjs.org` fora da allowlist) — dava para fazer noutra máquina | `LR-STUDIO-013` §12 (T11) |
| Dos 10 objetos de MCP/app do inventário de three.js, 9 não foram executados; entre as Skills, só o `img2threejs` teve suíte rodada; `pascalorg/editor` e `google/three-live` só tiveram árvore e README lidos | NOT_RUN | `LR-STUDIO-013` §8.2, §8.5 e §14.5 |
| Custo de token por skill nunca medido na casa — a régua (`tiktoken`, `o200k_base`) não existe em nenhum arquivo da base | NOT RUN | `audits/TECH-TRANSFER-2026-11-28.md` §B-L10, §E-M3 |
| Nenhum gate interno amarra **requisito → evidência → aceite** em trabalho nosso: o protocolo regula dossiê de terceiro, e os ~15 números das rodadas são `REPORTED` sem linha em `data/testing/test-log.tsv` | ABERTO | `audits/TECH-TRANSFER-2026-11-28.md` §E-M1, §E.4-1 |
| Cobertura de ensaio: **36** `object_id` no `data/testing/test-log.tsv` contra **61** dossiês — 25 sem linha; somam-se 9 MCPs do Studio `NOT_RUN` e 24 capacidades do Forge sem evidência | CONFIRMED | `audits/TECH-TRANSFER-2026-11-28.md` §E-M2 |
| A issue #1 nomeia e a base não tem objeto: `Pixal3D`, `MeshFlow`, `SkinTokens`, `rtk`, `Blockbench`, `AStarGrid2D`, `RGBMocap`, `MoCapAnythingV2`, `GLTFExporter`, `gltf-transform` (0 arquivos cada) | FILA | `RESEARCH-BACKLOG.md` §5 itens 16–20 |
| Ponteiro divergente: o §5 do INDEX do `lia-agent-hub` liga o gap **E-4** a `LR-AGENT-002`, que é `tradermonty/claude-trading-skills`; a proposta de manifesto é `LR-AGENT-009` (`DR-0020`) | DIVERGÊNCIA | `audits/TECH-TRANSFER-2026-11-28.md` §E.2 |
| Colisão de número proposto: `DR-0019` é ao mesmo tempo o protocolo de links aceito (`decisions/ACCEPTED/`) e a "matriz capability × provider como gate de CI (proposta)" no §4-bis | DIVERGÊNCIA | `audits/TECH-TRANSFER-2026-11-28.md` §E.2 |
| **O `main` não é o produto**: 13 dos 14 repositórios próprios têm branch à frente da `main` (21/21 branches não-`main` com `ahead > 0`), **574** commits fora da `main` sem dupla contagem; em `ChibiCreate`, `3d-sprite`, `SilksongREA`, `animations-free` e `Lia-VRM-Tests` a `main` tem **1 arquivo** (14–18 B) | MEDIDO | `audits/INTERNAL-RECOVERY-2026-11-28.md` §1 · `data/inventory/internal-repos-2026-11-28.tsv` |
| Contrato de esqueleto já resolvido em casa: `3d-create/agent/bloom_agent/rig_profiles.py` (234 linhas / 10.248 B) declara **56** ossos canônicos, **30** de dedo, 4 perfis (`metahuman`/`vrm2`/`mixamo`/`custom`), importável sem `bpy` — nenhum índice da casa nomeia um esqueleto próprio, e o único dossiê de conformidade de rig da base (`LR-FORGE-024`, `raymond-van/animama-avatar-converter`) é de terceiro | MEDIDO | `audits/INTERNAL-RECOVERY-2026-11-28.md` §3.1 · `data/inventory/internal-components-2026-11-28.tsv` linha `F-A3` |
| **12 dos 14 repositórios próprios não têm licença legível**: API `license` = `null` em 13 e `NOASSERTION` em 1 (`Lia-Studio`); lido direto, só `Lia-Studio/LICENSE` (MIT, 1.539 B) e este repositório (`LICENSE.md`) existem — a regra da casa ("documento no repositório") está violada na própria casa | MEDIDO | `audits/INTERNAL-RECOVERY-2026-11-28.md` §6 item 7 · `data/inventory/internal-files-read-2026-11-28.tsv` |
| **383 MB de material de terceiros publicados na branch de produto**: `3d-create` `assets/` 169 arquivos / 290.588.957 B + `plugins/*.zip` 13 / 109.905.523 B (maior 87.779.394 B) contra o `plugins/README.md` do próprio repo ("uso pessoal/estudo; não redistribuir"), com `grep -c CREDITS` = **0** | CONFERIDO (risco, não pesquisa) | `audits/INTERNAL-RECOVERY-2026-11-28.md` §5 `R-1`/`R-2` |
| O DevKit da casa está **forkado em 5 cópias divergentes** — o `project_cli.py` da pasta tools com 69.003 / 67.982 / 64.159 / 63.959 / 63.586 B em 4 autores e 3 datas, `DevKit.bat` idêntico (blob `70111a72…`) em só 4 dos 5, e `Lia-Studio` não tem `devkit.json` na raiz (só o exemplo) — não há cópia canônica nomeada em lugar nenhum | CONFERIDO | `audits/INTERNAL-RECOVERY-2026-11-28.md` §6 item 6 · `data/inventory/internal-components-2026-11-28.tsv` linha `E-E5` |
| **12 nomes de produto citados nos índices sem repositório público legível**: 6 privados/não instalados (`Lia-Forge`, `waifus`, `maidcafe`, `localqwen`, `AgentToLia`, `agentgamedocs`) e 6 com 404 (`Lia-Model-Lab`, `Lia-Design-Foundation`, `Lia-Agent-Hub`, `LiaResearch`, `BloomRX.github.com`, `Lia-Skills`) — e `Lia-Forge` é o destinatário de 18 dos 44 handoffs | NÃO VERIFICADO (nenhum acesso pedido) | `audits/INTERNAL-RECOVERY-2026-11-28.md` §1.1 · `data/inventory/internal-access-2026-11-28.tsv` |
| **Fechamento de `S-C1` medido, não alegado**: o `Lia-Studio` mesclou o contrato de animação na `main` (`0e7b994919` → `6ef8f4cb1c`; 210 → 222 blobs, 6.079.814 → 6.158.259 B), com CI, 5 fixtures oficiais e `tools/verify_forge_v1_electron.cjs`; `compare/main...feat` = `behind` 1 | CONFERIDO (ponteiro) — execução do gate segue `REPORTED` | `audits/RECOVERY-FOLLOWUP-2026-11-29.md` §2.1 · `data/inventory/internal-recovery-tracking-2026-11-29.tsv` |
| Diretriz transversal do dono — **consolidação funcional, não fragmentação**: repositório de origem não é fronteira arquitetural, e **0** das 47 linhas da matriz pede módulo novo (as 5 perguntas resolvem em 1→8 · 2→15 · 3→14 · 4→7 · fora do filtro→3 · 5→**0**) | ACEITA como governança (`DR-0024`) · aplicada por releitura, sem rebaixar nenhuma linha | `decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md` · `data/inventory/internal-consolidation-map-2026-11-29.tsv` |
| `Efeitos visuais` é família **vazia** na recuperação (0 candidatos) e os **3 jogos** da casa (`ProjectRacers`, `waifus`, `maidcafe`) são ilegíveis (403) e **não** viram módulos — ficam como consumidores e ambientes de validação | REGISTRADO como limite; grafias medidas em 2026-11-29, conteúdo não lido | `audits/RECOVERY-FOLLOWUP-2026-11-29.md` §10.2 e §10.4 |
| O gap **E-7** do Hub deixou de ser pesquisa: virou **PR #1 `open`** (`a4bbb4749c`, 3 commits / 3 arquivos; `packager.py` +4.024 B e o teste de integridade +2.558 B sobre a `main`) e o README de catálogo é o **PR #2 `open`** (`67408b8bc6`) | AGUARDANDO FUSÃO — nenhum merge, nenhum arquivo de produto tocado por esta base | `audits/RECOVERY-FOLLOWUP-2026-11-29.md` §2.3 |
| Os dois P0 da recuperação continuam abertos e re-medidos: `3d-create@arena` com head inalterado (`9e4bc91f71`), `assets/` 169 / 290.588.957 B e `plugins/*.zip` 11 / 109.897.978 B em repositório público, 0 linhas `CREDITS` | ABERTO (risco) — o remédio já existe na casa: o Desktop versiona `robo-pendulo.LICENSE` (1.172 B) ao lado de `robo-pendulo.vrm` (47.888 B) | `audits/RECOVERY-FOLLOWUP-2026-11-29.md` §6 |
| A **Rodada 04** da issue #1 entrou na base: 345 de 836 IDs investigados, 6 frentes com aceite próprio, `alethe`+`RTK` no Hub (−93,3% / −71,0% de tokens **de conteúdo**, 48/48 evidências, 1 aviso perdido em 4 casos), 1.664 casos estruturais no Studio e a **transcrição do HairDeck em quarentena** (coincide com outro vídeo) | REPORTED — ensaios em Linux na máquina do dono; 0 linhas novas em `data/testing/test-log.tsv` | `audits/RECOVERY-FOLLOWUP-2026-11-29.md` §4 e §5 |
