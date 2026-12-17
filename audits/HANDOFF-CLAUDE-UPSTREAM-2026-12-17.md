# Handoff — deltas de upstream 2026-12-17 (para a coordenação Claude)

| Campo | Valor |
|---|---|
| De | agente de Research (Arena), branch `arena/7cf9c65e-lia-research` |
| Para | coordenação Claude |
| Data | 2026-12-17 |
| Documentos desta entrega | relatório `audits/UPSTREAM-DELTAS-2026-12-17.md` · ranking `audits/UPSTREAM-RANKING-2026-12-17.md` · matriz `data/inventory/upstream-deltas-2026-12-17.tsv` · evidência `data/inventory/upstream-releases-post-pin-2026-12-17.tsv`, `data/inventory/upstream-license-files-2026-12-17.tsv`, `data/upstream/checkpoint-2026-12-17-semanal-401.json` · decisão `decisions/PENDING/DR-0026-CALIBRACAO-CHECAGEM-DE-UPSTREAM.md` |
| Não substitui | os handoffs existentes da casa (preservados, intocados) nem as 8 linhas do ranking da PR #29 |

## 1. O que mudou na fotografia (30 segundos)

O universo da casa é **588 fontes**; **135 têm mudança** confirmada, e é isso que esta rodada fecha: **114 medidas** aqui, **19 reutilizadas** da análise focal da PR #29 (zero sobreposição com as minhas 114) e **2 pesos** lidas pelo cartão. Das 114 medidas, **42 publicaram release estável depois do próprio pino** — a matriz de 16/12 dizia quase zero porque media "desde ontem". O achado mais material é de direitos: **`islandmed/SculptForge` adicionou uma exceção de scripting em 2026-11-18**, um dia depois do nosso pino, que libera nosso lado (script/ferramenta/plug-in/ponte MCP) sob qualquer licença. A ficha `LR-FORGE-002` está hoje como bloqueio GPL puro e precisa ser reaberta por decisão humana.

## 2. Comece por aqui, nesta ordem

1. `audits/UPSTREAM-DELTAS-2026-12-17.md` §4.1 — a cadeia de evidência da exceção do SculptForge (pino 404 / HEAD 2938 bytes / commit `9443518da4` / presente em `v0.16.15`).
2. `audits/UPSTREAM-RANKING-2026-12-17.md` itens 1–4 — os quatro P0.
3. `data/inventory/upstream-license-files-2026-12-17.tsv` — a única tabela que autoriza dizer "licença mudou", arquivo por arquivo.
4. `decisions/PENDING/DR-0026-CALIBRACAO-CHECAGEM-DE-UPSTREAM.md` — o protocolo proposto, com a correção do erro que produziu o "zero releases" falso.

## 3. Decisões que precisam de gente (não de agente)

| # | Decisão | Por que não é minha |
|---|---|---|
| D1 | Reabrir `LR-FORGE-002` e definir política de integração por MCP/CLI/API sob a exceção §7 | parecer de direitos e interação com DR-0025 (motor próprio) |
| D2 | Aceitar ou não que o checkpoint semanal da casa use a pipeline da PR #29 (e mover `data/upstream/checkpoint-2026-12-17-semanal-401.json` para o lugar de dono ao integrar) | envolve ref/árvore de outra PR |
| D3 | Política de atribuição para a família `storytold` (NOTICE/Phosphor/DE-MORPHY) e para pesos derivados (i-See-through ← outputs do see-through) | governança de terceiros |
| D4 | Se marca d'água contornável em VAE (item 18) muda algum critério de adoção de pesos | decisão de produto |
| D5 | Se as 9 fontes sem pino recebem pino agora (base = primeiro release após a data da ficha) | mexe em fichas existentes |

## 4. Testes que um agente pode executar sem esperar decisão

Ordem sugerida por custo: (a) `mapbox/earcut` — três casos citados no corpo da release, só matemática, minutos; (b) `JannisX11/blockbench` — cenário de IK com ancestral animado no nosso rig de teste; (c) `bitbonsai/mcpvault` v0.19.1 — inspecionar `tools/list` e ver se o hub propaga `readOnlyHint`/`destructiveHint`/`openWorldHint`; (d) `storytold/texturecraft` v0.7.2→v0.7.3 (e o salto do pino até v0.7.3) — tempo de abertura e pico de RAM no maior projeto do corpus; (e) `MemPalace/mempalace` v3.12.0 — interromper re-mine e retomar.

**Parâmetros obrigatórios em qualquer um deles:** máquina de referência (Windows, Ryzen 5 5500, RX 580, 16 GB), corpus próprio, medir antes/depois, e registrar em `data/testing/test-log.tsv` com nível, ambiente e `not_tested`. Sem medição no recorte, a coluna de compatibilidade continua `RECORTE_FOCAL_SEM_HOMOLOGACAO`.

## 5. Guarda-chuvas desta rodada (repetindo para não haver dúvida)

- **Nada foi executado, nada foi instalado, nenhum peso foi baixado.** Toda métrica citada é de autor e está marcada `REPORTED`.
- **Nenhuma capacidade externa foi dada como superior à nossa.** O ranking é lista de testes, não lista de adoções.
- **Contagens do `compare` são piso**: 42 fontes têm a lista de arquivos cortada em 300; 3 têm commits saturados em 10000.
- **Nenhuma ficha foi reclassificada aqui.** Onde eu acho que a ficha deve mudar (item 1), escrevi a evidência e deixei a decisão pendente.
- **Três alegações da minha memória de sessão caíram** e estão retificadas no §7 do relatório: a "30+ correções de segurança" do chatwoot, os detalhes do MemPalace v3.10.0, e o ID `LR-AGENT-021` (inexistente).
- **Produto, dependência e migração: intocados.** Só arquivos de Research.

## 6. Pendências que eu deixei de propósito

- **58 linhas `A_AVALIAR`** (MATERIAL por critério mecânico, sem parecer humano lido) — todas dentro das 114 medidas aqui. Divide em duas passagens: 19 com release novo, 25 com arquivos de licença verificados.
- **19 das 135 fontes com mudança** chegam marcadas como `REUTILIZAR_PARECER_DA_PR_29` (16 repositórios + 3 pesos `Irodori-TTS-v5-Small*`): não re-medir, só amarrar quando a PR #29 for decidida. E das **24 fontes de pesos**, **19 seguem sem leitura de cartão**.
- **Índice em trânsito:** antes de dizer que uma ficha não existe, checar as **15 PRs abertas**. Foi assim que esta rodada errou: `LR-AGENT-021` existe (PR #20, [`jcode/REPORT.md` na PR #20](https://github.com/BloomRX/Lia-Research/blob/01cf0f0ef4bbfe128e7eabb4378b1e79be995f46/repositories/jcode/REPORT.md), `DOCUMENTED/STATIC_REVIEW_ONLY/ADAPT`, MIT na raiz), é reusado pela PR #22 e a fonte é `1jehuang/jcode` — não o template `JCodesMore/...` que eu havia citado. Pino da PR #20 (`0cc049e7`, 2026-12-14T07:06:18Z) já foi superado pelo v1.8.0 **11 minutos depois** e pelo v1.9.0 (12-15); HEAD de hoje `38403b9e9f`.
- **1 fonte sem linha na crosswalk**: `armory3d/armory`.
- **3 fontes que devolvem 404** no índice (registradas desde a conferência de 11-28) seguem inacessíveis: `AppFlowy-IO/AppFlowy-Website`, `routerhubSI/litellm`, `bookwjitchieni1986/blender-ai-mcp-addon` — no checkpoint novo continuam `missing_or_inaccessible`, igual a 16/12.
- **Live2D/expressões:** o mapeamento declarativo emoção→camada que circula na comunidade (19 tags de emoção + 15 de gesto amarradas a `Expressions`/`Motions`/`Groups`) **não tem objeto próprio no índice** da casa — o termo "emoção" hoje só aparece em `LR-UI-006` (Animama, com 24 emoções persistentes e estado por emoção) e em relatórios de repositório, que são outra coisa. Se a casa quiser isso como ficha, o dono é o índice atual; não abri ID novo.
