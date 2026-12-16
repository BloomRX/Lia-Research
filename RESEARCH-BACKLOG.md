# Triagem de entrada — 20 itens recebidos (2026-11-17)

| Campo | Valor |
|---|---|
| Data | 2026-11-17 |
| Origem | lista do proprietário (11 repositórios + 9 sites/serviços) + 6 candidatos adicionais |
| Natureza | **triagem, não relatório**. Nada aqui foi executado; cada linha diz o que falta |
| Regra usada | repo → relatório com pin de SHA; site/serviço → análise de função e de como usar/reimplementar |
| Estado desta fila | 20 recebidos: **5 publicados** (`LR-AGENT-011`, `LR-SEC-007`, `LR-MODEL-006`, `LR-MCP-005`, `LR-AGENT-019`), **15 triados** — os dois últimos saíram em 2026-11-26, com a comparação pedida no item 2 de §5 |
| Natureza do registro | linha de triagem **não** é pesquisa: nenhum item aqui é `DOCUMENTED` só por estar na tabela |

> **Como ler.** `INTAKE-nn` é o número da triagem, **não** é ID de pesquisa. ID (`LR-...`)
> só existe quando o relatório é publicado — a tabela diz quais já saíram.
> Prioridade: **A** = serve a decisão agora · **B** = serve, mas depois · **C** = não serve
> ao ecossistema (registrado para não voltar à mesa).

## 1. Os 11 repositórios

| # | Repositório | O que é | Licença | ★ | Prioridade | Situação |
|---|---|---|---|---:|---|---|
| 01 | `akitaonrails/ai-memory` | memória de longo prazo multi-harness para agentes de código, com *handoff* tipado entre Claude Code/Codex/etc. (Rust) | MIT | 16.172 | **A** | **PUBLICADO** — `LR-AGENT-011` |
| 02 | `cloudflare/security-audit-skill` | Skill de auditoria de segurança em fases, com achados verificáveis; tem arquivo específico de **desktop/Electron/IPC** e **AI/LLM** | MIT | 75.939 | **A** | **PUBLICADO** — `LR-SEC-007` |
| 03 | `tashfeenahmed/freellmapi` | agrega 87 free tiers num `/v1` compatível com OpenAI; roteamento, failover, chaves cifradas, orçamento por chave | MIT | 55.337 | **A** | **PUBLICADO** — `LR-MODEL-006` |
| 04 | `bitbonsai/mcpvault` | servidor MCP para acesso seguro a um vault Obsidian (TypeScript) | MIT | 1.733 (re-medido 2026-11-26; 1.726 na triagem de 2026-11-17) | B | **relatório publicado**: `LR-MCP-005` (`repositories/mcpvault/REPORT.md`) — TESTED, `LOCAL_TESTS_PASS`; recomendação ADAPT só como código de referência; uso da Lia resolvido em `LR-CMP-006` |
| 05 | `mempalace/mempalace` | sistema de memória para IA com ChromaDB, MCP, "best-benchmarked" (Python) | MIT | 60.718 (re-medido 2026-11-26; 60.634 na triagem) | B | **relatório publicado**: `LR-AGENT-019` (`repositories/mempalace/REPORT.md`) — PARTIALLY_TESTED, `PARTIAL`; a comparação com `ai-memory` e mcpvault está em `LR-CMP-006` §3 |
| 06 | `getsentry/skills` | Skills que o time do Sentry usa no desenvolvimento (Python, 1,3 MB) | Apache-2.0 | 1.187 | B | triado — padrão de autoria de Skill |
| 07 | `briiirussell/cybersecurity-skills` | Skills de segurança para agentes de código (JS, 2 MB) | MIT | 526 | B | triado — sobrepõe `LR-SEC-007`; comparar |
| 08 | `chenxiachan/textfold` | "dobra" papers/páginas/arquivos em 5 níveis de detalhe, com zoom semântico (Python) | Apache-2.0 | 1.286 | B | triado — ideia útil para leitura longa |
| 09 | `erkamyaman/rust-anything` | migra app para Rust peça por peça, conferindo comportamento gravado a cada passo (Rust) | MIT | 5.540 | B | triado — técnica de verificação diferencial |
| 10 | `Bodila51/gtavi-claudecode` | plugin que transforma lives de GTA 6 em cortes verticais para redes (Python) | MIT | 1.001 | C | triado — domínio fora do escopo; pipeline de corte é a única parte reaproveitável || 11 | `net-merge/net-merge` | agrega várias conexões de internet ao mesmo tempo (Go, WAN/TUN) | MIT | 3.431 | C | triado — não há requisito de rede nos apps |

## 2. Os 9 sites e serviços

| # | Endereço | O que é | Relevância | Prioridade | Situação |
|---|---|---|---|---|---|
| 12 | `canirunai.kc1t.com` | calculadora de compatibilidade hardware↔modelo (116 modelos), detecção por WebGL e `npx can-i-run-ai` | **alta** — ataca direto o `LR-HW-001` (RX 580) e o "44 catalogados / 0 validados" | **A** | triado — usar como **pré-filtro**, nunca como medição |
| 13 | `docs.astral.sh/uv` | gerenciador de pacotes/projetos Python em Rust (`astral-sh/uv`, Apache-2.0, ★92.434) | média — tooling dos scripts Python da Lia | B | triado |
| 14 | `graphify.com` | SaaS (YC) de grafo de código consultável por MCP, com motor open source; afirma ★150.753 e 15,2 M repos indexados | média — reduz tokens ao dar grafo em vez de repo ao agente | B | triado — **licença do motor não verificada** |
| 15 | `obsidian.md` | app de notas local-first; **proprietário** (gratuito para uso pessoal, pago para uso comercial) | média — memória/documentos do usuário | B | triado — ⚠️ verificar termos comerciais antes de integrar |
| 16 | `kc1t.com/…/memoria-para-suas-ias` | artigo sobre memória para IAs (mesmo autor do CanIRunAI) | baixa — conteúdo, não ferramenta | C | triado — ler só se for escrever sobre memória |
| 17 | `lousa-ia.vercel.app` | "lousa" (quadro) com IA na web | baixa — depende do que faz na prática; não inspecionado a fundo | C | triado — `UNVERIFIED` |
| 18 | `owasp.org/projects/top-ten` | OWASP Top 10 (padrão de referência de risco web) | **alta** — vocabulário comum para as auditorias de segurança | **A** | triado — adotar como *checklist* citada, não como ferramenta |
| 19 | `sentry.io/welcome` | plataforma de observabilidade de erro (SaaS, com SDK open source) | média — é a lacuna `R-2` (observabilidade nunca pesquisada) | B | triado — o *padrão* de captura de erro importa mais que o produto |
| 20 | `github.com/topics/ai-qa` | **lista** de repositórios de QA com IA | média — fonte para a próxima rodada (ver §3) | B | triado — lista, não objeto |

## 3. Candidatos adicionais (para a próxima fila, medidos por API)

**Estado honesto: `TRIAGED`.** Estes seis foram medidos por API do GitHub (nome, licença,
estrelas, descrição). Nenhum README foi lido, nenhuma licença foi aberta no arquivo. Não
existe relatório e não existe ID — dizer "avaliado" aqui seria mentira.

| Repositório | O que é | Licença | ★ | Por que entra na fila |
|---|---|---|---:|---|
| `promptfoo/promptfoo` | teste/red-team de prompt, agente e RAG | MIT | 27.477 | responde direto ao "0 Skills medidas" (`LR-AGENT-009` V6) |
| `confident-ai/deepeval` | framework de avaliação de LLM | Apache-2.0 | 19.570 | métricas de avaliação sem depender de SaaS |
| `langfuse/langfuse` | observabilidade de LLM (self-host) | NOASSERTION | 37.649 | preenche a lacuna de observabilidade `R-2` |
| `BerriAI/litellm` | gateway/proxy para 100+ provedores | NOASSERTION | 63.580 | é o **upstream** do gateway rejeitado em `LR-PROV-001`; avaliar a origem, não o fork |
| `modelcontextprotocol/servers` | servidores MCP de referência | NOASSERTION | 92.121 | base para o `LR-MCP-002` |
| `astral-sh/uv` | gerenciador Python em Rust | Apache-2.0 | 92.434 | já nesta lista (item 13) |

## 4. O que a triagem já permite concluir

| Conclusão | Base |
|---|---|
| O tema dominante desta lista é **memória de agente** e **Skills de segurança** | itens 01, 04, 05, 06, 07, 02 |
| Três objetos concorrem entre si — `ai-memory` × `mempalace` × `mcpvault` | 01, 05, 04 |
| Dois objetos vivem na fronteira da legalidade de termos de uso — `freellmapi` (free tiers) e `graphify`/`obsidian` (serviço/proprietário) | 03, 14, 15 |
| Só um item fala do hardware real da Lia de forma útil | 12 (`canirunai`) — e ele **estima**, não mede |
| Nenhum item, sozinho, resolve o maior buraco da base: **nada validado em execução** | `LR-AGENT-009` V6, 44/0 modelos |

## 5. Próxima fila (proposta, sem promessa de data)

| Ordem | O que | Por quê agora |
|---|---|---|
| 1 | `LR-SEC-007` §desktop/IPC aplicado ao Lia-Project | é o único material já lido que fala de **Electron/IPC local** |
| 2 | Comparar `ai-memory` × `mempalace` × `mcpvault` num único digest | **feito em 2026-11-26**: `LR-CMP-006` (`comparisons/MD-NOTES-INTEGRATION.md`) — um arquivo, três fornecedores + a memória do Project, com recomendação mínima, alternativa e handoff. O item veio da pendência aberta em 2026-11-20 (`LR-AGENT-011` §10: "mempalace (60 mil ★) não foi comparado") |
| 3 | `promptfoo` como resposta ao V6 (medir Skill de verdade) | fecha a lacuna mais antiga da base |
| 4 | `canirunai` como pré-filtro do catálogo de 44 modelos | dá utilidade imediata sem prometer medição |
| 5 | `langfuse` × `sentry` para a lacuna `R-2` | observabilidade nunca pesquisada |
| 6 | Vectorização: **Inkscape 1.4.4 + Potrace 1.16 no mesmo harness** dos 4 casos sintéticos do VTracer | é o único passo que dá à Lia um número próprio sem depender do contrato de um terceiro — `LR-VEC-001` §8 e a trilha D-2 do roadmap |
| 7 | Passar os **dois validadores de Skill abertos** (`LR-AGENT-016` `skillcheck` e `LR-AGENT-017` `skill-auditor`) sobre a `.agents/skills/still2rig-psd/SKILL.md` de 462 linhas | é a única Skill de terceiro desta base que **contém números de tolerância e um teto de 12 chamadas**; `LR-CMP-004` mediu os gates em 173 pacotes e nunca viu um caso assim (`LR-FORGE-025` §13)
| 8 | Auditar **`shitagaki-lab/see-through`** (★5.938 em 2026-11-28, Apache-2.0, **0 releases**, pin `7f139bb2…` de 2026-08-05 com ~49 commits atrás do HEAD) | é o motor de decomposição real por trás do `LR-FORGE-025`, e o próprio dossiê o aponta como "o objeto a auditar, não este orquestrador". A base afirmava desde 2026-11-27 que ele estava "na fila em `RESEARCH-ROADMAP.md` P-16": **não havia P-16 nem este item** — a fila é aqui, aberta em 2026-11-28 (`projects/lia-forge/INDEX.md` §7 retificado) |
| 9 | Executar **`DmitriyGolub/threejs-devtools-mcp`** (★136, MIT, npm `0.5.0` de 2026-10-14) e ler **`LICENSE` de `modelcontextprotocol/ext-apps`** (a API detecta `NOASSERTION`) | o inventário de `LR-STUDIO-013` §8.2 tem 7 MCPs de three.js e **nenhum foi aberto por dentro**; o que importa num servidor que "inspeciona e **edita** cena, material e shader em tempo real" é o canal de escrita no runtime do app — exatamente a classe de risco que `LR-SEC-008` trata por metadado e nenhuma medição nossa cobre. O `LICENSE` do repo do MCP Apps é pré-requisito de qualquer uso do exemplo oficial |
| 10 | Rodar os dois validadores abertos (`LR-AGENT-016` `skillcheck`, `LR-AGENT-017` `skill-auditor`) sobre **`SKILL.md` do `img2threejs` v2.0.1** (466 linhas / 4.234 palavras) | é o primeiro caso conhecido em que o autor **já orçou a própria Skill** (`scripts/ci/skill-budget.json`: teto 4.300 palavras, baseline 4.102): a saída do validador pode ser confrontada com o portão do autor, e não só com o nosso gosto — o complemento direto do item 7 |
| 11 | Unificar o **ciclo de revisão** declarado: `governance/RESEARCH-GOVERNANCE.md` §7 diz 60–90 dias para
  repositório ativo e 90 para segurança; `RESEARCH-INDEX.md` diz 180 dias. Os dossiês usam os dois, e 24 deles
  carregam uma segunda linha `| Próxima revisão | 90 dias. |` em duração (não data) dentro do bloco de
  reauditoria — `daytona` tem três. Escolher um texto só e fazer os cabeçalhos baterem |
  Achados (i) e (ii) da amostragem de 11,5% registrada na rodada de 2026-11-28 |

| 12 | **Reler o conteúdo novo dos 11 objetos no teto da varredura** (`plannotator`, `artcraft`, `ai-memory`,
  `cap`, `ha-mcp`, `misterdownloadmanager`, `openidea`, `ragflow`, `sculptforge`, `vercel-ui`,
  `claude-trading-skills`), começando pelos quatro que têm `ADAPT` **e** release nova: `ha-mcp` (≥100 commits,
  `v9.3.0` @2026-11-25), `ai-memory` (`v3.6.4` @2026-11-27), `plannotator` (`v0.29.6` @2026-11-27),
  `sculptforge` (seis releases em 8 dias) | varredura de 2026-11-28: a conferência foi de ponteiro, não de conteúdo |
| 13 | Registrar a clonagem `blender-ai-copilot-*` como **padrão**, não como objeto: 8 repositórios com o mesmo
  asset de 12.849.331 B e ★494–518, criados no mesmo dia — e re-medir se seguem no ar | `LR-SEC-008` §final;
  o hash continua NÃO VERIFICADO (host de assets fora da allowlist do sandbox) |
| 14 | Decidir o que fazer de um objeto cujo upstream **some**: `LR-SEC-008` e `LR-PROV-001` agora têm
  `existe=NAO` na saída bruta, e a evidência de licença do primeiro passou a ser o registro do dossiê, não o
  arquivo | pergunta de política para `governance/LICENSE-AND-PROVENANCE-POLICY.md` §7 |
| 15 | `LR-FORGE-013` (`anymachine`): o commit analisado está fora da história do `main` — re-escolher o
  ponteiro (tag? branch? o HEAD de hoje?) antes de qualquer nova leitura | `compare` = `behind`, 18 atrás |
| 16 | Abrir dossiê de **`rtk-ai/rtk`** lendo `engine/LICENSE`, `DISCLAIMER.md`, `INSTALL.md` e `CHANGELOG.md` — e
  reconciliar a release `v1.2.1` com `[package] version = "0.49.0"` na `develop` — **antes** de qualquer ensaio de
  uso na bancada | é a referência pública com maior impacto direto no Hub (★88.065, `v1.2.1` @ 2026-11-19) e a única
  com **dual-license** (CLI Apache-2.0 + núcleo `rtk-engine` BUSL-1.1 linkado no binário); números da issue:
  100.872→18.216 e 70.212→26.520 tokens, 72→48 chamadas, fixture 35.630→357 bytes com alerta/erro/exit code
  preservados — nada disso foi reexecutado aqui (`audits/TECH-TRANSFER-2026-11-28.md` §B.3, item 16 da fila §7) |
| 17 | Triagem em bloco do eixo 3D que a issue executou: **`TencentARC/Pixal3D`** (MIT, `master` @ 2026-09-01,
  ★2.700, **0 releases e 0 tags** → pin só por commit), **`pixelartistry/PixelArtistry-Pixal3D-Multiview`** (MIT,
  ★34), **`facebookresearch/meshflow`** (`NOASSERTION`, `LICENSE` de 11.485 B, ★533) e
  **`Aero-Ex/ComfyUI-SkinTokens`** (MIT, ★89) — uma linha de inventário cada, dossiê só para o que passar |
  geração/retopo são o pedido explícito da Rodada 02/03 e 0 arquivo da base os menciona hoje |
| 18 | Decidir **o que a casa pode registrar** sobre o UltraTex depois de lida a licença: o `README.md` de
  **`pixelartistry/PixelArtistry-UltraTex`** confirma a afirmação da issue — `FLUX.2 Klein base 9B` (e os GGUF) sob a
  **FLUX Non-Commercial License v2.1** da Black Forest Labs, `LICENSE` **MIT só para os arquivos autorais**, node pack
  do `MostAadTech` **GPL-3.0 desde a v2.0**, e **saídas** de textura liberadas para uso comercial **exceto** treinar
  modelo concorrente | a pergunta de licença está **respondida nesta rodada** (§A.8); o que sobra é de política de
  registro: pode-se documentar o *formato* do pipeline sem autorizar o *uso do modelo* — e o mesmo `LICENSE` de
  `pixelartistry/PixelArtistry-Split-Character` foi lido (MIT parcial) |
| 19 | Decidir o encaixe dos três que a base não tem e a engine exige: **`godotengine/godot`** (MIT, `master` @
  2026-11-26 — 0 linhas de Godot nos 61 objetos do índice), **`JannisX11/blockbench`** (**GPL-3.0**, `v5.2.2` @
  2026-10-08 → usar o precedente de parecer do `DR-0013`, e como app externo) e **`openai/tiktoken`** (MIT) como
  régua de medição; e fechar o descarte de **`AniMotionLab/MoCapAnythingV2`** (★2, sem `LICENSE`, 2 contribuidores)
  | são APIs/réguas/contratos de requisito, não adoções — `DR-0019` §4.6 pede linha de inventário, não dossiê |
| 20 | Medir **custo de token por skill** na carga real da casa (saída de `tools/build_catalog.py --check`,
  `tools/validate.py` e `tools/test_validate.py`) com `tiktoken` `o200k_base`, e escrever o protótipo de
  **manifesto com lote + checkpoint + retomada** do `LR-AGENT-009` dentro desta base, sem tocar no Hub | fecha a
  lacuna declarada `NOT RUN` de custo (§E-M3) e dá número ao gap **E-4** antes de qualquer decisão de produto |

| 21 | **Tirar os 383 MB de material de terceiros da branch de produto**: `BloomRX/3d-create@9e4bc91f71` tem `assets/` com **169 arquivos / 290.588.957 B** e `plugins/*.zip` com **13 / 109.905.523 B** (maior blob 87.779.394 B), contra o `plugins/README.md` do próprio repositório ("uso pessoal/estudo; não redistribuir"), e `grep -c CREDITS` na árvore = **0**. Ação proposta ao dono: `git rm --cached` na branch (histórico intacto), `CREDITS.md` por arquivo e a decisão LFS-fora-do-git | **P0** da matriz (`R-1`/`R-2`): é repositório público, e nada que esteja ali pode ser recomendado para reuso enquanto estiver |
| 22 | Publicar **`LICENSE` própria** nos **12** repositórios que não têm — a API devolve `license: null` em 13 e `NOASSERTION` em 1; lido direto, só `Lia-Studio/LICENSE` (MIT, 1.539 B) e este repositório (`LICENSE.md`, 1.087 B) existem, e os outros **10 testados** dão 404 — e escrever a regra em `governance/LICENSE-AND-PROVENANCE-POLICY.md` | sem licença própria, "reutilizar o que é nosso" vira "assumir risco sobre o que é nosso"; é pré-requisito de qualquer `F-A*` virar código (`audits/INTERNAL-RECOVERY-2026-11-28.md` §6 item 7) |
| 23 | Fechar as **5 decisões de branch** abertas com uma pergunta única ao dono — *mesclar na `main`, reabrir ou arquivar?* — `Lia-Studio@feat/forge-v1-json-workspace-20261126` (22 commits / 18 arquivos), `Lia-AgentHub@feat/file-provenance-pilot-20261126` (3 / 3), `Lia-Project@codex/forge-humanoid-stage` (4 / 15), `Lia-Project@codex/desktop-home-v2-r04` (2 / 29), `LiaVoiceStudio@arena/e6163ffc-liavoicestudio` (40 / 300) | é a rodada 34 proposta no fim do digest: enquanto a resposta não existir, cada rodada descobre por acaso o que já foi feito — e o merge do Hub é o que fecha o gap **E-7** sem escrever nada novo |
| 24 | Nomear a **cópia canônica do DevKit** e obrigar o `devkit.json` na raiz de cada produto: o script `project_cli.py` da pasta tools existe em **5 tamanhos** (69.003 `3d-create` · 67.982 `Lia-Project` · 64.159 `3d-sprite` · 63.959 `Lia-Go` · 63.586 `Lia-Studio`) com 4 autores e 3 datas, `DevKit.bat` é **idêntico** (blob `70111a72…`) em 4 dos 5 e diferente (5.604 B) no `Lia-Project`; só o `Lia-Studio` não tem o `devkit.json` na raiz (tem o exemplo na pasta tools) | sem canônico nomeado, o item **1** desta fila continua reproduzindo cinco coisas diferentes (`E-E5`) |
| 25 | Adotar o contrato de esqueleto que a casa já escreveu — `3d-create/agent/bloom_agent/rig_profiles.py` (234 linhas / 10.248 B): **56** ossos em `CANONICAL_BONES`, **50** com par `.L/.R`, **30** de dedo (`thumb/index/middle/ring/pinky.1–3`), 4 perfis (`metahuman`/`vrm2`/`mixamo`/`custom`), importável sem `bpy` — e registrar nos índices que a casa **tem** esqueleto canônico nomeado (56 ossos) — hoje nenhum índice da base nomeia um, e o único dossiê de rig da base (`LR-FORGE-024`, `raymond-van/animama-avatar-converter`) aponta para terceiro | é a linha mais barata da matriz (`F-A3`, `reutilização` pura): evita reimplementar dentro de produto um vocabulário que já está escrito, testável e versionado (`audits/INTERNAL-RECOVERY-2026-11-28.md` §4.1, linha `F-A3`) |
| 26 | Fechar as **4 decisões de branch** que sobraram (a quinta se fechou sozinha): `Lia-AgentHub` PR #1 e PR #2 `open` (`a4bbb4749c` / `67408b8bc6`), `Lia-Project@codex/forge-humanoid-stage` (`e42ac87a74`, ahead 6 / 16 arquivos), `Lia-Project@codex/desktop-home-v2-r04` (parado em `77ff5885d5`), `LiaVoiceStudio@arena/e6163ffc-liavoicestudio` (head `464d2455f5`) — pergunta única ao dono: **mesclar, reabrir ou arquivar** | é o que transforma a matriz em fila: 32 das 47 linhas seguem sem decisão (31 `AGUARDANDO` + 1 `AGUARDANDO DONO`) exatamente por isso (`audits/RECOVERY-FOLLOWUP-2026-11-29.md` §1 e §3) |
| 27 | Escrever o **protocolo dos 4 casos de aviso perdido** do `RTK` (a issue relata que ele «preservou códigos de saída e falhas, mas perdeu um aviso novo nos quatro casos») como fixture da frente de qualidade, copiando o formato das 5 fixtures `forge-v1-official` que acabaram de entrar na `main` do Studio | é o único modo de responder ao aceite da Rodada 04 sem Windows e sem API paga — e testa exatamente o que o gate de proveniência do Hub existe para pegar |
| 28 | Converter os **6 defeitos da fixture multiview** (Rodada 04) em linhas de portão dentro do `quality_gates.yaml` do `ChibiCreate` (2.366 B; hoje declara `INPUT_VALID` ≥512/≤67.108.864 px e `max_semitransparent_ratio: 0.15`) | a casa tem o portão e o nó de projeção (`F-A10`: 9 arquivos / 67.106 B, MIT, 3 testes de CPU); falta o conjunto de defeitos, que é dado, não código |
| 29 | Abrir **uma** linha em `governance/LICENSE-AND-PROVENANCE-POLICY.md`: licença de artefato de terceiro registrada **no arquivo ao lado** (`<asset>.LICENSE`), citando e datando o precedente do Desktop (`robo-pendulo.LICENSE`, 1.172 B) | é o caminho mais barato para o `R-1`/`R-2` e casa com o `F-A12` (índice «gerado por script, não edite à mão») — 12 dos 14 repositórios próprios seguem sem `LICENSE` |
| 30 | Reexecutar a **régua de 5 estados** só para as **18** linhas P0/P1 (P0 2 + P1 16) contra as árvores dos 4 produtos e os `compare` das branches, atualizando `data/inventory/internal-recovery-tracking-2026-11-29.tsv` | acompanhamento é estrutural: 3 ponteiros se mexeram em um dia e a base não teria visto nada sem a conferência (`audits/RECOVERY-FOLLOWUP-2026-11-29.md` §8.4) |
| 31 | Reescrever os **44 handoffs** para que cada linha nomeie **o componente do destino que cresce** (arquivo/módulo real na `main` do produto), além do componente de origem — o mapa de famílias (`data/inventory/internal-consolidation-map-2026-11-29.tsv`) já traz o par família/pergunta-que-resolve para as 47 linhas | é o que impede a leitura «repositório antigo ⇒ módulo novo»: enquanto o destino não tiver nome, qualquer proposta vira criação (`DR-0024`, `MISSION.md` §4.1) |
| 32 | Pedir ao dono a **classe de 5 nomes** que a pesquisa não tem direito de definir (`Lia-Go`, `SilksongREA`, `agentgamedocs`, `AgentToLia`, `localqwen`) e confirmar a grafia canônica dos três jogos (`ProjectRacers` · `waifus` · `maidcafe`, medidos por 403 em 2026-11-29; `MaidCat-Cafe` e variantes hifenizadas dão 404) | classificação é decisão do dono; a pesquisa só registra o que mediu — e grafia errada de repositório publicada na base vira alegação falsa |
| 33 | Estender o `tools/validate.py` (nada novo: é o gate que já existe) com uma verificação de **consolidação**: linha de matriz cujo `estrategia` contenha verbo de criação precisa ter as 5 perguntas respondidas e um alvo nomeado no produto destino | hoje **nada** impede esta base de recomendar um módulo novo; a política do `DR-0024` é texto, e texto sem gate envelhece na próxima rodada |
| 34 | Consolidar o **catálogo de capacidades** em um índice só (é a linha `E-E7`: «registro de capacidades do ecossistema»), navegável pelas famílias (3D · 2D · animação · VFX · infraestrutura) e pelas **12** chaves de centralização da diretriz (gestão de projetos · Asset Bank · catálogo · provedores · backends · workflows · receitas · histórico · proveniência · licenciamento · validação · exportação) | é o oposto de fragmentação: os produtos consultam a mesma lista em vez de manter seis divergentes — e o catálogo já existe, falta apontar para ele |
| 35 | Usar um **projeto de jogo** como primeiro consumidor real de um gate que já existe (o `forge-v1-contract.yml` mesclado do Studio ou o verificador de avatar nativo do Desktop) e registrar a execução em `data/testing/test-log.tsv` — sem criar harness, sem criar módulo, sem gameplay dentro dos produtos | é a única saída para a régua presa em «validação real: nenhuma» (0 das 47 linhas; `test-log.tsv` tem 56 registros e 0 primeiro-party), e cumpre a diretriz no sentido inverso: o jogo valida o produto, não o contrário |
| 36 | Reconciliar `RESEARCH-INDEX.md` §4-bis com os registros escritos: `DR-0019` aparece **duas vezes** (como proposta «matriz capability × provider como gate de CI» e como o arquivo aceito `DR-0019-PROTOCOLO-CONTINUO-DE-LINKS.md`) e as propostas `DR-0020`–`DR-0023` seguem sem arquivo — decisão do dono: **renumerar as propostas ou abrir os registros**. Foi por isso que a diretriz de consolidação entrou como **`DR-0024`**, pulando os ids em uso por referência | id duplicado em índice canônico é o tipo de erro que faz uma citação apontar para a decisão errada; a base tem `tools/validate.py` para caminho, mas nada para colisão de id de decisão |
| 37 | Fechar as três pendências que a `DR-0025` **não** decide: **stack** entre as cinco alternativas de `cross-project/forge-engine/docs/PLANO-E-DECISOES.md`, **bibliotecas** com versão/SBOM/direitos por pacote, e **primeiro piloto** (o estudo propõe o Kit Sinalizador). Antes de qualquer linha disso virar código, o baseline M0 precisa ser lido no produto real por quem tem acesso — esta base não toca produto (`MISSION.md` §5) |
| 38 | Completar G2-1 no importador editorial e no Windows. O [recibo Linux headless](cross-project/forge-engine/experiments/plan-to-level/resultados.json) já registra os três cenários físicos e os dois hashes RGBA8. Priorizar o percurso no runtime e a textura importada |
| 39 | Reexecutar as provas no ambiente que elas mesmas fixam — os wheels cp312 da geometria/UV (`LR-FORGE-051`) e as cinco sintéticas desta rodada sob Python 3.12 e 3.13; hoje a paridade está provada só entre 3.11.2 e 3.12.16 |
| 40 | Pedir ao dono do produto a confirmação da **regressão de orientação das mechas** e do remapeamento por carta semântica em topologia nova: o que o pacote relata como implementado continua `REPORTED` — os repositórios de produto não são legíveis desta base |
| 41 | Levar a política de recebimento de log do executor à variante com **estado de bloco** (URLs codificadas, leitura em chunks, regra de falha fechada, exit code e identificadores no recibo, corpo bruto fora do relatório publicável) |
| 42 | Medir o A/B de projeção seletiva no Hub com mesmo lote, modelo e permissões, com juízo humano cego, contagem de chamadas e estatísticas do provedor — os 99,18% do catálogo público são bytes de JSON sintético, não custo |
| 44 | Decidir a **diretriz operacional do Resource Catalog** (o agente consulta o inventário antes de adquirir, baixar, recomendar ou desenvolver) por projeto: o texto está pronto em `catalog/RESOURCE-INVENTORY.md` §Texto para AGENTS.md e CLAUDE.md e falta só o gate do dono — nada na base autoriza isso sozinho |
| 45 | Homologar em Windows 11 as duas suítes da casa com a correção do `_ref_key` (`tools/test_validate.py` 79 e `tools/test_resource_catalog.py` 10), incluindo o ramo `msvcrt.locking` e o `CREATE_NO_WINDOW` do lister, e registrar o resultado no `data/testing/test-log.tsv` |
| 46 | Trocar `zipfile._EndRecData` (API privada da stdlib) por leitura própria do fim do arquivo central, e cobrir `AttributeError` no `except` de `archives`, para o `scan` degradar um pacote em vez de abortar quando a stdlib mudar |
| 47 | Confirmar com o dono quais nomes voltam ao mapa `PROJECTS` versionado: os três projetos de jogo que a `DR-0024` já nomeia nesta base podem voltar (são públicos aqui); os **outros dois** identificadores do mapa da PR não estão em nenhuma rota canônica e continuam fora — enquanto não decidir, os cinco ficam em `LIA_RESOURCE_PROJECTS` (privado) |
| 48 | Reescrever a autoria dos três commits da PR #3 para a identidade de noreply do GitHub, se o dono quiser histórico canônico uniforme — só ele pode fazer isso no branch dele, e nenhuma linha da base depende desse campo |
| 43 | Reconciliar `MISSION.md` §4 com a numeração real das seções (o texto referencia `MISSION.md` §4.1 como princípio de adoção e §4.2 como direção da `DR-0025`; conferir se alguma rota antiga ainda aponta para §4 a seco) |
### Achado novo em 2026-11-27 — o que um manifesto de bundle não garante

`LR-FORGE-025` §5 e §12 (R4): o `import` aceita um `run-manifest.json` com `artifacts: []` e responde `verified: true`; o erro só aparece um passo depois, no `finalize`. A verificação de hash prova os artefatos listados, **não a existência dos artefatos obrigatórios**. Isso é exatamente o buraco que o registro de proveniência proposto (`LR-LIC-004`, `DR-0021`) precisa fechar para a Lia: entrada de manifesto sem "todo `required: true` do contrato tem arquivo com hash conferido" não é manifesto verificado. Não é decisão desta base — é um item a discutir quando o Forge mexer no formato de troca.

### Achado novo em 2026-11-28 — a documentação de agente não chega pelo `npm install`

`LR-STUDIO-013` §4 e §7: o `package.json` do three.js declara em `exports` o subpath `./examples/fonts/*`, mas o campo `files` é `[build, examples/jsm, LICENSE, package.json, README.md, src]` — no tarball publicado (`three-0.187.0.tgz`, 1.277 entradas) **não há `examples/fonts/` nem `docs/`**, logo as 836 páginas de API em Markdown (`docs/pages/*.html.md`) e os dois `llms*.txt` só existem no repositório e no site. Consequência prática: quem monta um agente contra o pacote npm **não** recebe o corpus de docs por tabela, e a "fonte de verdade para o modelo" precisa ser uma decisão explícita (baixar docs no build, apontar para a URL, ou gerar do JSDoc como o three.js faz). Vale para a Lia antes de qualquer Skill que cite API de terceiro com número dentro.

### Retomada da transferência · 2026-12-10

| Ordem | Verificação | Evidência de saída |
|---|---|---|
| 49 | Hub/Studio · contrato de lote, avisos e recuperação, reaproveitando a validação operacional existente | Fixture, avisos preservados, chamadas, latência e tokens observados |
| 50 | Forge/Stage · T11, migração Iki e round-trip no consumidor com entradas já ensaiadas | Versão, perdas, controle negativo e aceite artístico separado |
| 51 | Forge/Studio · CSG e atlas após delta relevante | Oráculos de contato, páginas, pivôs e continuidade no consumidor |
| 52 | Desktop/Foundation · ida e volta Stitch e teste físico | ID, revisão, hash, captura, interações e teste de rollback |
| 53 | Direitos antes de adoção | Charakuru e LangCore por versão e arquivo, custo adicional zero, licença e aprovação |

### Retomada operacional · 2026-12-11

Os itens 23, 26 e 32 preservam o checkpoint histórico. O estado atual de AgentToLia e LiaVoiceStudio é **arquivado**. Acompanhar as sondas já integradas na [PR #13 do Hub](https://github.com/BloomRX/Lia-AgentHub/pull/13), a avaliação do corpus pt-BR C1–C10 no Forge conforme os direitos aplicáveis e o desenho de TTS offline em lote no Studio com código próprio, sem dependência AGPL nem pesos restritos a uso não comercial. Lia Go e Lia Model Lab permanecem pausados.

| Prioridade | Aceite pendente | Evidência de partida |
|---|---|---|
| Studio → Relatos | Concluir a rodada M2 pela rota normal do Studio após autorização local e recuperar sessão, hash, build e relatório Unreal | [Reconciliação de produtos](audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11) |
| Forge M1 | Acompanhar os gates em curso de GLB/Khronos e deformação antes de propor extensão de planta ou análise de sinais | [Autoria espacial](audits/TRANSFER-PACKAGE-2026-12-11.md#5-complemento-meng-to--autoria-de-ambientes) · [MotionScript](audits/TRANSFER-PACKAGE-2026-12-11.md#6-complemento-motionscript) |
| Hub M3 | Conferir clientes do lote, seleção de contexto e recibo do envelope com limites e avisos preservados | [Medição integrada](https://github.com/BloomRX/Lia-AgentHub/blob/0c9dd3ab92e8aee0d31cc30a162bbdddcad79217/docs/operations/M3-OTIMIZACOES-MEDICAO.md) |
| Desktop e Design Foundation | Acompanhar a D02, o primeiro uso e o aceite por superfície e revisão no consumidor | [Reconciliação de produtos](audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11) |

### Acompanhamento de MotionScript

| Item | Evidência atual | Próximo evento de revisão |
|---|---|---|
| Licença de `egoist/motionscript` | [Issue #2](https://github.com/egoist/motionscript/issues/2) aberta em 11/12/2026. A rechecagem encontrou [um comentário de terceiro](https://github.com/egoist/motionscript/issues/2#issuecomment-7623328472) pedindo licença. `main` e `v0.1.2` seguem sem licença explícita | Reconsultar na reauditoria de 11/01/2027 ou quando houver licença publicada. Verificar cobertura de código, releases, skill, exemplos e regras de distribuição antes de reclassificar. [Ficha](repositories/egoist-motionscript/REPORT.md) |
| Semântica de clipes | [Fixture BVH/GLB/FBX](cross-project/forge-engine/experiments/motion-signals/README.md) passou no Linux com base de tempo explícita | Depois dos gates atuais de M1, testar bind, perfil humanoide, dois rigs, VRMA e Unreal em clipes próprios. Registrar tempo, falsos positivos e qualidade da recuperação no consumidor |

### Free Game Assets

`LR-FORGE-058` fica como candidato a uma entrada pontual no Asset Bank e à consulta sob demanda pelo Resource Catalog existente. Após os gates em curso, incluir em fixture autorizada um GLB, um FBX e um material do recorte com os controles de tangentes, pivô, cor e proveniência. Relatos segue a rota supervisionada já planejada para o Studio. [Ficha e critérios](repositories/free-game-assets/REPORT.md#7-studio-e-unreal-engine).

### Investigação futura · Unreal Engine 5.9

Após as homologações em curso, avaliar compatibilidade do Preview local `F:\UE_5.9` com a final, Studio como agente personalizado do Unreal Assistant via Agent Client Protocol, MCP nativo e Python, Fab Agent API/MCP como provedor complementar do Asset Bank, Unreal Canvas e automação de MetaHuman, PCG, materiais, UMG, Niagara, MetaSounds e Sequencer. Usar fixtures e custo adicional zero, sem APIs pagas. Preservar as ferramentas atuais salvo justificativa de troca. Blueprint, Actors, Verse e Scene Graph ficam como consideração arquitetural futura, com Relatos em UE5. [Recorte e critérios](comparisons/UE59-AGENT-SWARM.md#investigação-futura-após-as-homologações-em-curso)

### NanoLive2D Studio · P0 documental

A investigação `LR-FORGE-059` entra como referência para autoria no Forge e runtime no Desktop. Após C2/C3, a primeira hipótese é um rig próprio com malha, pivô, costura, máscara e sidecar. A matriz inclui perfis com papéis ausentes, Windows/RX 580 e regressão VRM no Stage. [Ficha e matriz](repositories/nano-live2d-studio/REPORT.md#9-matriz-qualitativa-e-de-desempenho-proposta-para-windowsrx-580)

### Lia Avatar SDK · P0 documental

Reusar o radar de 44 candidatos. Após os gates C2/C3, usar arte própria, Blender e Forge para controle determinístico de autoria e retarget. Só incluir braço com SVG & 3D Design quando o inventário oficial puder ser conferido. [Protocolo](cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md)

### Animo for Blender 1.1.1 BETA · entrada de 16/12/2026

**TRIAGED · STATIC_REVIEW_ONLY · REFERENCE_ONLY (parecer preliminar).** Não é relatório de catálogo nem decisão de adoção. Prioridade P1 para a família **Animação e movimento** do Forge, depois dos gates atuais C2/C3 e da investigação de autoria da Lia. Não criar outra superfície de autoria no Studio.

| Campo | Registro |
|---|---|
| Autor e fonte oficial | Ehsan Bayat — [Animo for Blender no Gumroad](https://ehsanbayat.gumroad.com/l/AnimoForBlender), consultado em 16/12/2026. |
| Instalação | [Tutorial oficial para a versão recebida](https://www.youtube.com/watch?v=Ib0xgomT0xY). O painel é aberto com K; o menu contextual do painel oferece opções adicionais, segundo a instrução de uso fornecida. |
| Artefato recebido | `Animo_for_Blender_v1_1_1_BETA.zip` — 1.254.426 bytes; SHA-256 `71037a52f6a116b0e7416e23a0e50186d983b1f5168202fc8100204ba22f81b2`. Identificação pelos bytes recebidos; não se afirma equivalência byte a byte com novo download do fornecedor. |
| Conferência estática | CRC de todos os membros passou; 134 arquivos internos (43 Python, 89 PNG, 2 JSON); os 43 scripts foram analisados sintaticamente sem execução (AST). Metadados internos `bl_info`: versão 1.1.1, Blender mínimo declarado 4.2.0. A descrição de distribuição recebida anuncia 4.0–5.2; compatibilidade efetiva precisa ser testada, especialmente 4.0/4.1. |
| Termos | A página oficial permite uso gratuito inclusive em trabalhos comerciais. Restringe alteração, redistribuição, revenda, sublicenciamento e publicação da ferramenta/código; não confere autoria ao usuário. O ZIP não contém arquivo separado de licença. Preservar o original não versionado e obter futuras cópias diretamente do autor. Não incorporar scripts, ícones ou pacote às aplicações ou distribuir com Forge; consultar o autor antes de qualquer uso além dos termos. |
| Estado de execução | Nenhum addon instalado, importado ou executado; sem homologação de Blender, Windows, GPU, segurança em runtime, qualidade da animação, desempenho ou exportação. Nenhum código/arte do fornecedor arquivado neste Git público. |

**Relevância para Forge.** Ferramenta de assistência à animação no Blender (não gerador de malha, não rig automático e não runtime Avatar). O pacote contém módulos relativos a manipulação de keyframes, suavização, interpolação, edição temporal, seleção de controles, camadas de animação, espelhamento, mudança de espaço, pivôs temporários, offsets, curvas/trajetórias, transformação e bake. A existência dos módulos e metadados é evidência estática; o comportamento de cada operador permanece não testado. Distinguir Animo de Animama (`LR-UI-006`) e comparar com [Animation Snapper Pro](repositories/animation-snapper-pro/REPORT.md), sem presumir equivalência.

**Bancada candidata (sem adoção):** na máquina Windows, com instalação original autorizada do Blender, perfil e cena descartáveis e um rig próprio simples, comparar workflow manual e workflow com Animo. Verificar (1) camadas aditivas/substitutivas e bake; (2) tween, easing, suavização e retiming; (3) espelhamento, offsets, pivôs e mudança de espaço; (4) edição reversível, undo/redo, reabertura e não alteração dos canais protegidos; (5) exportação GLB/VRMA e fidelidade de clipes no consumidor existente. Registrar SHA da ferramenta, versão do Blender, tempo, passos, falhas e evidência visual. Priorizar o tratamento de animações e expressões já produzidas, não usar a ferramenta para explicar a qualidade da geometria 3D. Sem gasto pago, instalação automática ou mudança na arquitetura dos produtos.

**Revisão:** auto-checagem de escopo e exposição pública nesta entrada; revisão independente documental/licença e validador do repositório pendentes antes de promover a relatório catalogado. Sem novo ID LR ou alteração de catálogo nesta triagem.
