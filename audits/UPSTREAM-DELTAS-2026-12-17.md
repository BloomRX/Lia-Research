# Deltas de upstream — as 135 fontes com mudança (2026-12-17)

| Campo | Valor |
|---|---|
| Data | 2026-12-17 |
| Base de partida | PR #29 (rascunho), branch `arena/reauditoria-upstreams-2026-12-16` @ `884e06b`: matriz de **588 fontes canônicas**, **135 com mudança**, **31 com análise focal concluída** |
| Universo | **588 fontes canônicas** na matriz da PR #29: 401 repositórios GitHub, 103 páginas oficiais, 59 referências de evidência, **24 fontes de pesos**, 1 registro de paisagem. Delas, **135 com mudança** confirmada frente a uma base comparável |
| Escopo desta rodada | **as 135 fontes com mudança**, não só as 31 focais da PR #29: **114 medidas pino→HEAD nesta rodada** (zero sobreposição com as 31 focais), **19 reutilizadas** da análise focal da PR #29 e **2 pesos verificadas** por canal próprio. Fecho: **135/135 com dono identificado, nenhuma repetida** |
| Natureza | **triagem com parecer pontual**. Nada aqui foi executado contra os nossos produtos; nada foi instalado |
| Gates da casa | `tools/validate.py`: 0 erros · `tools/build_catalog.py --check`: em dia (90 linhas) · `tools/test_validate.py`: ok (ver §8) |
| Matriz | `data/inventory/upstream-deltas-2026-12-17.tsv` — **135 linhas × 26 colunas**, com a coluna `origem_cobertura` dizendo quem mediu o quê |
| Evidência | `data/inventory/upstream-releases-post-pin-2026-12-17.tsv` · `data/inventory/upstream-weights-2026-12-17.tsv` (**as 24 fontes de pesos** da casa: 2 lidas por página aqui, 3 com focal na PR #29, 19 pendentes) · `data/upstream/checkpoint-2026-12-17-semanal-401.json` |
| Ranking | `audits/UPSTREAM-RANKING-2026-12-17.md` (top 20) |
| Handoff | `audits/HANDOFF-CLAUDE-UPSTREAM-2026-12-17.md` |
| Decisão aberta | `decisions/PENDING/DR-0026-CALIBRACAO-CHECAGEM-DE-UPSTREAM.md` |

---

## 1. Como esta rodada foi feita (reproduzível)

Cada fonte tem um **pino** (o SHA que a ficha registrou) e um **HEAD** atual. A pergunta de trabalho é sempre a mesma: *o que existe hoje que não existia no pino, e isso muda alguma decisão nossa?*

1. **Delta pino→HEAD por fonte** — `compare/{pin}...{head}` via API, `per_page=100`, 6 chamadas em paralelo, captando nº de commits, lista de arquivos e diretórios de topo. Nenhum campo vazio é colapsado (foi assim que a coleta anterior se corrompeu — ver §7).
2. **Data do pino** — `commits/{pin}` para saber *quando* o pino é, porque "mudou desde ontem" e "mudou desde que pinamos" são perguntas diferentes.
3. **Releases estáveis depois do pino** — `releases` por fonte, com 3 tentativas e status HTTP capturado por linha.
4. **Arquivos de licença no intervalo** — filtro por nome de arquivo (`LICENSE*`, `NOTICE*`, `THIRD_PARTY_*`, `ATTRIBUTION*`, `COPYING*`) com status `added`/`modified` e contagem `+/−`.
5. **Leitura focal** — apenas nos casos onde há evidência de materialidade (release novo, licença tocada, superfície de Skills/MCP alterada, prioridade P0/P1 da matriz, ficha vinculada).
6. **Pesos (Hugging Face)** — fora do canal do GitHub, consultados por página própria (§5).

**Cada linha da matriz traz o pino e o localizador de onde ele vem**, resolvido pela crosswalk da PR #29: `pin_status` = `ANALISADO` (34 fontes, o SHA está num relatório nosso), `PIN_DE_INVENTARIO` (45), `PIN_CITADO` (25), `REFERENCIA` (9, sem SHA), `SEM_LINHAR` (1: `armory3d/armory` — a crosswalk não tem linha para ela).

## 1-bis. Cobertura real (a conta que a PR #29 faz e o índice mesclado não mostra)

A PR #29 mediu o universo inteiro; minha rodada de 114 era um subconjunto dela. Números da matriz da PR #29 [matriz da PR #29](https://github.com/BloomRX/Lia-Research/blob/884e06b0de8301c34a43be02403e7dc4047990f9/data/inventory/upstream-matrix-2026-12-16.tsv), 588 linhas:

| Medida | Contagem |
|---|---|
| Fontes canônicas | **588** (401 GitHub · 103 páginas · 59 evidência · **24 pesos** · 1 paisagem) |
| Verificadas no canal próprio | **522** (397 HEADs GitHub · 24 pesos com metadado · 101 URLs 2xx/3xx) |
| **Com mudança frente a base comparável** | **135** ← o universo desta rodada |
| Com base comparável e sem mudança | 197 |
| Verificadas sem base para medir movimento | 89 |
| Inacessíveis na coleta | 64 (+1 repositório sem HEAD utilizável) |
| Com análise focal concluída na PR #29 | **31** (áreas: desktop 14 · forge-avatar 10 · studio 6 · studio+desktop 1) |

**Distribuição das 135 nesta rodada:**

| Quem cobriu | Quantas | Como |
|---|--:|---|
| Esta rodada (PR #30) | **114** | `compare` pino→HEAD + releases por data de pino + arquivos de licença por nome/status |
| PR #29 (análise focal) | **19** | 16 repositórios GitHub + 3 pesos — **reutilizadas, não repetidas**; lista nomeada abaixo |
| Esta rodada, canal próprio | **2** | pesos `i-See-through` e `Semantic-DACVAE-Japanese-32dim`, lidos pelo cartão (§5) |
| **Total** | **135** | sobreposição entre as 114 e as 31 focais: **zero** |

As **19 reutilizadas** da PR #29: `1jehuang/jcode` (`LR-AGENT-021`), `NVIDIA/SkillEvaluator` (`LR-STUDIO-010`), `aaif-goose/goose` (`LR-AGENT-015`), `akitaonrails/ai-memory` (`LR-AGENT-011`), `bytedance/deer-flow` (`LR-AGENT-016`), `open-jarvis/OpenJarvis` (`LR-AGENT-001`), `pipecat-ai/pipecat` (`LR-VOICE-005`), `OpenWhispr/openwhispr` (`LR-VOICE-004`), `moeru-ai/airi`, `mrdoob/three.js` (`LR-STUDIO-013`), `pengx17/live2d-forge`, `pixiv/three-vrm`, `saturday06/VRM-Addon-for-Blender` (`LR-FORGE-029`), `shinshin86/aituber-onair`, `shinshin86/mesh-avatar-studio`, `Aratako/Irodori-TTS` e os 3 pesos `Irodori-TTS-v5-Small*` — cada uma entra na matriz com `origem_cobertura = PR #29 · análise focal reutilizada` e `evidencia_porte = CITADA_PR29`, para não haver ambiguidade entre o que eu medi e o que a casa já decidiu.

### 1-três. Índice em trânsito: o que só existe em PR aberta (e não está na main)

A diretriz de consultar as PRs abertas mudou conclusões concretas desta rodada. O índice mesclado **não é** o universo das fichas:

| Objeto | Onde existe | Estado |
|---|---|---|
| **`LR-AGENT-021` — `1jehuang/jcode`** | **PR #20** (`arena/indice-transferencia-2026-12-15`, `01cf0f0e`), [‘jcode/REPORT.md’](https://github.com/BloomRX/Lia-Research/blob/01cf0f0ef4bbfe128e7eabb4378b1e79be995f46/repositories/jcode/REPORT.md) | `DOCUMENTED / STATIC_REVIEW_ONLY / ADAPT`, `MIT na raiz do JCode. AgentGrep separado: ver §8` |
| `LR-CMP-009` (Alethe × JCode) | **PR #22** | reutiliza `LR-AGENT-021` da PR #20 explicitamente |
| `LR-FORGE-060` · `LR-FORGE-061` · `LR-FORGE-065` · `LR-FORGE-067` | **PRs #24 · #16 · #23 · #27** | fichas novas em trânsito, ausentes da main |
| Reauditoria de catálogo (AIRI e companions) | **PR #17** | reescreve ~93 linhas do catálogo |
| Matriz de 588 fontes, crosswalk e mecanismo de monitoramento | **PR #29** (rascunho, `884e06b`) | base desta rodada |

> **Convenção usada aqui:** arquivo que só existe em PR aberta é citado por URL fixada no commit do head (`01cf0f0e` na PR #20, `884e06b` na PR #29), nunca como caminho local — o validador da casa trata caminho local citado como asserção de existência, e ele ainda não é mesclado.

## 2. Resultado agregado

**Classificação de porte** (regra mecânica, aplicada às 114):

| Porte | Fontes | Critério |
|---|--:|---|
| MATERIAL | 69 | release estável pós-pino, arquivos de licença alterados ou superfície de Skills/MCP tocada com churn contido (os três critérios se sobrepõem: 42 por release, 30 por arquivo de licença; a matriz aplica o primeiro que bate) |
| ROTINA | 31 | commits sem release nova, sem licença tocada e sem sinal de Skills/MCP |
| ROTINA_ALTO_CHURN | 4 | >1000 commits no intervalo e nenhuma release — ritmo de projeto de grande porte |
| INDETERMINADA | 9 | sem pino: a mudança é confirmada pela matriz de 16/12, mas o diff não é mensurável |
| COSMETICA | 1 | HEAD igual ao pino, nenhum arquivo relevante |
| **subtotal medido** | **114** | 69 + 31 + 4 + 9 + 1 · rotina somando as duas classes: **35** |

As **21 linhas restantes** da matriz (135 no total) vêm das 19 reutilizadas da PR #29 e das 2 pesos verificadas por cartão: entram como `MATERIAL` com `evidencia_porte = CITADA_PR29` (nada foi re-medido nelas) e `origem_cobertura` preenchida. Nenhuma contagem deste parágrafo se aplica a elas.

**Sinais por fonte** (piso — o `compare` corta em 300 arquivos por página): DOC 89 · CORE 89 · TESTE 86 · CI 79 · SKILL_MCP 51 · CHANGELOG 47 · licença 30 (o coletor rotula a mesma classe como `LIC` e `LICENCA`).

**Produtos beneficiados** (apontamento de triagem, não verificação): Lia Forge 33 · suíte `storytold` como referência 25 · transversal 26 · Lia Agent Hub / Studio 8 · Lia voz 4 · Lia Studio 4 · Agent Hub (segurança) 3 · Lia Avatar / runtime 3 · demais 7.

## 3. A correção que muda o resultado

A matriz de 16/12 respondia "**mudou desde ontem?**" — a resposta era quase sempre não, porque a própria matriz tinha sido coletada ontem. A pergunta certa é "**existe algo publicado desde o pino?**".

- **112 de 114** fontes têm a mesma release estável registrada na matriz de 16/12.
- Contra a **data do pino de cada ficha**, são **42 fontes com release estável nova** (janela 2026-11-18 → 2026-12-17).

Essa inversão só apareceu depois que o coletor de releases foi reescrito com retry e captura de erro: a primeira versão tratava falha da API como "lista vazia" e produziu a afirmação falsa de que **nenhuma** das 114 tinha publicado depois do pino. Registrado em `data/testing/test-log.tsv` como tentativa refutada.

## 4. Onde há parecer de direitos (não é triagem)

### 4.1 `islandmed/SculptForge` — exceção de scripting: a ficha precisa reabrir

A ficha `LR-FORGE-002` está **DOCUMENTED / BLOCKED / REFERENCE_ONLY** por `GPL-3.0-or-later (CONFIRMED)`, pin `363e2b86cf8da3834206a9465a31560a8ea7e583` (2026-11-17). Isso **deixou de ser verdade como bloqueio puro**. Cadeia de evidência verificada nesta sessão:

| Fato | Verificação |
|---|---|
| O arquivo `LICENSE-EXCEPTION.md` **não existe no pino** | `contents/LICENSE-EXCEPTION.md?ref=363e2b86` → HTTP 404 |
| **Existe no HEAD** | `d373c74f` → blob `f95ec0f81511`, 2938 bytes |
| Foi **adicionado** no intervalo | `compare/363e2b86...d373c74f`: `LICENSE-EXCEPTION.md` status `added`, `+51 / −0` |
| Primeiro commit do arquivo | `9443518da4`, **2026-11-18T02:32:02Z** — um dia depois do nosso pino; é o **único** commit que já tocou o arquivo (a exceção segue na v1.0) |
| Presente na release mais nova | `contents/LICENSE-EXCEPTION.md?ref=v0.16.15` → 2938 bytes (em `v0.13.6`, anterior, → 404) |
| O LICENSE do pino não menciona a exceção | as duas ocorrências de "exception" no LICENSE do pino são o texto padrão do GPLv3 §7 (linhas 346 e 404), não o aviso do projeto |
| O README do HEAD declara a exceção | linhas 110–116: *"licensed under GPLv3 or later, with the SculptForge Scripting Exception: scripts, add-ons and tools that use SculptForge only through its Python API, command line, MCP server or plug-in SDK can be under any licence"* |

**O que o texto concede** (SculptForge Scripting Exception 1.0, permissão adicional sob §7 do GPLv3): um *Independent Work* — programa, script, add-on, plug-in ou ferramenta que interaja **somente** pelas interfaces públicas (`sculptforge` module; `sculptforge-cli`/`sculptforge`; o servidor MCP de `sculptforge-cli --mcp`; o SDK em `sdk/plugin`) — **pode estar sob qualquer licença**, e *"is not a work based on SculptForge merely because it uses the Public Interfaces, even when it runs in the same process as SculptForge (for example after `import sculptforge`) or loads SculptForge as a library"*.

**O que continua sob GPLv3** (§3): o SculptForge em si, qualquer versão modificada, **as bindings e interfaces** (o módulo Python, os programas de linha de comando, o servidor MCP, o runtime de plug-in) e qualquer código copiado além do permitido em §1 — inclusive quando distribuídos junto de um Independent Work, com a obrigação de oferecer o código-fonte. §4: quem modificar o programa pode estender a exceção à sua versão, mas não é obrigado; se não estender, deve remover o aviso. §5: nenhuma direito sobre nome, logo ou marcas.

**Consequência para nós:** existe um canal legítimo de integração — o nosso lado (scripts, ferramentas, ponte de agente via MCP/CLI/API) não precisa ser GPLv3. **Isso não é licença para copiar código do SculptForge.** O pino atual **não carrega** a exceção: aproveitá-la exige subir para uma versão cujo aviso declare a exceção.

**Ganho prático observado no mesmo intervalo**, além do licenciano: `v0.16.15` adiciona `save_image` ao `sculptforge-cli`, que escreve PNG das Parts visíveis **renderizado em CPU, sem janela, display ou GPU** — a mesma imagem do `viewport_image` do servidor MCP headless; `v0.16.14` adiciona `render_bridge backend=eevee` (hero still e turntable de 2 a 120 quadros) pedindo confirmação do executável do Blender antes de rodar. Para uma máquina de 16 GB sem display dedicada a render, essa é a classe de capacidade que importa.

> Parecer de adoção continua **PENDING** e é decisão humana: abrir em `decisions/PENDING/DR-0026` só a parte de protocolo; a reclassificação de `LR-FORGE-002` depende de ler a exceção inteira (feito aqui) e de alguém da casa decidir se a ponte via MCP/CLI serve ao Forge sem tocar no motor (DR-0025).

### 4.2 `remotion-dev/remotion` — termos de plugin de agente em movimento

No intervalo pino→HEAD: `packages/agent-plugin/LICENSE` **modificado** (+49 / −21) e `packages/antigravity-plugin/LICENSE` **adicionado**. É a superfície de *plugin de agente*, justamente a que interessaria ao Studio. **Recomendação: RELE_ANTES_DE_USAR** — nenhum aproveitamento antes de ler os dois textos. (Diff grande: 620 commits, lista de arquivos no teto de 300; os dois arquivos foram vistos por varredura de nomes, não por leitura do conteúdo.)

### 4.3 Família `storytold` — risco de proveniência crescendo, não mudança de licença

Quase todo o sinal de licença da família é `NOTICE`/`ATTRIBUTION.md` **crescendo**: `photocraft` NOTICE +35 e `LICENSE-DE-MORPHY.txt` **adicionado** (+457); `materialcraft` NOTICE +25 com ícones Phosphor (+21); `filmcraft` NOTICE +117; `figcraft` NOTICE +36; `wordcraft` +31; `craft-launcher` +28 — 14 fontes da família só no sinal de NOTICE. O projeto segue `MIT OR Apache-2.0`, mas **a superfície de terceiros sobre a qual essa licença se apoia está aumentando**: é risco de proveniência e de atribuição, não afrouxamento nem aperto de licença.

### 4.4 `l0ng-ai/openidea` — `NOTICE` +5 e `THIRD_PARTY_LICENSES.md` +141/−5

Superfície de terceiros crescendo no mesmo ritmo da funcionalidade (Swarm mode com tentativas paralelas multi-agente e comparação de modelos em `v0.1.60`; agentes embutidos em `v0.1.59`). RELE_ANTES_DE_USAR.

### 4.5 Falso positivo corrigido antes de publicar

O detector por padrão de caminho marcava como "licença" arquivos que são UI/notificação: `mattpocock/cookout → app/modules/cli/lib/server/update-notice.ts`, `storytold/vectorcraft → crash_notice.rs`, `loopx-project/loopx → LinkLoginNotice.tsx`. Os 30 sinais do `compare` **não** são 30 mudanças de licença: a tabela `data/inventory/upstream-license-files-2026-12-17.tsv` é a fonte, arquivo por arquivo, com status e `+/−`. Nenhuma contagem agregada de "licença mudou" deve ser publicada sem ela.

## 5. Pesos e modelos (canal próprio, dentro das 24 da casa)

A casa tem **24 fontes de pesos** na matriz da PR #29, todas com metadado público coletado lá; **3** têm análise focal concluída (os `Irodori-TTS-v5-Small*`) e **19** seguem sem leitura de cartão. Duas delas foram lidas por página nesta rodada, porque não têm pino de repositório e estavam entre as 135 com mudança:

- **`Takenoko12345678/i-See-through`** — quatro modelos ONNX FP32 (191 714 558 bytes somados; ZIP SHA-256 `872933e1…e364`) para separar uma ilustração de personagem em **camadas editáveis + mapas de profundidade relativa por parte, em CPU** (`body`, `head`, `refiner`, `depth`), com CLI que exporta PSD. A comparação publicada no cartão do modelo: no exemplo *Violet*, 576×1024, uma vez só, Apple M5 32 GiB — **7,96 s** contra **307,92 s** do See-through original; concordância de cor com o entrada **83,62%** (3 canais dentro de ±5) contra 25,89%; o swap do rival subiu 2,08 GiB na etapa de profundidade. **Proveniência exige atenção declarada pelo próprio autor:** os pesos foram **treinados com saídas do `shitagaki-lab/see-through`**, e o cartão manda ler `NOTICE`, o cartão e os arquivos de licença em `third_party` antes de usar ou compartilhar. Relevante para o Forge/Avatar como *pré-processamento de arte em camadas* — não como asset a incorporar.
- **`Aratako/Semantic-DACVAE-Japanese-32dim`** — VAE de fala derivado de `facebook/dacvae-watermarked` com destilação semântica WavLM; **latente comprimido de 128 → 32 dimensões** mantendo reconstrução competitiva (UTMOSv2 em 100 amostras: original 2,2099 / dacvae-watermarked 2,2841 / 128-dim 2,4812 / **32-dim 2,4024**; em conjunto privado: 2,0322 / 1,8775 / 2,1629 / 2,1421). Licença declarada **MIT**, com a ressalva de que o texto de exemplo do próprio cartão **desliga a marca d'água** do decodificador (`model.decoder.alpha = 0.0` mais um envolvimento que chama o codificador sem o bloco convolucional do `watermark`) — para nós isso é sinal de que a marca d'água do base é contornável em duas linhas, o que muda o valor da proteção. Descrito no relatório técnico Irodori-TTS v5 (arXiv 2612.20156).

Nenhum peso foi baixado. Nada aqui é capacidade implementada.

## 6. Windows · Ryzen 5 5500 · RX 580 · 16 GB

**Nenhuma das 114 fontes traz medição no nosso recorte.** Dos 42 corpos de release lidos, **9** citam SO/GPU/API (Windows, D3D, Vulkan, amd, GPU ou Linux) no texto do release mais novo, e três casos merecem registro porque são o mais perto que chegamos de robustez em hardware modesto:

- `storytold/texturecraft` v0.7.3: *"Small-heap Vulkan GPUs no longer crash"*, reset de driver de GPU passa a salvar e reiniciar, uso de cache de GPU exposto na barra de status, projetos grandes abrem ~8× mais rápido. É a única nota do lote que trata explicitamente GPU com pouco heap — o que descreve a RX 580.
- `bitbonsai/mcpvault` v0.19.1: cofres em raiz de unidade Windows (`Z:\`) e raiz de share (`\\host\share`) funcionam em `patch_note`, `update_frontmatter` e `search_notes`.
- `EL4CTEO/blender-skills` v2.1.1: o runner acha mais instalações do Blender no Windows.

A coluna de compatibilidade da matriz fica **`RECORTE_FOCAL_SEM_HOMOLOGACAO`**: não afirmo compatibilidade que não medimos, e não confundo "a nota do autor menciona Windows" com "roda bem na RX 580 com 16 GB".

## 7. Limites desta rodada (o que NÃO afirmo)

1. **Contagens são piso.** 42 fontes têm a lista de arquivos do `compare` cortada no teto de 300; 3 têm o número de commits saturado no sentinela de 10000 (`backnotprop/plannotator`, `storytold/craft-libs`, `storytold/photocraft`). Onde há piso, há piso — inclusive para os sinais de licença e Skills/MCP.
2. **9 fontes sem pino** (`bitbonsai/mcpvault`, `CapSoftware/Cap`, `chatwoot/chatwoot`, `dyad-sh/dyad`, `every-app/open-seo`, `infiniflow/ragflow`, `johannesjo/parallel-code`, `MemPalace/mempalace`, `tashfeenahmed/freellmapi`) ficam **INDETERMINADA**. Seis delas publicaram releases novas justamente no período — base alternativa proposta em DR-0026: o primeiro release posterior à data da ficha.
3. **58 linhas seguem `A_AVALIAR`**: porte MATERIAL por critério mecânico, sem parecer humano lido. Triagem não é conclusão.
4. **Nada foi executado.** Nenhuma release foi instalada, nenhum binário rodado, nenhum número de performance reproduzido. Toda métrica citada é **REPORTED** pelo autor do release, e a matriz traz isso na coluna `nota_vendor`. Ganho anunciado ≠ ganho nosso.
5. **Não afirmo superioridade** de nenhuma solução externa sobre as nossas. As 20 do ranking são candidatas a teste, com correspondência com fichas existentes.
6. **Alegações da memória de sessão que não se sustentaram** (retificadas aqui, não publicadas como achado): (a) "chatwoot v4.20.0 traz 30+ correções de segurança" — os corpos de v4.20.0–v4.20.3 que li não dizem isso; (b) "MemPalace v3.10.0 expõe 3 ferramentas MCP com Palace Query Language e identidades `host:harness:project`" — o release estável mais novo é **v3.12.0** e o corpo não menciona nada disso; (c) **retificada a minha própria retificação**: eu havia escrito que `LR-AGENT-021` não existia em lugar nenhum porque consultei só o índice mesclado. **Ele existe** — foi criado na **PR #20** (`arena/indice-transferencia-2026-12-15`, head `01cf0f0e`), com relatório em [‘jcode/REPORT.md’ na PR #20](https://github.com/BloomRX/Lia-Research/blob/01cf0f0ef4bbfe128e7eabb4378b1e79be995f46/repositories/jcode/REPORT.md) com estado `DOCUMENTED / STATIC_REVIEW_ONLY / ADAPT`, licença `MIT na raiz do JCode. AgentGrep separado: ver §8`. A PR #22 (`LR-CMP-009`) reutiliza essa ficha explicitamente. Não está na main porque a PR #20 continua aberta. E a fonte é **`1jehuang/jcode`**, não `JCodesMore/ai-website-cloner-template` (este último é o repositório citado em `comparisons/SKILL-GATE-COMPARISON.md`; confundi o nome do autor com o do projeto).
7. **Base da branch:** a branch recebeu `origin/main` por **merge local autorizado em 2026-12-17** (25 commits), sem rebase e sem force-push. Depois do merge a base é a mesma da casa: **296 arquivos `.md`**, **93 objetos** em `repositories/*/REPORT.md` e **93 linhas** em `catalog/catalog.tsv` (`tools/build_catalog.py --check` em dia). Os estados de ficha citados na matriz vêm do catálogo mesclado, **não** desnapshot antigo. Duas ressalvas que permanecem: (a) `MONITORAMENTO.md`, `catalog/tests/` e `data/upstream/checkpoints/` são convenções da **PR #29**, que ainda não está na main — o checkpoint desta rodada vive em `data/upstream/checkpoint-2026-12-17-semanal-401.json` e muda de lugar quando a PR #29 for decidida; (b) as fichas criadas em PRs abertas (`LR-AGENT-021` na #20, `LR-FORGE-060/061/065/067` nas #24/#16/#23/#27) seguem fora do índice mesclado, então `estado_nas_fichas` as marca pela PR de origem, não pela main.

## 8. Gates executados nesta sessão

| Gate | Resultado |
|---|---|
| Coleta de delta nas 114 fontes | 104 `OK`, 9 `SEM_PIN`, 1 `DIFF_GRANDE` |
| Datas de pino | 105 obtidas, 0 sem acesso |
| Passagem de releases com retry | 114/114 `OK`, 0 erros, 42 com release estável pós-pino |
| Primeira passagem de releases | **refutada** — tratava erro de API como vazio e devolvia "0 releases"; ver §3 |
| `tools/validate.py` | 0 erros · 0 avisos · notas de revisão vencida (pré-existentes) |
| `tools/build_catalog.py --check` | em dia (90 linhas) |
| `tools/test_validate.py` | ok |
| Peneira de PII/segredo/caminho local antes do commit | aplicada (sem e-mail, sem caminho pessoal, sem token) |

## 9. Próximo ciclo (o que eu faria depois disto)

1. Dar pino às 9 fontes `SEM_PIN` (a base alternativa do DR-0026) para que saiam de INDETERMINADA — seis delas têm release novo para ler.
2. Ler de ponta a ponta os 4 textos de licença nomeados em §4 (`SculptForge` exceção, `remotion` agent-plugin e antigravity-plugin, `openidea` THIRD_PARTY, `photocraft` DE-MORPHY) e transformar em parecer de direitos.
3. Executar os testes mínimos dos 5 primeiros do ranking, começando por `texturecraft` (único sinal de heap pequeno de Vulkan) e `earcut` (três casos reproduzíveis baratos).
4. Cobrir as 58 `A_AVALIAR` em duas passagens: as **19** com release novo (ler corpo + diff de changelog) e as **25** com arquivos de licença/NOTICE verificados; as restantes têm só sinal de Skills/MCP ou churn.
5. Ligar o checkpoint semanal de 401 alvos (`data/upstream/checkpoint-2026-12-17-semanal-401.json`, 43 mudanças desde 16/12: 1 release estável nova — `garrytan/gstack` v1.112.0.0→v1.112.1.0 — e 1 nightly de `storytold/anicraft`) à pipeline da PR #29 para que o `snapshot` vire rotina da casa.
