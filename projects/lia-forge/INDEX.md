# Índice — Lia Forge

---


> **Reauditoria de 2026-11-20.** Todo relatório externo listado aqui foi reavaliado
> nesta data (versão anterior, versão atual, mudanças, testes e conclusão). O detalhe
> está na seção `Reauditoria 2026-11-20` de cada `repositories/*/REPORT.md`;
> resumo por objeto em `audits/REAUDIT-2026-11-20.md`.

## Extensão R06 · ferramentas e direitos

Consultar `cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md` para o gate de direitos, descoberta de ferramentas e coesão por capacidades.

| ID | Tema | Relatório | Recorte |
|---|---|---|---|
| `LR-FORGE-026` | SKkeeper | `repositories/skkeeper/REPORT.md` | origem e licença por versão |
| `LR-FORGE-027` | Wiggle Bones | `repositories/wiggle-bones/REPORT.md` | origem e licença por versão |
| `LR-FORGE-028` | MMD Tools (mmd_tools) | `repositories/mmd-tools/REPORT.md` | origem e licença por versão |
| `LR-FORGE-029` | VRM Add-on for Blender | `repositories/vrm-addon-blender/REPORT.md` | origem e licença por versão |
| `LR-FORGE-030` | SquishyFX | `repositories/squishyfx/REPORT.md` | origem e licença por versão |
| `LR-FORGE-031` | Voxel Heat Diffuse Skinning | `repositories/voxel-heat-diffuse-skinning/REPORT.md` | origem e licença por versão |
| `LR-FORGE-032` | RetopoFlow | `repositories/retopoflow/REPORT.md` | origem e licença por versão |
| `LR-FORGE-033` | Stylized Asset Suite | `repositories/stylized-asset-suite/REPORT.md` | origem e licença por versão |
| `LR-FORGE-034` | SUPERTABs | `repositories/supertabs/REPORT.md` | origem e licença por versão |
| `LR-FORGE-035` | Jiggle Maker | `repositories/jiggle-maker/REPORT.md` | origem e licença por versão |
| `LR-FORGE-036` | Braids Generator | `repositories/braids-generator/REPORT.md` | origem e licença por versão |
| `LR-FORGE-037` | Hair Card Studio | `repositories/hair-card-studio/REPORT.md` | origem e licença por versão |
| `LR-FORGE-038` | Goo Physics | `repositories/goo-physics/REPORT.md` | origem e licença por versão |
| `LR-FORGE-039` | Animation Snapper Pro | `repositories/animation-snapper-pro/REPORT.md` | origem e licença por versão |
| `LR-FORGE-040` | MB UE5 Rig Creator Pro | `repositories/mb-ue5-rig-creator-pro/REPORT.md` | origem e licença por versão |
| `LR-FORGE-041` | Motion2MixamoRig | `repositories/motion2mixamorig/REPORT.md` | origem e licença por versão |
| `LR-FORGE-042` | Wiggle 2 (original) | `repositories/wiggle-2/REPORT.md` | origem e licença por versão |
| `LR-FORGE-043` | Wiggle 2 RTX Edition | `repositories/wiggle-2-rtx/REPORT.md` | origem e licença por versão |
| `LR-FORGE-044` | Jiggle Physics | `repositories/jiggle-physics/REPORT.md` | origem e licença por versão |
| `LR-FORGE-045` | MPFB2 (MakeHuman Plugin for Blender) | `repositories/mpfb/REPORT.md` | origem e licença por versão |
| `LR-FORGE-046` | CharMorph | `repositories/charmorph/REPORT.md` | origem e licença por versão |
| `LR-FORGE-047` | Avatar Creator / AVC Wrap | `repositories/avatar-creator-blender/REPORT.md` | origem e licença por versão |
| `LR-FORGE-050` | open-3d-skills | `repositories/open-3d-skills/REPORT.md` | padrões de cena, captura e QA |

### Critérios de adoção e QA

| ID | Tema | Documento | Recorte |
|---|---|---|---|
| `LR-FORGE-048` | Consolidação por capacidade e critérios de adoção | `cross-project/character-creation/FORGE-FUNCTIONAL-CONSOLIDATION.md` | recomendação e evidência |
| `LR-FORGE-049` | Inspetor de modelos, limitações reproduzidas e QA | `cross-project/character-creation/MODEL-PROBE-QA.md` | recomendação e evidência |
| `LR-FORGE-051` | Fundação tecnológica do Forge Engine (motor próprio) | `cross-project/forge-engine/FORGE-ENGINE-DIGEST.md` | direção aprovada por `DR-0025`; stack, libs e piloto pendentes |

## 1. Pesquisa consolidada no Lia-Research

| ID | Tema | Relatório principal | Origem |
|---|---|---|---|
| `LR-FORGE-001` | Gerenciador de downloads GPL (aquisição de assets/pesos) | `repositories/misterdownloadmanager/REPORT.md` | pesquisa externa (novo) |
| `LR-FORGE-002` | Escultura 3D e disciplina de benchmark | `repositories/sculptforge/REPORT.md` | pesquisa externa (novo) |
| `LR-FORGE-003` | Animação programática e proveniência de licença | `repositories/manimgx/REPORT.md` | pesquisa externa (novo) |
| `LR-FORGE-004` | 244 efeitos pixel art / VFX 2D | `repositories/pixelfx/REPORT.md` | pesquisa externa (novo) |
| `LR-FORGE-007` | 2D→3D: image-to-3D, multi-view, splatting, blockout; 12 critérios | `cross-project/character-creation/CHARACTER-2D-TO-3D-PIPELINES.md` | pedido do Forge 2.0 (2026-11-20) |
| `LR-FORGE-008` | Produção: retopo, UV, textura, rig, exportação GLB | `cross-project/character-creation/CHARACTER-PRODUCTION-TOOLS-ASSESSMENT.md` | derivado de `LR-FORGE-007` |
| `LR-FORGE-010` | Arquitetura de referência do personagem no Forge 2.0 | `cross-project/character-creation/CHARACTER-CREATION-ARCHITECTURE-RECOMMENDATIONS.md` | derivado de `LR-FORGE-007` |
| `LR-LIC-002` | Proveniência de asset (E3) | `cross-project/licensing/ASSET-PROVENANCE.md` | `docs/T11-E3-ASSET-PROVENANCE-AND-CONTENT-VALIDATION.md` |
| `LR-AGENT-005` | Orquestração de agentes de produção de assets | `cross-project/agents/ASSET-AGENT-ORCHESTRATION-DIGEST.md` | `docs/T14-AGENT-ORCHESTRATION-ARCHITECTURE.md` |
| `LR-FORGE-005` | Ecossistema Blender / MCP | `cross-project/agents/BLENDER-MCP-DIGEST.md` | `docs/BLENDER-MCP-RESEARCH.md`, `docs/ECOSYSTEM-RESEARCH-BLENDER-ADDONS.md` |
| `LR-LIC-005` | Licenças prontas: NOTICE por componente, GPL como processo separado, CC-BY-SA fora do código | `cross-project/licensing/READY-TO-USE-LICENSES.md` | derivado de 18 relatórios |
| `LR-STUDIO-004` | Composição/geração 2D·3D e crates de formato (leitura hostil, `craft-docpath`) | `repositories/artcraft/REPORT.md` | pesquisa externa (novo) |
| `LR-AGENT-010` | Edição determinística como alternativa a geração (custo, fidelidade, privacidade) | `cross-project/agents/ARTCRAFT-SKILL-PACK.md` | derivado de `LR-STUDIO-004` |
| `LR-VEC-001` | Vetorização raster→SVG como serviço externo (API beta + MCP): contrato, limites, preço e o que os termos proíbem | `repositories/perfectvector/REPORT.md` | triagem dirigida pedida pelo dono (2026-11-26) |
| `LR-FORGE-025` | Imagem estática → PSD em camadas com agente: contrato de bundle com hash, portões numéricos e a skill de 462 linhas | `repositories/still2rig-psd/REPORT.md` | pesquisa externa (novo) |

## 2. Pesquisa existente mantida na origem

| Documento | Bytes | Branch | Motivo |
|---|---:|---|---|
| `docs/LIA-FORGE-CONSOLIDATED-ARCHITECTURE-PROPOSAL.md` | 143 KB | sessão | proposta do projeto; pertence ao projeto |
| `docs/EXTERNAL-REPOSITORY-RESEARCH.md` | 120 KB | sessão | 40+ repositórios; indexado em `LR-FORGE-INDEX` abaixo |
| `docs/INTEGRATED-RESEARCH-AND-ARCHITECTURE-REVIEW-2026-11-14.md` | 104/114 KB | sessão | revisão contra código específico |
| `docs/INDEPENDENT-ARCHITECTURE-REVIEW.md` | 79 KB | sessão | revisão independente do projeto |
| `docs/T9-HYBRID-EXECUTION-AND-ASSET-PRODUCTION-RESEARCH.md` | 79 KB | sessão | pesquisa longa, ainda não destilada |
| `docs/ECOSYSTEM-RESEARCH-BLENDER-ADDONS.md` | 45 KB | sessão | catálogo de add-ons, vence rápido |
| `docs/CHARACTER-HAIR-MOTION-BACKENDS-AUDIT-3D.md` | 58 KB | sessão | auditoria técnica |
| `docs/PHASE-0-REPORT.md` | 55 KB | sessão | relatório de fase |
| `docs/IMPLEMENTATION-AUDIT.md` | 35 KB | sessão | auditoria de código |
| `docs/MODULE-CONSOLIDATION-AUDIT-3D.md` | 41 KB | sessão | consolidação Forge×3d-sprite×3d-create |
| `docs/UIUX-AUDIT-AND-IMPLEMENTATION-ROADMAP.md` | 38 KB | sessão | UX |
| `docs/WINDOWS-STABILITY-INTEGRATION-PLAN-2026-11-16.md` | 59 KB | sessão | plano |
| `docs/T12-ARCHITECTURE-AND-TOOLCHAIN-CONSOLIDATION.md` | 40 KB | sessão | consolidação de toolchain |
| `docs/T8-ARCHITECTURAL-DECISIONS-REVIEW.md` | 18 KB | sessão | revisão de decisões |
| `docs/DECISIONS-AND-OPEN-QUESTIONS.md` | 20 KB | sessão | decisões abertas do projeto |
| `docs/ADR-001-LIA-FORGE-DECISIONS.md` | 3,7 KB | `main` | decisão do projeto — **está em `main`** |
| `docs/ADR-002-P0-REMEDIATION-AUTHORIZATION.md` | 16 KB | sessão | autorização de remediação P0 |

## 3. Índice dos repositórios externos já pesquisados pelo projeto

O `EXTERNAL-REPOSITORY-RESEARCH.md` cobre (nomes extraídos do corpus):
`ggml-org/llama.cpp`, `hyz317/HairDeck`, `luminik-io/alfred`, `heygen-com/hyperframes`,
`neilsonnn/image-blaster`, `link-ding/doll-studio`, `Blizaine/Maestro`,
`legioncodeinc/honeycomb`, `aldegad/sprite-gen`, `leigest519/OpenGame`,
`arjun988/blender-skills`, `ahujasid/mcp-for-blender`, `SifuInTheShell/Effigy`,
`nanocle/Charakuru`, `MaxLiu22/Motion2MixamoRig`, `storytold/artcraft`,
`pixelartistry/PixelArtistry-Animated-Characters`, `chongdashu/ai-game-spritesheets`,
`jamesvovos/ai-game-asset-creator`, `hunyuan3d/hunyuan3d`, `yiboz2001/UltraTex`,
`zju3dv/GVHMR`, `vchoutas/smplx`, `nv-tlabs/kimodo`, `localai-org/kimodo.cpp`,
`wizzli/agents` (referências parciais).

**Regra de dedup:** antes de pesquisar qualquer um destes, consultar o documento do
Forge. Nenhum deles foi re-pesquisado nesta fundação — e não deve ser, sem motivo novo.

- `LR-FORGE-052` · [UseAPI Google Flow](../../repositories/useapi-google-flow-api/REPORT.md) · referência de lote, retomada e aprovação de créditos para geração remota.

## 4. Skills do projeto (1)

| Skill | Função | Licença | Observação |
|---|---|---|---|
| `lia-brand-check` | revisão de marca | ❌ ausente no payload | duplica `lia-brand-consistency-review` (Model-Lab) |

## 4-bis. Criação de personagens (2026-11-20, ampliada e conciliada em 2026-11-20 UTC)

Pesquisa pedida pelo Forge 2.0 sobre "silhueta antes do 3D": **10 IDs, 10 documentos Markdown e 1 matriz com 51 registros** (46 da rodada 7.0 + 3 da 7.1 + 2 da 7.2) em
`cross-project/character-creation/`. Três pipelines propostos (local, híbrido, alta
qualidade), catálogo de 51 registros com licença de código × pesos, e a conclusão dura:
**image-to-3D de qualidade não roda em RX 580 8 GB** (todos os candidatos exigem CUDA).
O catálogo de modelos (`LR-MODEL-007`) e as skills candidatas (`LR-AGENT-012`) completam o
conjunto. Na rodada 7.2 entraram dois objetos fora do eixo 3D: **AetherAI** (`LR-MODEL-008`),
serviço de assets 2D com o termo de direitos mais permissivo entre os lidos, e
**`live2d-add-motion-sample-web-ui`** (`LR-FORGE-009`), cujo valor é o **padrão de fluxo**
(gerador + validador independente + verificação visual headless + Definition of Done), não a
tecnologia. Nada disso foi implementado ou aprovado.

## 5. Lacunas

| Lacuna | Situação |
|---|---|
| 10 de 13 documentos de pesquisa fora de `main` | risco de perda |
| Duas versões do mesmo documento de revisão integrada | `CONFLICTING` |
| 24 capacidades "planned" nunca implementadas | estado registrado em código, não validado |
| Nenhum benchmark de render no hardware do usuário | `BLOCKED` |

---

## Conferência de ponteiros — 2026-11-26: **não verificável**

Estado deste índice: **NÃO VERIFICADO**. Em 2026-11-26 pedimos o estado real da `main` e o token desta
sessão recebeu **HTTP 403 (Resource not accessible by integration)** de `gh api repos/BloomRX/Lia-Forge`
— o repositório existe e está privado para nós. Portanto nenhuma linha acima foi conferida contra a
`main` atual: o inventário é de 2026-11-17, quando o Forge era legível, e os ponteiros "na branch
`arena/*`" deixaram de ter valor preditivo porque os outros três produtos consolidaram e removeram as
suas em 2026-11-26. Nada foi apagado nem atualizado aqui; a data de última conferência continua
2026-11-17 e as pendências continuam válidas como *perguntas*.

Risco que esta lacuna cria, e que o dono precisa decidir: se o Forge seguiu o fluxo dos irmãos
(`docs/BRANCH-AND-RELEASE-FLOW.md`: branch temporária, remoção após snapshot), os documentos que os
nossos índices citam como "na origem" podem ter sido integrados, movidos ou removidos sem que a base
saiba. A correção não é reescrever o índice — é ler o Forge quando o acesso voltar, com `git ls-tree`
na `main` e comparação por SHA.

## 6. Handoff — vetorização de ativos raster→SVG (2026-11-26)

Pesquisa: `LR-VEC-001` (`repositories/perfectvector/REPORT.md`) — serviço PerfectVector (Rastrix Inc.),
API em beta + MCP oficial. Recomendação da base: **não integrar** nada disto no Forge.

| Condição | O que a pesquisa estabeleceu |
|---|---|
| Portas existentes | só duas: a **API** (`POST /v1/vectorizations`, 1 crédito no sucesso) e o **MCP** (OAuth Google, cobra do saldo do site). O Studio do navegador não tem automação |
| Por que o MCP está fora | ele não expõe chave nenhuma: amarra o uso à **conta Google de um usuário**, cobra do **saldo do site** e proíbe copiar/reusar/repassar as credenciais que entrega ao assistente (MCP Terms §6) — ou seja, não é "mais um provedor" que se registre com uma credencial: é uma conta de terceiro dentro do app, com consumo que só existe para uma pessoa. Se o princípio de credencial do usuário estiver confirmado no produto, o conflito é estrutural, não de configuração — e esta base não mediu o modelo de provedores do Forge, o que é dito aqui vem só do contrato do MCP |
| Por que a API não entra hoje | exige back-end nosso: **sem CORS** e chave jamais entregue ao usuário (API Terms §9); a Lia não tem servidor de retransmissão, e o resultado **expira em 24 h** (`410 result_expired`) — o pipeline teria de guardar cópia própria desde o primeiro dia |
| Se um dia houver back-end | as nove condições estão em `LR-VEC-001` §10 (chave da Lia, `Idempotency-Key` derivada do hash da origem, `connect-timeout 10 s` / `total 150 s`, persistência imediata do SVG, fila de 1 conversão por conta, `201 status:failed` como falha de negócio, rejeição local de <100 px / >5 MiB / animado / não-PNG-JPEG-WebP, termos próprios ≥ protetores, nada de material oficial no fluxo) |
| O que **não** é bloqueio técnico, é contrato | o §10 do Terms proíbe usar entradas, saídas, previews ou metadados em **avaliação, benchmark** ou validação de sistema concorrente — ou seja: a Lia não pode "provar que o próprio vetorizador é melhor" com material do serviço sem consentimento escrito |
| Custo de referência | **USD 0,08–0,40 por conversão** (packs one-time de 12 meses; preço da API pode mudar **sem aviso** — o §4.2 dos API Terms suspende a regra de 30 dias) |

O trabalho que a pesquisa **autoriza** no Forge é local: a medição da alternativa aberta (VTracer, MIT)
está em `LR-VEC-001` §8, com as quatro imagens sintéticas, os 5 parâmetros que o binding aceita e o
desvio de cor medido. Isso roda sem rede, sem crédito e sem contrato de terceiro.

## 7. Handoff — decomposição de imagem em camadas (2026-11-27)

Pesquisa: `LR-FORGE-025` (`repositories/still2rig-psd/REPORT.md`) — `shinshin86/still2rig-psd`, MIT, ★183,
72 commits de um só autor, `v0.1 alpha`, sem CI e sem release. **Não é candidato a dependência do Forge**: é
a prova executada de como se especifica uma etapa raster→camadas, e foi executada aqui (179/180 testes do
autor, mais o pipeline `prepare → import → finalize` rodado com material sintético).

| Peça a levar | Onde está | O que resolve no Forge 2.0 |
|---|---|---|
| Contrato de bundle: `run-manifest.json` com `schemaVersion`, `producer`, `input.sha256`, revisão do motor e `artifacts[]` com `bytes` + `sha256` | `LR-FORGE-025` §5 e E9 | qualquer motor externo (Blender, difusão, um decompositor nosso) entra **sem** o Forge conhecer o motor — só o manifesto |
| O buraco do manifesto: `artifacts: []` passou no import como `verified: true` (3× reproduzido) | `LR-FORGE-025` §5 e R4 | se o Forge adotar manifesto de troca, a checagem mínima é **presença por camada obrigatória**, não o hash dos listados |
| Ordem de composição como portão, não como gosto (`neck` atrás de `face`, expressões atrás de `front hair`, `frontHairInFront`) | `configs/layer-map.json` + `scripts/inspect_layers.py`, §6 | é o formato que falta ao `DR-0021` (proveniência `schemaVersion: 3`, ainda `PENDING`) e a `LR-FORGE-010`: ordem de camadas hoje é **convenção do documento**, não veredito executável. O índice do Forge §5 já registra o custo desse tipo de lacuna ("24 capacidades *planned* nunca implementadas — estado registrado em código, não validado") |
| "uma camada não representa duas profundidades; tem de haver arte de trás e de frente" | `docs/quality-gates.md` (limitação da gola), lida em `LR-FORGE-025` §6 | é o caso que `LR-STUDIO-009` (vistas) e `LR-FORGE-007` (2D→3D) ainda não nomearam |
| Proibir o agente de inventar o que a arte não tem: *"Never fake an expression in a neutral-only source image by bending the neutral eyes, brows or mouth"*; teto de 12 gerações com recusa explícita na 13ª | `AGENTS.md` + `README.md` (rota Codex), §1 e §6 | regra de **honestidade de origem**, não de gosto: é o análogo de desenho da exigência que a base faz a si mesma em `governance/EVIDENCE-STANDARDS.md` (`CONFIRMED` × `REPORTED`) — um ativo gerado por modelo tem de dizer que foi, e um placeholder não pode entrar como expressão de produção |
| Fixture negativa obrigatória no portão de movimento (`motion-qa --negative-fixture` **tem de falhar**) | `configs/motion-qa-contract.json`, §6 | é o que `LR-FORGE-024` elogiou no conversor do Animama (uma checagem estática que **prova** a alegação de privacidade, C1) e o que falta a qualquer portão que nunca recebeu um caso deliberadamente errado. A própria base tem precedentes: `tools/test_validate.py` (78 testes) é o autoteste do `validate.py` — mas nenhum dos dois tem fixture negativa para as checagens de licença |

O que a pesquisa **não** autoriza: adotar a L4/CUDA (a casa é AMD — `LR-HW-001`), adotar o See-through como
motor (★5.938 na re-contagem de 2026-11-28 — 5.932 quando a rodada de 2026-11-27 o registrou; Apache-2.0, **0 releases**,
HEAD 2026-11-14, ~49 commits à frente do pin) era **posto na fila em `RESEARCH-ROADMAP.md` P-16**: não há P-16 na base (o roadmap
para em P-15 e não contém a string `P-16`), e `grep -i see-through` no roadmap e em `RESEARCH-BACKLOG.md` devolvia **0** — a fila
agora existe, aberta como item 8 de `RESEARCH-BACKLOG.md` nesta data), nem chamar serviço de geração de imagem com material oficial da Lia
(`LR-FORGE-025` §9, R7). A pergunta que fica para o produto não é "qual modelo", é **"quem desenha o que está
escondido, e com que orçamento de chamadas"**.

## 8. Handoff — three.js medido como superfície de agente (2026-11-28)

Vem de `LR-STUDIO-013`. Para o Forge o interesse não é renderizar, é **a borda**:

| Peças do three.js que tocam o pipeline de ativo | O que a medição mostrou | Por que registrar |
|---|---|---|
| `examples/jsm/exporters/` (8) e `generators/` (16) | existem como addons importáveis por `three/addons/...`, sem dependência de build | é o caminho de saída se um dia o Forge quiser um formato web sem escrever um exportador |
| `@pixiv/three-vrm-materials-mtoon` | 3.6.0 publicado 2026-11-24 enquanto `LR-UI-006` registra o pin `^3.5.5` | com `^0.x`/`^3.x` o pin de três.js/VRM é uma **jaula de minor**: nada sobe sozinho (`LR-STUDIO-013` §5.3) |
| `docs/TOKEN_COST.md` do `img2threejs` (1.416 testes executados aqui) | ~80k–180k tokens por objeto, **declaradamente estimativa e não benchmark**, com os scripts determinísticos a ~2k–5k | é o primeiro custo por operação de agente que a base mede em fonte primária; `LR-FORGE-025` §13 mediu segundos e bytes, ninguém tinha medido token |

O portão que o Forge deveria copiar não é de render: é o **`skill_budget.py`** do `img2threejs`
(teto de palavras do `SKILL.md` em arquivo, com baseline e "raise only deliberately, with
justification in the PR"). Nada nesta base orça o que um agente carrega por tarefa — ver
`LR-STUDIO-013` §9.2. E a restrição segue valendo: nada de GPU paga/nuvem aqui (a casa é AMD,
`LR-HW-001`), e **nenhum render foi verificado** — o `test-unit`/`test-e2e` do three.js está
`BLOCKED` neste sandbox por falta de Chromium.

## 9. Handoff — recuperação interna (R33) e o estado de cada peça (R34, 2026-11-29)

A rodada 33 mediu **47** componentes primeiro-party na matriz (`audits/INTERNAL-RECOVERY-2026-11-28.md` §4 e
`data/inventory/internal-components-2026-11-28.tsv`), e a rodada 34 abriu uma linha por componente em
`data/inventory/internal-recovery-tracking-2026-11-29.tsv` com cinco estados separados — **pesquisa · recomendação · decisão de adoção ·
implementação · validação real**. A regra da casa vale: a pesquisa mede e recomenda, **não decide**
(`MISSION.md` §3), e nada aqui foi executado.

Para o Forge a régua está **capada por acesso**, e isso é o fato mais importante desta seção: das 18 linhas
da frente `F-A*`, **12** não têm como ser acompanhadas daqui (o destino não tem árvore legível: `gh api
repos/BloomRX/Lia-Forge` → 403, re-medido em 2026-11-29, e o mesmo 403 no `git/trees` do commit
`5b460111fe` que o próprio Desktop cita como fonte do exemplo).

| O que a pesquisa entrega ao Forge | Estado medido |
|---|---|
| 18 componentes da frente `F-A*`, 6 em P0/P1 (`F-A1` agente no Blender · `F-A3` esqueleto de **56** ossos · `F-A8` receita declarativa · `F-A9` máscaras/identidade · `F-A10` projeção multiview sob MIT · `F-A12` licença por artefato) | **recomendação feita, decisão pendente** — 0 registros em `decisions/` |
| `F-A3`: o `rig_profiles.py` (234 linhas / 10.248 B, puro, sem `bpy`) como vocabulário único de conformidade | **EM CURSO NO VIZINHO**: o Desktop escreveu o gate dele em branch — `check-native-avatar-rig.mjs` cresceu de 25.670 B para **27.901 B** em `Lia-Project@codex/forge-humanoid-stage` (`e42ac87a74`, ahead 6 / 16 arquivos) |
| `F-A12`: licença por artefato como dado | **precedente do produto já existe**: a fixture `robo-pendulo.vrm` (47.888 B) entrou no Desktop **com `robo-pendulo.LICENSE` (1.172 B, MIT) ao lado** — é o padrão que a rodada 33 pediu no §5 `R-1` |
| `R-1`/`R-2`: 169 arquivos / 290.588.957 B de `assets/` + 11 `.zip` / 109.897.978 B em `3d-create@arena` | **ABERTOS** — head inalterado (`9e4bc91f71`) e nenhuma linha `CREDITS` na árvore; enquanto estiverem na branch pública, nada ali é recuperável pelo Forge |

Rodada 04 da issue #1 pede ao Forge "repetir as 11 saídas Three.js + Manifold no Windows com o Khronos
glTF Validator e testar rig esquelético" (`REPORTED`, ensaio em Linux). O complemento interno é direto: o
"rig esquelético" já tem vocabulário escrito em casa (`F-A3`), e o validador de geometria também
(`F-A16`: `probes/` com 5 JSON / 257.123 B).

Voltar: `README.md` · o handoff completo por linha está no TSV de acompanhamento.

**Guarda `DR-0024` — consolidação funcional, não fragmentação.** Esta seção tem **23** linhas com o `Forge` como destino (17 delas marcadas transversais: uma implementação, vários consumidores), distribuídas por família em: Infraestrutura transversal 9 · Produção 3D 5 · Animação e movimento 4 · Produção 2D 4 · fora das famílias (risco) 1. A família **Efeitos visuais fica com 0 candidatos** e assim permanece registrada: família vazia não é motivo de módulo. Nenhum item proposto aqui cria módulo, app, serviço ou UI novo — os repositórios de origem (`3d-create`, `3d-sprite`, `ChibiCreate`, `animations-free`, `ComfyUI_Colab`) são **origem tecnológica, não fronteira arquitetural**, e projeto de jogo (`ProjectRacers`, `waifus`, `maidcafe`) é consumidor e ambiente de validação, nunca módulo. Releitura linha a linha em `data/inventory/internal-consolidation-map-2026-11-29.tsv` · política em `MISSION.md` §4.1 · decisão em `decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md`.

## Atualização de transferência · 2026-12-10

[Plano por produto](../../audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) e [matriz](../../ecosystem/CROSS-PROJECT-CAPABILITIES.md#5-reconciliação-de-2026-12-10). O gate se aplica às condições, revisão e ambiente da sua evidência.

## Pacote de transferência · 2026-12-11

[Seção Forge do pacote](../../audits/TRANSFER-PACKAGE-2026-12-11.md#1-forge-m1): GLB como rota primária com glTF-Validator, ufbx só para FBX exigido por consumidor, VRM/VRMA com add-on e three-vrm, BVH com dialeto explícito, física, materiais e 2D/2.5D. Novas fichas `LR-FORGE-053` (LangCore v1.1.0, REFERENCE_ONLY) e `LR-FORGE-054` (langcore-vts-kit, ADAPT).

## Transferência Meng To · 2026-12-11

Contrato de planta editável, revisões, overrides, adaptadores e política de NavMesh com o consumidor. Aceite por Khronos glTF-Validator e reabertura do mesmo GLB. [Complemento aos mantenedores](../../audits/TRANSFER-PACKAGE-2026-12-11.md#5-complemento-meng-to--autoria-de-ambientes) · [Auditoria LR-FORGE-055](../../repositories/mengto-skills/REPORT.md).

## Transferência MotionScript · 2026-12-11

Regras independentes e manifesto de eventos nos clipes próprios, após os gates de interoperabilidade. Vídeo programático como referência para PTS, CFR/VFR e revisão de quadros. [Handoff LR-FORGE-056/057](../../audits/TRANSFER-PACKAGE-2026-12-11.md#6-complemento-motionscript).

## Estado operacional · 2026-12-11

O roadmap do produto inclui o motor próprio. A main registra modelagem, animação, GLB estrutural, BVH com dialeto e VRMA. Os gates Khronos e de deformação têm candidatas em revisão. Acompanhar os aceites M1 por revisão e consumidor. [Reconciliação vigente](../../audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11).

## Free Game Assets · 2026-12-11

Consulta sob demanda e ingestão verificada no Asset Bank, com o GLB, FBX, UVs, materiais e decalques observados na prova. Candidatos de autoria ficam nas operações de imagem e materiais do Forge. [Ficha LR-FORGE-058](../../repositories/free-game-assets/REPORT.md).

Ferramentas de autoria avaliadas em 11/12 contra os editores existentes ([§5.1](../../repositories/free-game-assets/REPORT.md#51-avaliação-para-os-editores-do-forge--2026-12-11)). O normal map, o ruído periódico, a conversão de imagem, os padrões SVG e os ícones de tecla serão reimplementados em `src/MeshEditor.jsx`, `src/RasterEditor.jsx` e `shared/imaging/core.mjs`. O Pixel Art Converter é ADAPT do `spritefusion-pixel-snapper` (MIT). O Normal Map 3D e o SVG Editor ficam como referência.

### NanoLive2D Studio · autoria 2D e troca PSD

`LR-FORGE-059` propõe estudar malha deformável, pivôs, keyforms, Glue e máscaras sobre a rota Rig2D existente. O primeiro ensaio depois de C2/C3 usa arte própria e sidecar versionado. [Parecer Forge](../../repositories/nano-live2d-studio/REPORT.md#7-reaproveitamento-no-forge-engine)

### Lia Avatar SDK · autoria por agentes

O handoff mantém autoria, validação e exportação no Forge e propõe um contrato modular para SDK e adaptadores externos. [Handoff Lia Avatar](../../cross-project/lia-avatar/HANDOFF.md)

## LR-CMP-010 · radar dirigido 18/12

Receitas de mídia com EDL/PTS, upscale RGBA reversível e gates F01 de cobertura multivista. [Radar e critérios de transferência](../../cross-project/gamedev/RADAR-X-2026-12-18.md)

- [LR-CMP-011 · Astra 3D Studio](../../cross-project/gamedev/ASTRA-3D-STUDIO-2026-12-19.md): revisão por passes dos bustos existentes e verificação do export com recibo F01.

- [LR-CMP-012 · radar de criadores](../../cross-project/gamedev/RADAR-PERFIS-2026-12-19.md) com ensaios e fronteiras de transferência.
