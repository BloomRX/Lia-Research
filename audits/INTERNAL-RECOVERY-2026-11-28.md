# RECUPERACAO-2026-11-28 — Recuperação e reuso da tecnologia interna (Bloom Studios)

| Campo | Valor |
|---|---|
| Rodada | **33** — *Bloom Studios: INTERNAL TECHNOLOGY RECOVERY & REUSE* |
| Data | 2026-11-28 |
| Natureza | inventário + matriz de recuperação sobre **repositórios da própria casa** · **não** é dossiê de terceiro, **não** é adoção, **não** abre fila de pesquisa externa |
| Objeto | os **14 repositórios públicos** do usuário GitHub `BloomRX` (`orgs/BloomRX` devolve 404 — é usuário, não organização; `users/BloomRX` devolve `public_repos = 14`) + os **12 nomes** que a base cita sem repositório público legível |
| Método | `gh api` somente: `branches?per_page=100`, `commits/<sha>`, `compare/main...<branch>`, `git/trees/<sha>?recursive=1`, `contents/<arquivo>` (base64 decodificado). **Nenhum clone, nenhuma instalação, nenhuma execução, nenhum material de terceiros aberto** |
| Medido | **35 branches** · **35 árvores recursivas** (`truncated = false` em 35/35; 6.317 blobs somados) · **47 componentes** na matriz · **43 caminhos** lidos um a um (42 com conteúdo, 1 registrado como inexistente) |
| Saída | este digest · `data/inventory/internal-repos-2026-11-28.tsv` (35 × 19) · `data/inventory/internal-trees-2026-11-28.tsv` (35 × 19) · `data/inventory/internal-components-2026-11-28.tsv` (**47 × 17**) · `data/inventory/internal-access-2026-11-28.tsv` (26 × 3) · `data/inventory/internal-files-read-2026-11-28.tsv` (43 × 9) |
| O que **não** foi verificado | o comportamento de qualquer código acima (nada foi executado); o conteúdo dos 6 repositórios privados/não instalados; **nenhum** número declarado por README ou mensagem de commit foi reexecutado (tudo isso está marcado `REPORTED` no texto); os binários e arquivos de terceiros listados nos repositórios |
| Escopo | pesquisa apenas: nenhum produto foi modificado, nenhum arquivo de produto editado, nada pedido além de fontes públicas do próprio dono |
| Status | CURRENT · `estado_pesquisa` de dossiê algum: **inalterado** · dossiês novos: **0** (`governance/INVESTIGATION-PROTOCOL.md` §4.6 — inventário antes de dossiê) |

> **O que é isto.** A resposta à pergunta que nenhuma das 32 rodadas anteriores fez: *quanto do que a
> casa procura "no mundo" já foi escrito pela própria casa, e em qual commit está.* Cada linha da matriz
> tem repositório, commit, caminho, tamanho, estado real, dependências, proveniência, licença, produto
> beneficiado, o equivalente que o produto já tem, a lacuna, a estratégia, os testes necessários, a
> prioridade e a classificação — e **os tamanhos/contagens saem da árvore lida, não de quem escreveu a
> linha**.
>
> **O que não é.** Não é plano de implementação (quem implementa são os agentes de produto), não é
> decisão de adoção (`MISSION.md` §3), não é novo catálogo e não é pretexto para reinstalar num produto
> o que lá já funciona: §3 e §4 dizem, linha a linha, onde **não** há nada a fazer.

---

## 1. A descoberta que muda o método: o `main` não é o produto

A base responde "o que existe nos produtos" olhando o que está publicado. Medido hoje, isso está errado:
**13 dos 14** repositórios têm ao menos uma branch à frente da `main`, e **todas as 21 branches que não
são `main` têm `ahead > 0`** — nenhuma está atrasada, nenhuma é历史记录 morta. Em **9** repositórios a
diferença é ≥ 20 commits.

| Repositório | branches | `main` parada em | ahead máximo | arquivos tocados no intervalo | head mais novo | o que a `main` não tem |
|---|---|---|---|---|---|---|
| `Lia-Research` | 2 | 2026-11-17 `c9e6e97375` | 106 | 246 | 2026-11-26 | esta base inteira |
| `Lia-Go` | 3 | 2026-10-30 `b2fbe96e22` | 94 | 200 | 2026-11-27 | app, API, `docs/` (17 arquivos), `reports/` |
| `3d-create` | 2 | 2026-09-24 `c66bc397de` | 87 | 240 | 2026-11-08 | **o agente inteiro**: `agent/` (15 arquivos / 198.757 B), `tests/` (15 / 63.504 B), `probes/`, `docs/` |
| `ChibiCreate` | 2 | 2026-09-08 `65b4bb745c` | 87 | 170 | 2026-09-20 | `scripts/chibi/` (26 / 309.159 B), 18 suítes (`tests/` 353.937 B), 32 docs, 7 ADRs |
| `3d-sprite` | 2 | 2026-09-13 `9b60cd8313` | 47 | 39 | 2026-09-20 | **o SpriteForge**: `spriteforge/` 22 arquivos / 1.571.696 B |
| `ComfyUI_Colab` | 2 | 2026-10-30 `1968bd1d2e` | 45 | 52 | 2026-10-30 | **o nó de projeção MIT**, os 5 fluxos de `Workflows/` (4 `Lia_*` + 1 conceito, 477.782 B), `licencas/` (30 arquivos / 38.626 B) |
| `LiaVoiceStudio` | 3 | 2026-10-30 `354fd61677` | 41 | 300 | 2026-11-27 | o laboratório: `lab/` = 419 arquivos / 12.491.573 B |
| `Lia-Studio` | 3 | 2026-11-26 `0e7b994919` | 22 | 18 | 2026-11-27 | **o contrato de animação + CI + verificador + 5 fixtures** |
| `SilksongREA` | 3 | 2026-10-25 `ec50a13ee1` | 22 | 81 | 2026-11-01 | o kit de clean room: `scripts/` 15, `docs/` 13, `rooms/` 13, `tests/` 8 |
| `Lia-Project` | 4 | 2026-11-27 `bae77237ec` | 4 | 15 | 2026-11-28 | QA de avatar nativo e de Home (`lia/` cresce de 321 → 341 arquivos) |
| `Lia-AgentHub` | 3 | 2026-11-26 `8c14ec85a7` | 3 | 3 | 2026-11-27 | **o verificador de proveniência** que fecharia o gap E-7 |
| `animations-free` | 3 | 2026-09-22 `84d71263bc` | 2 | 4 | 2026-09-22 | **duas** `arena/*` com versões diferentes do mesmo o `ai_mocap_lib.py` da pasta tools (36.194 B em `1698d4eb44` · 37.576 B em `13e3a4174f`) e do notebook (65.711 · 89.659 B) |
| `Lia-VRM-Tests` | 2 | 2026-11-25 `00e577d4f1` | 1 | 1 | 2026-11-27 | nada: a `main` tem **1 arquivo, 15 B** |
| `BloomStudios-Branding-Review-TEMP` | 1 | 2026-11-18 `350891e0b8` | 0 | 0 | 2026-11-18 | único repo sem branch de trabalho (77 blobs / 18.929.995 B) |

Três contas, com o método declarado:

- **707** é a soma de `ahead_by` sobre as 21 branches. **574** é o número sem dupla contagem: a sobreposição
  existe em **2** repositórios apenas, e foi medida par a par — em `Lia-Go` e em `LiaVoiceStudio` a branch
  `docs/readme-product-first-20261127` é a `arena/*` **+ 1 commit** (`compare` = `ahead`, `ahead_by: 1`,
  `behind_by: 0`), então 93 + 40 commits estavam contados duas vezes. Nos outros 4 pares com mais de uma
  branch (`Lia-Project` ×3, `Lia-Studio`, `Lia-AgentHub`, `SilksongREA`, `animations-free`) o `compare`
  entre as branches deu `diverged` com `behind_by` **igual** ao `ahead` da branch menor — conjuntos
  disjuntos, portanto aditivos. Uso **574** em qualquer afirmação de volume.
- `3d-create` e `3d-sprite` têm **a mesma `main`**: 6 blobs / 102.372 B, contendo apenas o DevKit
  (`DevKit.bat`, tools/README.md, tools/project_cli.py, tools/devkit.example.json, 2 suítes).
  A `main` de `ChibiCreate`, `SilksongREA`, `animations-free`, `Lia-VRM-Tests` tem **1 arquivo** (README
  de 14–18 B). Ou seja: para quatro produtos, *o que está publicado não é o produto*.
- 5 repositórios receberam em 2026-11-27 o mesmo commit de README (`docs: align … with Lia brand and
  safety standards`), e `Lia-Research` recebeu `docs: point agents to current research branch` — a casa
  padronizou porta de entrada, não código.

### 1.1 O que a rodada **não** pôde ler, e o que isso limita

`gh api repos/BloomRX/<nome>` em 26 nomes (`data/inventory/internal-access-2026-11-28.tsv` guarda a
resposta bruta de cada um):

| Estado na sessão | Qtd | Nomes |
|---|---|---|
| acessível (público) | **14** | os 14 da tabela acima |
| `Resource not accessible by integration` — existe, privado, não instalado na sessão | **6** | `Lia-Forge` · `agentgamedocs` · `AgentToLia` · `localqwen` · `waifus` · `maidcafe` |
| `404` para este token | **6** | `Lia-Model-Lab` · `Lia-Design-Foundation` · `Lia-Agent-Hub` (com hífen: o nome real é `Lia-AgentHub`) · `LiaResearch` · `BloomRX.github.com` · `Lia-Skills` |

Consequência declarada, não contornada: **o Lia Forge não foi lido**. Ele é o destinatário de 18 dos 47
componentes. Todos os itens `F-A*` são escritos **da ponta de quem consome o Forge** — o `3d-create`
(que em `027e9dfc`, 2026-11-08, registrou «PONTE LIA FORGE (3DSpritesheet): contrato lido do repo
deles»), o `Lia-Studio` (que escreveu o verificador do contrato esperando publicá-lo) e a especificação
do `run-manifest.json` que a base já registrou em `LR-FORGE-025` §5/E9. **Nenhuma linha deste documento
afirma o que o Forge tem ou deixou de ter por dentro.** O mesmo vale para `waifus`, `maidcafe`,
`localqwen`, `AgentToLia` e `agentgamedocs`: nenhum pedido de acesso foi feito, e nada sobre eles é
afirmado além da existência.

---

## 2. A matriz de recuperação

`data/inventory/internal-components-2026-11-28.tsv` — 47 linhas × 17 colunas, exatamente o pedido da
rodada (componente, repositório, commit, caminhos, tamanho, estado real, dependências, proveniência,
licença, produto beneficiado, equivalente no produto atual, lacuna, estratégia, testes necessários,
encaminhamento, prioridade, classificação). Cada linha foi montada **por seleção de caminho sobre a
árvore lida**, então `tamanho_total_B` e a contagem de arquivos são computados, não digitados.

| Corte | Distribuição |
|---|---|
| **Classificação** | candidato à reutilização **25** · candidato à adaptação **10** · pendente de validação **4** · apenas referência técnica **3** · **já incorporado 2** · **bloqueado 2** · **obsoleto 1** |
| **Prioridade** | P0 **2** (corrigir agora: os dois riscos do §4) · P1 **16** (fila imediata) · P2 **20** (curto prazo) · P3 **6** (fila) · P4 **3** (observar) |
| **Origem** | `3d-create` **10** · `ChibiCreate` **7** · `Lia-Project` **6** · `3d-sprite` **5** · `ComfyUI_Colab` **4** · `Lia-AgentHub` **3** · `Lia-Studio` **3** · `LiaVoiceStudio` **2** · `SilksongREA` **2** · `Lia-Go` **2** · `animations-free` **1** · `BloomStudios-Branding-Review-TEMP` **1** · `Lia-VRM-Tests` **1** |
| **Produto beneficiado** (campo admite vários por linha) | Forge **23** · Desktop **18** · Studio **16** · Research **15** · Agent Hub **10** · Model Lab **3** · todos os produtos **4** · governança/pesquisa **1** · sem produto (riscos e bloqueios) **2** |
| **Bytes mapeados** | 302.599.662 B somados sobre os caminhos das 47 linhas — dos quais **290.588.957 B** são `3d-create/assets/` de terceiros (linha vermelha R-1), o que deixa **~12 MB** de material realmente recuperável |

Duas leituras que a tabela de classificação impõe:

1. **25 "candidato à reutilização" não são 25 sistemas novos.** São peças pequenas e já testadas — o
   módulo puro de 234 linhas que resolve a conformidade de esqueleto, os 3 testes de CPU do nó de
   textura, o esquema de receita com `approval_status`, o índice de licenças gerado por script **com a
   proibição explícita de editar à mão** («Gerado por `scripts/coletar_licencas.py` … Não edite à mão.», lido
   no `licencas/INDICE.md`). A
   alternativa a cada uma delas, hoje, é reimplementar dentro de um produto.
2. **as 2 linhas `já incorporado` e as 3 de `referência técnica` entram no documento para fechar
   pergunta**, não para abrir tarefa: são os casos em que a resposta da rodada é *"não faça nada — já
   existe no produto"* (memória e voz no `Lia-Project`, os 7 documentos de contrato de agente do
   `Lia-Studio`) e *"isso é um texto a ler, não um código a portar"*.

### 2.1 Itens por frente (contagem com método)

| Frente | Itens | IDs |
|---|---|---|
| Lia Forge | 18 | `F-A1` … `F-A18` |
| Lia Agent Hub | 5 | `H-B1` … `H-B5` |
| Lia Studio | 5 | `S-C1` … `S-C5` |
| Lia Desktop | 5 | `D-D1` … `D-D5` |
| Transversal (pesquisa, governança, qualidade) | 11 | `E-E1` … `E-E11` |
| **Total de handoffs** | **44** | — |
| Registros de não-reuso (linhas vermelhas) | 3 | `R-1`, `R-2`, `R-3` |

### 2.2 Marcas estruturais procuradas em todos os arquivos lidos

Procuradas por `grep -oicE` em cada um dos 42 arquivos lidos (tabela completa em
`data/inventory/internal-files-read-2026-11-28.tsv`): `rollback`, `autosave`/backup por etapa,
`identidade`, `mascara`, `proveniência`/`sha256`/`licen`, `lote`/`batch`, `checkpoint`/`retomada`.
Resultado: **30 de 42 arquivos** carregam ao menos uma marca; **22** carregam duas ou mais.

| Marca | Onde apareceu (arquivos lidos) | Leitura |
|---|---|---|
| **proveniência / sha256 / licença** | `ChibiCreate/scripts/chibi/recipe.py` (hash por artefato), `3d-create/ASSET_BANK.md` (CREDITS por download), `ComfyUI_Colab/licencas/INDICE.md` (45 linhas, 30 de tabela), `Lia-Studio/docs/ANIMATION-AUTHORING-V1.md` | a casa **já pratica** registro de proveniência em 4 produtos — só não o indexou nem o generalizou — e do lado desta base, `tools/check_upstream.py` (188 linhas / 9.148 B) só lê `license.spdx_id` da API (linha 158) e **nunca abre** o `LICENSE` da árvore: é o defeito que a rodada 32 corrigiu à mão em 4 objetos, e ele continua no instrumento |
| **checkpoint / retomada** | `LiaVoiceStudio/run-lab.bat` (retoma coleta após falha de instalador), `3d-create/agent/bloom_agent/keys.py` ( cooldown/retomada por cota), `Lia-Go/devkit.json` (`full_tests` reentrante) | "recuperação de atividades" tem três implementações parciais e nenhum dono |
| **autosave / backup por etapa** | `Lia-Studio/app/static/forge-animation.js` (workspace `.bak`), `Lia-Project/lia/core/src/memory/store.ts` | já está no Desktop e no Studio; não precisa ser inventado |
| **máscara** | `ChibiCreate/scripts/chibi/{mask_engine,mask_profile}.py`, `ComfyUI_Colab/custom_nodes/.../projection.py` (`unseen_mask`) | a lacuna de "máscaras" registrada na rodada 32 era lacuna de **índice**, não de código |
| **identidade** | `ChibiCreate/scripts/chibi/character_correspondence.py`, `characters/waifu_001/{character,landmarks,masks}.yaml` | identidade de personagem como dado versionado — o pedido nº 1 do INDEX do Forge já tem forma |
| **lote / batch** | `ComfyUI_Colab/scripts/batch_survivors.py`, `3d-create/agent/bloom_agent/agent_core.py` | existe execução em lote; não existe orçamento de lote (a régua de custo continua ausente) |
| **rollback** | **nenhum** dos 42 arquivos | é a única das sete marcas sem resposta própria — e é o que o gap E-3 do Hub pede |

---

## 3. O que já existe no ecossistema (por produto), antes de qualquer recomendação

| Produto | Estado medido nesta rodada | O que isso proíbe a rodada fazer |
|---|---|---|
| **Lia Forge** | repositório **não legível** nesta sessão (§1.1); o único conteúdo próprio de Forge visível daqui é *pelo lado de fora*: o contrato que o `3d-create` leu dele em `027e9dfc`, o documento `Lia-Studio/docs/LIA-FORGE-NA-PIPELINE.md` (19.340 B) e a especificação registrada em `LR-FORGE-025` §5/E9 | nenhuma recomendação de "reconstruir X no Forge" sem ler o Forge; os `F-A*` propõem **ponto de contato**, não obra |
| **Lia Agent Hub** | `Lia-AgentHub@8c14ec85a7`: 165 blobs / 2.002.498 B; `docs/` 78 arquivos (1.171.026 B) com `evidence/` **dentro do repositório**; `src/` 34 (433.791 B), `tests/` 34 (332.997 B), `packaging/` 4, `scripts/` 9, `.github/workflows/tests.yml`; `THIRD_PARTY_NOTICES.md` 8.839 B; **`data/`, `evidence/` e `rooms/` na raiz não existem** — quem procura isso no repo não acha porque os três foram citados por índice antigo | o Hub é mais magro do que o índice dele sugere; o que existe nele é verificador + evidência, que é exatamente o que falta aos outros |
| **Lia Studio** | `main` (210 blobs / 6.079.814 B) e a branch `feat/forge-v1…` (221 / 6.143.606 B) são **idênticas, exceto 11 arquivos** que só existem na branch (contrato, CI, verificador, 5 fixtures, editor); na `main`: `app/` 55 arquivos (671.503 B), `tests/` 40 (480.818 B, **39** `test_*.py`), `tools/` 6, `docs/` 88 (4.678.693 B — dos quais 3.352.656 B são um `.zip` de skills de terceiros), raiz com `AGENTS.md`, `CLAUDE.md` (2.322 B), `DevKit.bat` (1.040 B), tools/devkit.example.json (231 B), `verify_alpha.py` (11.655 B); na branch, `tests/` passa a **46** arquivos (501.382 B, 40 `test_*.py`) | não há "gate de aceite a criar" no Studio: há `verify_alpha.py` + 39 suítes na `main` (40 na branch) + um coletor Windows que a Research não usa |
| **Lia Desktop** | `Lia-Project@bae77237ec` (686 blobs / 28.621.496 B): `lia/` 321 (8.169.486 B), `docs/` 194 (17.531.095 B), **`.agents/skills/` 21 skills / 43 arquivos / 1.496.148 B**, `Tests/` 34 (388.271 B), `.github/workflows/{devflow-ci,lia-native-windows}.yml`; **a `main` não tem mais `airi/`** (0 caminhos `airi`); raiz = 7 arquivos: `AGENTS.md` 66.229 B, `DevKit.bat` 5.604 B (blob `de40b556` — NÃO é o `DevKit.bat` de 1.040 B dos outros 4), `README.md` 3.578 B, `devkit.json` 152 B, `.gitignore` 1.709 B, `.gitattributes` 101 B, `Lia.bat` 166 B; `lia/desktop` 116 arquivos (993.726 B); `docs/BRAND-REVIEW-HOOK.md` e `agent-inbox/` **não estão na `main`** (404 medido) | o Desktop é o produto mais instrumentado da casa — memória, provedores, voz, skills e CI nativo. "Construir capacidade de agente na Desktop" é, na maioria dos casos, **ligar o que já está lá** |
| **Lia Go** | 204 blobs / 11.112.209 B: `apps/` 107, `packages/` 44, `docs/` 17 (208.055 B), `tools/` 11, `reports/` 7, `assets/` 6 (9.016.129 B), `.agents/` 1, `infra/` 1 — e **0 arquivos `LICENSE.md`** (a regra da casa é documentar por pacote, não licenciar por pacote) | o produto mais disciplinado em metodologia de produto e o menos compatível com a regra de licença da casa: as duas coisas precisam ser ditas juntas |

---

## 4. Handoffs

Cada linha é um **encaminhamento objetivo**: origem conferida, destino, ação e o risco/o que falta.
A matriz completa (17 colunas) está no TSV; as tabelas abaixo trazem o que um agente implementador
precisa para começar sem redescobrir nada. `P0`/`P1`/`P2`/`P3`/`P4` seguem a régua do §2.

### 4.1 · Lia Forge

| ID | Componente | Origem (repo @ commit) | Estado medido | Destino | Ação | Risco / o que falta | P |
|---|---|---|---|---|---|---|---|
| **F-A1** | Agente de produto dentro do Blender (o motor que falta ao Forge) | `BloomRX/3d-create` @ `9e4bc91f71` · agent/bloom_agent/agent_core.py (14.694 B), agent/bloom_agent/bl.py (11.370 B), agent/bloom_agen… | v0.4.4 (2026-11-08), só na branch: main tem 6 blobs / 102.372 B (só o DevKit) — o agent_core.py existe apenas na arena | Forge | reutilizar o agent_core.py como motor; o MCP existente vira fachada | o Forge tem gate de IPC e MCP de terceiros mapeados, mas nenhum runtime de agente Blender próprio — classe: Candidato à reutilização | P1 |
| **F-A2** | Registro declarativo de ferramentas + orçador de chamadas | `BloomRX/3d-create` @ `9e4bc91f71` · agent/bloom_agent/keys.py (6.304 B), agent/bloom_agent/tools_registry.py (14.746 B), tests/test_… | freio global anti-ping-pong (6 trocas/10 min) e cooldown por (chave, modelo) | Forge · Agent Hub | adaptar o orçador como política do Hub (frente B), reuso duplo | orçamento de chamada por tarefa nunca foi implementado em produto — classe: Candidato à adaptação | P2 |
| **F-A3** | Conformidade de cena: esqueleto canônico de 56 ossos (30 de mão) e 4 perfis | `BloomRX/3d-create` @ `9e4bc91f71` · agent/bloom_agent/rig_profiles.py (10.248 B) | CANONICAL_BONES com 56 nomes contados no arquivo (50 com sufixo .L/.R, sendo 30 de dedo — 5 dedos × 3 falanges por mão); 4 perfis de remapeamento (metahuman, vrm2, mixamo, custom); módulo puro, sem … | Forge · Desktop | reutilizar o módulo puro como verificador compartilhado Forge↔Desktop | nenhum produto tem verificador de rig; o gate de avatar do Desktop (check-native-avatar-rig.mjs) está em branch — classe: Candidato à reutilização | P1 |
| **F-A4** | Produção procedural de cabelo (HAIRDECK ponta a ponta) | `BloomRX/3d-create` @ `9e4bc91f71` · agent/bloom_agent/bl.py (11.370 B), colab/hairdeck_bloom.ipynb (6.769 B), colab/test_bridge.ipyn… | HEAD da branch 9e4bc91f71 (2026-11-08): «v0.4.4 — HAIRDECK ponta-a-ponta + Motion2MixamoRig empacotado»; na árvore, o hairdeck são 3 arquivos / 23.607 B: agent/bloom_agent/bl.py 11.370 B, colab/hairdeck_bl… | Forge | reutilizar como receita documentada; nada a desenvolver | cabelo é a lacuna de personagem nº 1 do INDEX do Forge, sem objeto pesquisado — classe: Candidato à reutilização | P2 |
| **F-A5** | Contrato de asset do Forge (spritesheet) — a outra metade | `BloomRX/3d-create` @ `9e4bc91f71` · (sem arquivo próprio: a âncora é o commit 027e9dfc da branch | commit 027e9dfc (2026-11-08): «PONTE LIA FORGE (3DSpritesheet): contrato lido do repo deles» — a ponte foi escrita por quem consome o Forge | Forge · Studio | recuperar: extrair a ponte do 3d-create e publicar como contrato do Forge, com o verificador do Studio de um lado e a UI do outro | o Forge não tem o contrato publicado; o consumidor tem — classe: Pendente de validação | P2 |
| **F-A6** | Fotogrametria/asset 3D com registro de licença por arquivo | `BloomRX/3d-create` @ `9e4bc91f71` · plugins/asset_catalog.json (4.244 B) | catálogo com tags de tipo/origem; política «o arquivo de asset NUNCA vai pro git — só probes e catálogo» | Forge | reutilizar o formato de catálogo como data/recipes/ do Forge | a casa tem o registro como política externa; aqui ele já é estrutura de dados — classe: Candidato à reutilização | P3 |
| **F-A7** | Geometria procedural no navegador (SpriteForge) | `BloomRX/3d-sprite` @ `a69e6cec01` · spriteforge/app/app.js (98.049 B), spriteforge/app/core.js (49.847 B), spriteforge/serve.py (7.4… | 22 blobs / 1.571.696 B em spriteforge/; main do repositório tem 6 blobs | Forge · Studio | reutilizar o core.js como biblioteca de render/reprojecção do Forge | render determinístico de sprite a partir de GLB, com curva NURBS e utilitários próprios — nada disso está em produto — classe: Candidato à reutilizaçã… | P2 |
| **F-A8** | Receita declarativa com proveniência (o modelo de dados que faltava) | `BloomRX/ChibiCreate` @ `312fe67a48` · config/quality_gates.yaml (2.366 B), scripts/chibi/hashing.py (1.212 B), scripts/chibi/recipe.py… | SCHEMA_VERSION = 1; campos obrigatórios artifact, artifact_sha256, flow, workflow, base_model, input_images, seed, approval_status; APPROVAL_STATES = (pending, approved, rejected); o docstring nega bit-ex… | Forge · Studio · Research | reutilizar o esquema como base do manifesto de Skill/receita — é a ponte direta com a frente B | a especificação existe em dossiê externo; existe implementação nossa com hashing e estado de aprovação — classe: Candidato à reutilização | P1 |
| **F-A9** | Máscaras, identidade e consistência de estilo por personagem | `BloomRX/ChibiCreate` @ `312fe67a48` · scripts/chibi/character_correspondence.py (28.568 B), scripts/chibi/mask_engine.py (17.806 B), s… | 26 arquivos em scripts/chibi/ (309.159 B) + styles/ (22 arquivos, 6.351.321 B) + characters/ (26 arquivos, 2.490.772 B) | Forge · Studio | reutilizar o motor de máscara + perfil como etapa obrigatória do pipeline do Forge | identidade de personagem preservada entre gerações é o pedido nº 1 do INDEX do Forge, hoje sem código — classe: Candidato à reutilização | P1 |
| **F-A10** | Textura por projeção multiview — torch puro, limpo (sem nvdiffrast) | `BloomRX/ComfyUI_Colab` @ `b1308148c3` · custom_nodes/ComfyUI-Lia-TextureProjection/LICENSE (1.088 B), custom_nodes/ComfyUI-Lia-TexturePr… | 9 arquivos / 67.106 B com LICENSE MIT próprio; v1 e v2 sequencial com missing_fraction, unseen_mask, color_match, fill_only; não está na main do repositório (só na arena) | Forge | reutilizar direto (MIT próprio = sem risco de vínculo com a licença do ComfyUI) | a casa pesquisou o externo e não sabia do interno — o nó limpo resolve o problema sem GPL e sem nvdiffrast — classe: Candidato à reutilização | P1 |
| **F-A11** | Receitas de geração com portão de validação | `BloomRX/ComfyUI_Colab` @ `b1308148c3` · Workflows/Lia_Klein_Partes.json (32.570 B), Workflows/Lia_Pixal3D_MultiView.json (81.266 B), Wor… | 5 arquivos em Workflows/ (477.782 B) + validar_workflows.py (7.220 B) + gerar_lia_texturizar.py (30.723 B) — os JSONs são gerados a partir do registro de nós, não editados à mão | Forge · Studio | reutilizar o par gerador+validador como padrão de receita declarativa | receitas existiam como arquivo solto; aqui há gerador + validador — classe: Candidato à reutilização | P2 |
| **F-A12** | Inventário de licença de pesos como dados — o método que falta à nossa matriz | `BloomRX/ComfyUI_Colab` @ `b1308148c3` · licencas/INDICE.md (3.863 B), licencas/MODELOS.md (11.313 B), licencas/evidencias/gh_Comfy-Org_C… | licencas/ = 30 arquivos / 38.626 B; INDICE.md tem 45 linhas com tabela de 4 colunas (arquivo / pacote · licença · verificado · fonte) e 31 linhas de dados — 19 pesos .safetensors, 5 pacotes ComfyUI-*,… | Forge · Research | reutilizar o método de coleta — os scripts reais do repositório são scripts/coletar_licencas.py (9.566 B), scripts/checar_regras.py (10.668 B) e scripts/validar_workflows.py (7.220 B) … | a casa mantém matriz de licença à mão; aqui há script de coleta + evidência crua arquivada — classe: Candidato à reutilização | P1 |
| **F-A13** | Text-to-motion em CPU (SOMA-30 em GGML) e export para Unreal | `BloomRX/animations-free` @ `13e3a4174f` · README.md (5.513 B), notebooks/ai-text-to-motion-colab.ipynb (89.659 B), tools/ai_mocap_lib.py (… | tools/ai_mocap_lib.py (82.800 B) + notebooks/ai-text-to-motion-colab.ipynb (89.659 B); o caminho C++ roda em CPU, sem CUDA e sem token, com pesos públicos; quantização q5_k ≈ 5,3 GB (cabe nos 16 GB da máqui… | Forge · Desktop | reutilizar o envoltório como gerador declarativo e o caminho CPU como execução local | a frente A pedia pipeline de animação; a rodada 32 a marcou BLOCKED por GPU/CUDA — o caminho CPU existe e é nosso — classe: Candidato à reutilização | P2 |
| **F-A14** | Conversores de formato e exportação GIF/ZIP no navegador | `BloomRX/3d-sprite` @ `a69e6cec01` · spriteforge/app/libs/fflate.module.js (89.384 B), spriteforge/app/utils/BufferGeometryUtils.js (… | 11 arquivos / 1.275.320 B: GLTFLoader, FBXLoader, OBJLoader, PLYLoader, STLLoader, OrbitControls, gifenc, BufferGeometryUtils (31.768 B) e fflate (89.384 B, ZIP no navegador) | Forge · Studio | reutilizar o conjunto vendorizado como camada de import/export do Forge | o Forge precisava de conversão GLB/FBX/OBJ→dado e de empacotamento; já existe vendorizado com licença por arquivo — classe: Candidato à reutilização | P2 |
| **F-A15** | Contrato de saída do SpriteForge (pastas `projetos/` e `saida/`) | `BloomRX/3d-sprite` @ `a69e6cec01` · docs/PROMPT_IMPLEMENTACAO.md (7.256 B), projetos/LEIA-ME.txt (372 B), saida/LEIA-ME.txt (406 B) | projetos/LEIA-ME.txt (372 B) e saida/LEIA-ME.txt (406 B) definem o formato de projeto/saída; docs/PROMPT_IMPLEMENTACAO.md (7.256 B) é a receita de implementação dada a um agente | Forge · Studio | reutilizar o par de LEIA-ME como esqueleto do run-manifest.json especificado em LR-FORGE-025 §5/E9 | não há contrato de saída publicado; existe em outro produto, em texto — classe: Candidato à adaptação | P2 |
| **F-A16** | Verificação de geometria antes e depois (probe de modelo) | `BloomRX/3d-create` @ `9e4bc91f71` · probes/model_probe_Aplaybox__Hsin.json (75.092 B), probes/model_probe_Artist_a1.json (68.843 B),… | tools/ = 6 arquivos / 112.150 B; probes/ = 5 JSONs / 257.123 B (maior 75.092 B) — a saída do probe é versionada no repositório, comparável entre versões | Forge · Studio | reutilizar o padrão probe-saida-json como formato de evidência do gate de geometria | o Forge especifica gate; aqui há o hábito de guardar a medição junto do código — classe: Candidato à reutilização | P2 |
| **F-A17** | Modelo de dados por personagem (identidade versionada) | `BloomRX/ChibiCreate` @ `312fe67a48` · characters/waifu_001/STATUS.md (373 B), characters/waifu_001/character.yaml (1.530 B), character… | characters/ = 26 arquivos / 2.490.772 B (1 personagem completo: character.yaml, landmarks.yaml 4.771 B, masks.yaml 2.818 B, STATUS.md, poses/, masks/, reference/face.png 138.588 B, chibi/run_00… | Forge · Studio | reutilizar o esquema character.yaml+landmarks.yaml+masks.yaml como contrato de identidade | identidade de personagem é arquivo de dados, não pastas soltas; o formato existe — classe: Candidato à reutilização | P2 |
| **F-A18** | Fichas de instalação e instaladores por receita | `BloomRX/ComfyUI_Colab` @ `b1308148c3` · Installer/SkinTokensInstall.bat (15.847 B), Installer/TextureProjectionInstall.bat (17.263 B), I… | 4 .bat / 52.730 B (SkinTokensInstall, TextureProjectionInstall, Trellis2, Trellis2 GGUF) + 2 scripts de instalação de agente; cada instalador declara a dependência de peso no nome | Forge · Desktop | adaptar o formato (instalador + restrição no nome) para as receitas do Forge | a casa instala receita manualmente; aqui há instalador por receita com restrição declarada — classe: Candidato à adaptação | P3 |

### 4.2 · Lia Agent Hub

| ID | Componente | Origem (repo @ commit) | Estado medido | Destino | Ação | Risco / o que falta | P |
|---|---|---|---|---|---|---|---|
| **H-B1** | Orquestração de workers com orçamento de tokens — a Skill `alethe` v19 | `BloomRX/Lia-Project` @ `bae77237ec` · .agents/skills/alethe/LICENSE (1.069 B), .agents/skills/alethe/SKILL.md (21.461 B), .agents/skil… | 23 arquivos / 1.450.260 B na main do Desktop (397.066 B sem os 7 arquivos de assets/): scripts/orchestrate.py 251.484 B, references/ 8 arquivos 76.621 B, playbooks.yaml 22.394 B, prices.json 8.944 B… | Agent Hub · Desktop | reutilizar como pacote de origem do Hub: mover a Skill para o Hub e deixá-la ser carregada por descoberta progressiva (SKILL.md + references/) | a duplicação estava registrada no índice; o que faltava era saber que a implementação da casa existe, é maior que todas as demais e está na main do … | P1 |
| **H-B2** | Biblioteca de 21 Skills do Desktop (18 de processo `lia-*`) | `BloomRX/Lia-Project` @ `bae77237ec` · .agents/skills/lia-agent-evaluation/SKILL.md (4.974 B), .agents/skills/lia-agent-orchestration/S… | 21 arquivos SKILL.md / 67.349 B em .agents/skills/ (43 arquivos / 1.496.148 B no diretório) na main do Desktop, dos quais 18 lia-* somando 41.696 B: avaliação de agente 4.974 B, orquestração 3.105 B, SD… | Agent Hub · Desktop · Research | reutilizar o conjunto via descoberta progressiva no Hub, sem mover os arquivos do Desktop; as 3 com gate (lia-release-gate, lia-safe-change, lia-visual-evidence) já declaram o que não … | as Skills estão no produto errado para o consumo transversal: o Hub as carregaria para todos — classe: Candidato à reutilização | P1 |
| **H-B3** | Verificador de proveniência de pacote (o gate do E-7) | `BloomRX/Lia-AgentHub` @ `a4bbb4749c` · src/lia_agenthub/adapters/packager.py (18.644 B), tests/security/test_integrity_and_packages.py … | na branch: packager.py 18.644 B e o teste de integridade 10.500 B (na main: 14.620 B / 7.942 B) — +4.024 B e +2.558 B sem mesclar; o documento docs/architecture/DATA-STORAGE-AND-PORTABILITY.md passa de 25… | Agent Hub · Desktop | reutilizar: mesclar é a ação; não há o que desenvolver | os dois gaps têm código pronto, datado 2026-11-26, que ninguém mesclou — classe: Pendente de validação | P1 |
| **H-B4** | Política de execução segura (o «nunca faz» que faltava ao Hub) | `BloomRX/3d-sprite` @ `a69e6cec01` · tools/README.md (4.630 B), tools/test_project_cli.py (17.424 B) | o §«Garantias de segurança» declara: nunca reset/clean/push --force; nunca push na base (exige branch + PR); nunca instala dependência, executa notebook, sobe servidor ou roda IA; varre stage e commits nã… | Agent Hub · Desktop · Research | reutilizar como política do Hub e alinhar a checagem da Research a ela (consolidar, não duplicar) | a frente B pedia política de permissão/auditoria; a política escrita e testada existe em tools/README.md — classe: Candidato à reutilização | P1 |
| **H-B5** | Piloto de Skills do Lia-Project (evidence-based, com recibo) | `BloomRX/Lia-AgentHub` @ `8c14ec85a7` · docs/operations/LIA-PROJECT-PILOT-HANDOFF.md (1.358 B), docs/operations/evidence/block1-probe-af… | docs/operations/evidence/ guarda a evidência dentro do repositório (inventário de provedores lia-project-providers.inventory.json, block1-probe-before/after.json, consolidate-skill-workshops.py) — 25 ar… | Agent Hub · Research | reutilizar o formato de pasta evidence/ como padrão de handoff das rodadas | os resultados das rodadas 01–03 da issue #1 nunca tiveram recibo versionado — classe: Candidato à adaptação | P2 |

### 4.3 · Lia Studio

| ID | Componente | Origem (repo @ commit) | Estado medido | Destino | Ação | Risco / o que falta | P |
|---|---|---|---|---|---|---|---|
| **S-C1** | Contrato de animação + CI + fixtures + verificador (os dois lados) | `BloomRX/Lia-Studio` @ `f1fe046fa8` · .github/workflows/forge-v1-contract.yml (1.031 B), app/lia/forge_animation.py (9.116 B), docs/AN… | 12 dos 11 arquivos listados só existem na branch feat/forge-v1-json-workspace-20261126 (comparado com a main: só na main: []); interoperable: false obrigatório no backup; o doc diz textualmente «Não foi… | Studio · Forge | reutilizar: publicar o contrato do Forge a partir deste ramo; não especificar um formato novo | o Studio espera o contrato que o Forge nunca publicou — e já escreveu o verificador, o CI e as 5 fixtures de aceitação — classe: Candidato à reutiliza… | P1 |
| **S-C2** | Motor de geração procedural e preflight de ambiente | `BloomRX/ChibiCreate` @ `312fe67a48` · config/environments/cloud.yaml (2.075 B), config/environments/colab_comfy_gguf.yaml (1.592 B), c… | config/ = 8 arquivos (79.099 B) com 4 ambientes declarados (local, cloud, colab_comfy_gguf, colab_flux2); model_registry.py 30.481 B; preflight.py 11.326 B | Studio · Forge | adaptar o formato config/environments/*.yaml ao Studio (e ao devkit.json do Forge) | ambiguidade de ambiente (BLOCKED por ambiente) é recorrente na casa; aqui há declaração de ambiente + preflight — classe: Candidato à adaptação | P2 |
| **S-C3** | Bancada de avaliação de modelo com ficha e benchmark escrito | `BloomRX/ChibiCreate` @ `312fe67a48` · docs/benchmarks/chibi-from-concept.md (2.767 B), docs/benchmarks/design-repair-local-inpaint.md … | docs/ = 32 arquivos / 275.885 B, dos quais 5 fichas em docs/model-eval/ e 5 benchmarks em docs/benchmarks/ (matriz de modelos 20.709 B; diagnóstico de notebook FLUX 8.257 B); há docs/fase-3b-BLOCKED.md … | Studio · Research | reutilizar o formato de ficha como coluna extra do test-log.tsv (sem tracker novo) | a pesquisa tem protocolo; o produto tem fichas aplicadas — nada liga os dois — classe: Candidato à adaptação | P1 |
| **S-C4** | Receita de produção com ADR (registro de decisão por artefato) | `BloomRX/ChibiCreate` @ `312fe67a48` · docs/decisions/ADR-001-qwen-image-edit.md (2.744 B), docs/decisions/ADR-002-animation-strategy.m… | 7 ADRs (ADR-001–ADR-007) dentro do produto, do mesmo tipo de pergunta que a casa registra em decisions/ | Studio · Research | reutilizar o processo da Research como serviço; os ADRs de produto viram ponteiro, não cópia | o produto recriou para si o processo da pesquisa — sinal de que o processo serve, e de que falta um destino para ele — classe: Referência técnica | P3 |
| **S-C5** | Documentos de arquitetura de agente do Studio (7 `AI-*.md`) | `BloomRX/Lia-Studio` @ `0e7b994919` · docs/AI-AGENTS-ARCHITECTURE.md (9.186 B), docs/AI-AGENTS-UX.md (10.035 B), docs/AI-CONTEXT-AND-P… | 7 documentos / 47.604 B na main: AI-AGENTS-ARCHITECTURE (9.186), AI-AGENTS-UX (10.035), AI-CONTEXT-AND-PERMISSIONS (3.105), AI-EXECUTION-ORCHESTRATION (3.065), AI-INTEGRATION-CATALOG (6.669), AI-MU… | Studio · Agent Hub | reutilizar como entrada das filas do Hub e do Studio; é consolidação de documento, não código novo | o Studio já especificou permissões de contexto, orquestração de execução e contrato multiagente — exatamente as frentes B e C — em doc de produto que … | P3 |

### 4.4 · Lia Desktop

| ID | Componente | Origem (repo @ commit) | Estado medido | Destino | Ação | Risco / o que falta | P |
|---|---|---|---|---|---|---|---|
| **D-D1** | Runtime próprio do Desktop: memória, provedores, voz, credenciais | `BloomRX/Lia-Project` @ `bae77237ec` · lia/core/src/hub/published-catalog.ts (2.737 B), lia/core/src/memory/context.ts (2.660 B), lia/c… | lia/ = 321 arquivos / 8.169.486 B na main (distribuídos em core 62, runtime 89, desktop 105, stage 54); memória com contracts.ts (1.634) + store.ts (10.278) + context.ts (2.660) + markdown.ts (5.214… | Desktop | nada a recuperar; registrar como já incorporado e fechar a pendência correspondente | a Research registra memória e provedores como itens a construir; a main do produto já os tem com teste — classe: Já incorporado | P4 |
| **D-D2** | Motor de voz Kokoro com instalador e teste de fumaça | `BloomRX/Lia-Project` @ `bae77237ec` · lia/runtime/src/voice/engines/kokoro/engine.test.ts (15.693 B), lia/runtime/src/voice/engines/ko… | 13 arquivos com kokoro no caminho, incluindo install.ts, smoke.ts, worker-script.ts e testes próprios; harness de fumaça fora do runtime em tools/ | Desktop · Model Lab | reutilizar o contrato de engine (engines/kokoro/) como interface para qualquer TTS novo | a casa pesquisou TTS externo e tem motor de voz integrado com teste no produto — classe: Já incorporado | P4 |
| **D-D3** | Laboratório de medição em Windows + AMD (o que a pesquisa nunca conseguiu rodar) | `BloomRX/LiaVoiceStudio` @ `01c97330f0` · lab/reports/corpus/C1.txt (109 B), lab/reports/corpus/C10.txt (104 B), lab/reports/corpus/C2.txt… | lab/ = 419 arquivos / 12.491.573 B; run-lab.bat (97.446 B) faz: pré-voos → instalar instalador oficial com SHA-256 conferido → baixar modelo → gerar frase → escrever resumo → commit+push; corpus de fala PT-… | Desktop · Research · Model Lab | reutilizar o formato de coleta (evidência datada + resumo + corpus) como rotina da Research; nada de novo laboratório | as duas lacunas BLOCKED da casa (benchmark local e voz PT-BR) têm instrumento da casa, rodando no hardware do dono — classe: Candidato à reutilizaçã… | P1 |
| **D-D4** | Corpus de áudio de teste PT-BR (10 fixtures nomeadas) | `BloomRX/LiaVoiceStudio` @ `01c97330f0` · lab/reports/corpus/C1.txt (109 B), lab/reports/corpus/C10.txt (104 B), lab/reports/corpus/C2.txt… | 11 arquivos / 1.854 B — frases curtas numeradas C1–C10 com README de uso | Desktop · Research | reutilizar como fixture de corpus PT-BR na fila de qualidade da pesquisa; a base não tem caso de voz registrado (0 dos 41 objetos cobertos citam PT-BR) | falta fixture de voz para qualquer comparação de STT/TTS; existe — classe: Candidato à reutilização | P2 |
| **D-D5** | QA de avatar nativo e de Home com capturas por viewport/DPI | `BloomRX/Lia-Project` @ `77ff5885d5` · docs/project/CURRENT-STATE.md (159.437 B) | três ramos abertos sobre a main (2026-11-27): codex/desktop-home-v2-r04 = lia/ com 341 arquivos / 15.205.228 B (vs 321/8.169.486 na main, +16 arquivos e +7 MB de capturas) e codex/forge-humanoid-stage… | Desktop · Forge · Research | reutilizar o padrão de captura/relatório do Desktop como norma de revisão visual dos produtos | o Desktop grava capturas por viewport/DPI; a Research pedia ‹frente›-‹caso›-‹pin›.png sem ter de onde copiar — classe: Candidato à reutilização | P2 |

### 4.5 · Transversal (pesquisa, governança, qualidade)

| ID | Componente | Origem (repo @ commit) | Estado medido | Destino | Ação | Risco / o que falta | P |
|---|---|---|---|---|---|---|---|
| **E-E1** | Kit de clean room com guards, sala separada, fixture dourada e teste | `BloomRX/SilksongREA` @ `83c376667d` · .claude/skills/clean-room-orchestrator/SKILL.md (4.210 B), docker/impl/Dockerfile (1.029 B), doc… | 81 blobs / 320.036 B: 13 documentos docs/00..12, rooms/ = 13 arquivos com .claude/settings.json por sala, scripts/ = 15 (91.268 B), tests/ = 8, templates/ = 6, examples/pan-mechanic/ com spec.md… | Agent Hub · Studio · Research | adaptar: portar o formato de skill+guards+golden para templates/ e para a política do Hub; não importar o REA nem analisar software alheio | a casa tem protocolo; aqui há o protocolo com runtime: guard por sala, skill de orquestração versionada, fixture dourada, teste de isolador e Docker d… | P1 |
| **E-E2** | Medição dentro do jogo / alvo real (o documento que faltava na frente C) | `BloomRX/SilksongREA` @ `83c376667d` · docs/06-verificacao-e-auditoria.md (5.574 B), docs/12-medir-em-jogo.md (6.023 B) | docs/12-medir-em-jogo.md (6.023 B) e docs/06-verificacao-e-auditoria.md (5.574 B) — procedimento escrito de medir comportamento no alvo e de auditar a evidência | Studio · Research | reutilizar o procedimento como template de campanha de validação | a frente C pedia teste objetivo de gameplay; o método existe em outro produto da casa — classe: Referência técnica | P2 |
| **E-E3** | Corpus metodológico de produto (17 documentos que a Research ignora) | `BloomRX/Lia-Go` @ `be218893a5` · docs/AGENTS.md (16.339 B), docs/ARCHITECTURE.md (24.881 B), docs/BUSINESS_RULES.md (3.243 B), do… | docs/ = 17 arquivos / 208.055 B na branch (a main do repo tem 18 blobs / 161.809 B); inclui DECISIONS_AND_OPEN_QUESTIONS.md (22.568 B), ARCHITECTURE.md (24.881 B), AGENTS.md (16.339 B), PLANEJAMENTO_… | Desktop · Agent Hub · todos os produtos | reutilizar o formato (visão → regras → decisões → backlog → resumo de sessão) como contrato mínimo de projeto, sem criar estrutura nova | cada produto escreve o próprio corpo de método e a pesquisa não o consome — é a causa da duplicação que a rodada 32 precisou registrar como lacuna — c… | P2 |
| **E-E4** | Sincronização offline com fila, cache e conflito decidido por humano | `BloomRX/Lia-Go` @ `be218893a5` · LiaGo.bat (3.571 B), apps/api/src/audit.ts (1.038 B), apps/api/src/authz.ts (3.793 B), apps/api/… | apps/ = 107 arquivos / 1.004.787 B e packages/ = 44 / 328.475 B; LiaGo.bat (duplo clique: puxa, instala, sobe banco, testa, grava relatório/diagnóstico, envia e mantém o app no ar); devkit.json declara … | Desktop · Agent Hub | adaptar o desenho (fila + cache + conflito com decisão humana) ao Desktop; não importar stack móvel | as frentes B (executar com permissões) e D (recuperação de atividades) pedem exatamente isto, e há desenho + suítes em outro produto — classe: Candida… | P2 |
| **E-E5** | DevKit universal: sync, validate, pr, create-repo, diagnose — em 5 cópias divergentes | `BloomRX/3d-sprite` @ `a69e6cec01` · DevKit.bat (1.040 B), tools/README.md (4.630 B), tools/devkit.example.json (231 B), tools/projec… | DevKit.bat é o MESMO blob 70111a72… em 4 repositórios (3d-create, 3d-sprite, Lia-Go, Lia-Studio) — e é o único conteúdo da main de 3d-create/3d-sprite (6 blobs / 102.372 B cada); tools/projec… | todos os produtos | consolidar em um componente com devkit.json por projeto — não criar o sexto | fork silencioso: cinco cópias sem dono, uma delas mais nova que as outras e sem o bloco full_tests — classe: Pendente de validação | P1 |
| **E-E6** | Garantias de instalação reentrante no Windows (PowerShell 5.1, Steam, Blender) | `BloomRX/3d-create` @ `9e4bc91f71` · BLOOM.bat (373 B), util/ext_install.py (3.052 B), util/instalar_addon.py (1.750 B) | o instalador lê a versão instalada do add-on, compara com a do repo e remove a antiga; localiza Blender da Steam via libraryfolders.vdf; evita ?? porque o .bat chama PowerShell 5.1; tem limpador de instal… | Forge · Desktop | reutilizar o padrão de garantia de versão + descoberta de runtime local como utilitário compartilhado | nenhum produto tem garantia de versão instalada — é o motivo de metade dos NOT_RUN por ambiente — classe: Candidato à reutilização | P2 |
| **E-E7** | Registro de capacidades do ecossistema (o índice que precisa apontar para cá) | `BloomRX/Lia-AgentHub` @ `8c14ec85a7` · THIRD_PARTY_NOTICES.md (8.839 B), docs/DECISION-REGISTER.md (38.258 B) | THIRD_PARTY_NOTICES.md (8.839 B) no Hub; docs/DECISION-REGISTER.md (3.793 B) no Hub; Lia-Studio tem o seu THIRD_PARTY_NOTICES.md também — dois produtos com aviso de terceiros, a Research com data/inven… | pesquisa (governança) | atualizar o índice: cada uma das 49 capacidades passa a apontar para repo@commit:caminho quando existir | o índice de capacidades não referencia nenhuma das implementações próprias listadas aqui — é por isso que a duplicação foi descoberta por índice, não … | P2 |
| **E-E8** | Registros de execução, branch e sessão no produto | `BloomRX/Lia-Studio` @ `0e7b994919` · Studio-Windows-Evidence.bat (1.138 B), docs/BRANCH-CLEANUP-2026-11-26.md (7.734 B), docs/EVIDENC… | docs/EVIDENCE-AND-EXECUTION-HISTORY.md (2.152 B), docs/LEIA-ME-SESSAO.md (3.972 B), docs/BRANCH-CLEANUP-2026-11-26.md (7.734 B), docs/STATUS-IMPLEMENTACAO-2026-11-01.md (5.092 B) + tools/windows_eviden… | Desktop · Research · todos | reutilizar windows_evidence.py como coletor padrão de evidência em Windows (frente E) | a casa tem protocolo de registro; o produto tem coletores de evidência Windows que ninguém usa — classe: Candidato à reutilização | P1 |
| **E-E9** | CI de produto: dois workflows de gate nativo | `BloomRX/Lia-Project` @ `bae77237ec` · .github/workflows/devflow-ci.yml (3.849 B), .github/workflows/lia-native-windows.yml (10.117 B) | devflow-ci.yml (10.999 B) e lia-native-windows.yml (2.967 B) na main do Desktop; .github/ = 2 arquivos / 13.966 B (14.359 B no ramo forge-humanoid-stage) | todos os produtos · Research | reutilizar o par de workflows como modelo de CI por produto (não criar o terceiro) | a casa tem gates de documento; o produto tem gate de execução nativa com CI — classe: Candidato à adaptação | P3 |
| **E-E10** | Contrato de publicação e handoff de marca (modelo de manifesto) | `BloomRX/BloomStudios-Branding-Review-TEMP` @ `350891e0b8` · BRAND_BRIEF.md (2.357 B), CODEX_HANDOFF.md (2.230 B), PUBLICATION-MANIFEST.md (4.602 B) | 77 blobs / 18.929.995 B; PUBLICATION-MANIFEST.md (4.602 B), CODEX_HANDOFF.md (2.230 B), BRAND_BRIEF.md (2.357 B), README.md (3.504 B) e 2 Relatorio-Tecnico.md (5.323 e 4.237 B) — repositório de revisã… | Research · Desktop | reutilizar a separação brief/handoff/manifesto como formato de encaminhamento; não mover os 18 MB | a casa tem o protocolo; o handoff para agente implementador está formatado aqui, com brief separado — classe: Candidato à adaptação | P3 |
| **E-E11** | Sonda de memória e ambiente para decisão de carga (16 GB) | `BloomRX/ChibiCreate` @ `312fe67a48` · scripts/chibi/memprobe.py (14.636 B) | 14.634 B dedicados a medir memória antes de carregar modelo; tests/test_memprobe.py (5.542 B) cobre o módulo | Model Lab · Desktop | reutilizar a sonda como pré-passo de qualquer ensaio local | a casa escolhe carga de modelo por documento, não por medição; existe o instrumento — classe: Candidato à reutilização | P2 |

---

## 5. Linhas vermelhas: o que **não** se recupera

### 5.1 · Os 3 registros de não-reuso

| ID | Componente | Onde | Estado medido | Por que não se recupera |
|---|---|---|---|---|
| **R-1** | Repositório de aprendizados com arte de terceiros (risco, não reuso) | `BloomRX/3d-create` @ `9e4bc91f71` | assets/ = 169 arquivos / 290.588.957 B e plugins/ = 13 arquivos / 109.905.523 B no commit lido — 99,8 % dos 401 MB do repositório são material de terceiros num repo público; a main tem só o DevKit (102.372 B) | não reutilizar; registrar como risco de redistribuição e manter fora de qualquer handoff |
| **R-2** | Empacotamento de add-ons pagos junto do produto | `BloomRX/3d-create` @ `9e4bc91f71` | 11 arquivos / 109.905.523 B, com RetopoFlow, SquishyFX, Stylized Asset Suite v4.0 Pro e Motion2MixamoRig citados no plugins/README.md com «Uso pessoal/estudo; não redistribuir» | não reutilizar; usar o plugins/README.md como exemplo de registro de versão/autoria (auditoria out/2026) |
| **R-3** | Repositório anunciado para ensaios de VRM (vazio) | `BloomRX/Lia-VRM-Tests` @ `00e577d4f1` | 1 arquivo, 15 B na main (a branch docs/readme-product-first-20261127 tem 1 README de 2.347 B); nenhum dossiê em repositories/ para o repositório (ls repositories · grep -i vrm → só vrm-conversion de terceiros) | não reutilizar: registrar como vazio e decidir entre preencher com os 3 verificadores já existentes (rig_profiles, check-native-avatar-rig, o nó VRM de 3d-create) ou arquivar |

Mais quatro regras que a rodada se impôs e que valem para as próximas:

1. **Não reintegrar o que o produto já tem.** `lia/core/src/memory/{contracts,store,context,markdown}.ts`
   (1.634 / 10.278 / 2.660 / 5.214 B) + `lia/core/test/memory-store.test.ts` (11.305 B) e o motor
   `lia/runtime/src/voice/engines/kokoro/` (13 arquivos) **já estão na `main` do Desktop**. Qualquer
   proposta de "adicionar memória"/"adicionar voz" a este commit é redundante, e o `D-D1`/`D-D2` existem
   para que a próxima rodada não os repita.
2. **Não adotar pipeline externo concorrente do que a casa já resolveu, limpo e sob MIT**
   (`ComfyUI_Colab/custom_nodes/ComfyUI-Lia-TextureProjection/`, 9 arquivos / 67.106 B) — a rodada 32
   deixou o UltraTex como candidato; ele continua candidato, mas agora **com alternativa própria lida**.
3. **Não embutir modelo.** O grafo autorizado mais pesado — `ComfyUI_Colab/Workflows/Lia_Texturizar.json`
   (277.374 B, lido por `contents` + `base64 -d` em `b1308148c3`) — tem **266 nós em 38 tipos
   distintos**, dos quais **28 instâncias são do nó próprio da casa** (`LiaRenderTextured` 10,
   `LiaPickReference` 9, `LiaProjectTextureAccumulate` 9) e o resto se confunde com o núcleo do ComfyUI
   (`ReferenceLatent` 52, `PreviewImage` 31, `VAEEncode` 28, `SamplerCustomAdvanced` 9 …). O índice de
   licenças do próprio repositório (`licencas/INDICE.md`, 45 linhas, 30 de tabela, com 5 pacotes
   `ComfyUI-*` nomeados) **não cobre o grafo inteiro**, e pelo JSON não é possível separar o que é núcleo
   do que é pacote de terceiro. Consequência: nada disso pode virar produto com pesos embutidos; pode
   virar **receita com modelo plugável** e só — que é exatamente o formato que a casa já usa em
   `ChibiCreate/scripts/chibi/recipe.py`.
4. **Não levar material pago/não redistribuível para nenhum lugar.** Ver `R-1`/`R-2`: 383 MB de terceiros
   num repositório público, contra a política que o próprio repositório declara.

---

## 6. Correções para a base de pesquisa (8 retificações de descrição)

Nenhuma muda `estado_pesquisa` de dossiê algum; todas são fatos públicos que a base descrevia de outro
jeito. A correção é **proposta**: quem edita índice de produto é a rodada do produto.

| # | Onde está | O que a medição mostrou (2026-11-28) | Correção sugerida |
|---|---|---|---|
| 1 | `ecosystem/ECOSYSTEM-MAP.md` (linha da Desktop: "construído sobre o fork do Project AIRI") e o que resta dessa ideia nos índices | a `main` do `Lia-Project` tem **0 caminhos `airi*`** em 686 blobs; o commit `d6eb8b81` (2026-11-25) diz **«Retira a cópia vendorizada do AIRI da main»**; `devkit.json` declara `ignore_dirs` compatível com a saída do fork; `lia/` = 321 arquivos / 8.169.486 B, `docs/` = 194 / 17.531.095 B, `tools/` = 85 / 944.991 B, `Tests/` = 34 | atualizar a descrição estrutural do Desktop: o runtime é próprio; o fork é histórico, não dependência |
| 2 | qualquer linha que trate o Hub como tendo `data/`, `evidence/` e `rooms/` na raiz (e o que se infere disso) | `Lia-AgentHub@main` tem **`docs/` 78 · `src/` 34 · `tests/` 34 · `packaging/` 4 · `scripts/` 9 · raiz 3 `.md` (25.232 B) + `pyproject.toml` + `.github/` 1**; `data/`, `evidence/` e `rooms/` **não existem** (0 arquivos por seletor na árvore) | conferir antes de citar árvore de produto: as evidências do Hub moram em **`Lia-AgentHub/docs/operations/evidence/`** |
| 3 | `audits/TECH-TRANSFER-2026-11-28.md` §A (receitas declarativas) e §A.3 | "receita declarativa" existe implementada em `ChibiCreate/scripts/chibi/recipe.py` (6.065 B; `SCHEMA_VERSION = 1`; 8 campos obrigatórios incluindo `artifact_sha256` e `approval_status`; `APPROVAL_STATES = (pending, approved, rejected)`; o docstring **nega** bit-exatidão por kernels/não-determinismo de atenção) e em `3d-create/docs/ANIME_RECIPES.md` (26.250 B) | acrescentar a referência própria — a rodada 32 só varreu fontes externas |
| 4 | `audits/TECH-TRANSFER-2026-11-28.md` §A/§B (textura multiview; Pixal3D/TRELLIS/Klein) | `ComfyUI_Colab@b1308148c3` tem nó **próprio, MIT lido, torch puro, v2 sequencial, 3 testes**, 5 arquivos em `Workflows/` (477.782 B: 4 `Lia_*` + 1 de conceito) gerados por script com validador próprio (`scripts/` = 14 arquivos / 117.976 B, entre eles `batch_survivors.py` de 10.969 B), e `licencas/` com 30 arquivos / 38.626 B — 27 evidências JSON + índice de 45 linhas | a lacuna deixa de ser "pesquisar pipeline" e passa a ser "adotar o nó e o método de registro" |
| 5 | `projects/lia-model-lab/INDEX.md` §1/§6 (12 verificações · 0 executadas; `BLOCKED` de benchmark local) | existe instrumento da casa **no hardware do dono**: `LiaVoiceStudio/run-lab.bat` (97.446 B, 1 arquivo poliglota) com **SHA-256 conferido** do instalador, `environment.md` (15.618 B) e `lab/reports/evidence/a6-audiocpp-vulkan.txt` — ou seja, **há coleta Vulkan/AMD própria** | o `BLOCKED` continua válido para *esta* sessão; deve apontar para o instrumento em vez de parecer beco sem saída |
| 6 | `RESEARCH-BACKLOG.md` §5 item 1 (reproduzir as verificações do DevKit) e `audits/TECH-TRANSFER-2026-11-28.md` §D.1 (a tabela "5 cópias, mesmo commit") | o DevKit existe nos 5 repositórios, **com os bytes conferidos um a um por `contents`** (tamanho = tamanho da árvore em 25/25 casos): `DevKit.bat` **1.040 B, blob `70111a72` idêntico** em `3d-create` · `3d-sprite` · `Lia-Go` · `Lia-Studio`, e **5.604 B** (`de40b556`) só no `Lia-Project`; o `project_cli.py` da pasta tools em **5 tamanhos e 5 commits** — 69.003 B `b93256906f` (2026-10-11, BloomRX) · 64.159 B `cd7a46a14c` (2026-09-14, Lucas) · 63.959 B `497e26e5c7` (2026-10-12, BloomRX) · 63.586 B `cf5c79f75e` (2026-10-17, Lucas) · 67.982 B `6400e0c7b7` (2026-11-22, Lucas); o `README.md` da pasta tools é **4.630 B com o mesmo blob `b370c9d3` em 4** e 4.672 B (`d78b9857`) no `3d-create`; o `test_project_cli.py` da pasta tools tem **3 blobs distintos** (16.379 B `676afd7a` em `3d-create` e `Lia-Studio`; 17.424 B `4d372e6c` no `3d-sprite`; 16.930 B `1af87f71` no `Lia-Go`; 24.928 B `62ec8b8b` no `Lia-Project`); `devkit.json` está em **3** (591 B `3d-sprite` · 285 B `Lia-Go` · 152 B `Lia-Project`), **falta** em `3d-create` e no `Lia-Studio` (que tem só o `devkit.example.json` da pasta tools, 231 B). As datas/autorias da tabela §D.1 estão **confirmadas**; o que não está é a afirmação de que "as 5 cópias têm o mesmo commit" e o "5.735 B / blob `1465b15c…` / `c6800398` (2026-11-09)" do `DevKit.bat` do `Lia-Project` — medido hoje: **5.604 B**, blob `de40b556`, último toque `5b43334c0e` de 2026-10-15, e o mesmo tamanho nas 4 branches do repositório | nomear a cópia canônica (a mais nova, `6400e0c7b7`, é também a maior) e tornar o `devkit.json` obrigatório antes de reproduzir qualquer verificação — é a ação `E-E5` |
| 7 | a frase "13/14 repositórios não classificam licença" ainda não estava em lugar nenhum da base — passa a estar aqui, porque é pré-requisito de qualquer reuso | API `license`: 13 × `null`, 1 × `NOASSERTION` (`Lia-Studio`); lido direto, `LICENSE` só existe no `Lia-Studio` (1.539 B — **MIT**, "Copyright (c) 2026 BloomRX e colaboradores da Lia Studio"); os outros **10 testados** dão 404 (`Lia-Go`, `ChibiCreate`, `SilksongREA`, `animations-free`, `ComfyUI_Colab`, `3d-sprite`, `3d-create`, `Lia-AgentHub`, `LiaVoiceStudio`, `Lia-Project`); este repositório tem `LICENSE.md` (1.087 B, texto próprio) | abrir **uma** linha de política própria em `governance/LICENSE-AND-PROVENANCE-POLICY.md`: o `NOASSERTION`/`null` aqui é o **inverso** do erro da rodada 32 — nem licença ausente é licença proprietária, nem licença própria é licença ausente |
| 8 | ausência estrutural: `repositories/` tem **61 dossiês** e **nenhum** é de primeiro-party; `data/inventory/` tinha 4 inventários datados e nenhum de produto | os índices `projects/*/INDEX.md` (§1 de cada um) listam pesquisa consolidada, mas nenhuma das 35 branches medidas estava inventariada | a matriz desta rodada (`internal-components-*.tsv`) é o primeiro índice de primeiro-party; a casa não precisa de estrutura nova, precisa de **continuidade**: reexecutar a varredura a cada rodada grande, como `tools/check_upstream.py` faz com os 61 upstreams |

---

## 7. Métricas de recuperação

| Métrica | Valor | Como foi medida |
|---|---|---|
| Repositórios públicos da casa | **14** | `users/BloomRX → public_repos = 14`; `orgs/BloomRX` → 404 |
| Nomes citados sem leitura possível | **12** (6 privados/não instalados + 6 com 404) | `gh api repos/BloomRX/<nome>` sobre 26 nomes |
| Branches com SHA, data, autor e assunto | **35** | `branches?per_page=100` + `commits/<sha>` |
| Branches que não são `main` — e todas à frente | **21 / 21** | `compare/main...<branch>` |
| Pares de branches sobrepostos | **2** de 7 pares testados (`Lia-Go`, `LiaVoiceStudio`) | `compare/<outra-branch>...docs/readme-product-first-20261127` → `status: ahead`, `ahead_by: 1` |
| Repositórios com ≥1 branch à frente | **13 de 14** | idem |
| Commits fora da `main` | **574** sem dupla contagem (707 somando as 21 branches) | `ahead_by` somado, menos as 2 sobreposições medidas por `compare` entre branches do mesmo repo |
| Árvores recursivas lidas | **35 / 35 sem truncamento** · 6.317 blobs | `git/trees/<sha>?recursive=1` |
| Componentes na matriz | **47** × 17 colunas | `data/inventory/internal-components-2026-11-28.tsv` |
| Bytes somados nos componentes | 302.599.662 B (**~12 MB** excluindo os 290,6 MB de terceiros) | soma dos seletores por árvore |
| Arquivos lidos | **43** caminhos consultados · **42** com conteúdo · **1** 404 registrado | `contents/<caminho>?ref=<branch>` + `base64 -d` |
| Arquivos com ≥1 das 7 marcas estruturais | **30 de 42** (22 com ≥2) | `grep -oicE` sobre o texto decodificado |
| Repositórios próprios **sem** licença legível | **12 de 14** | campo `license` da API + `contents/LICENSE` (10 testados) |
| Handoffs | **44** (Forge 18 · Hub 5 · Studio 5 · Desktop 5 · transversal 11) | §2.1 e §4 |
| Linhas vermelhas | **3 IDs + 4 regras** | §5 |
| Retificações de descrição | **8** | §6 |
| Testes executados nesta rodada | **0** — nada foi executado; todo número de produto é `REPORTED` | — |
| `estado_pesquisa` alterado · dossiês novos | **0 · 0** | por `governance/INVESTIGATION-PROTOCOL.md` §4.6 |

---

## 8. Fronteira do que se pode afirmar aqui

1. **Nenhum código foi executado.** Não há, nesta rodada, uma única linha nova em `data/testing/test-log.tsv`
   (a régua continua em **56 registros / 36 `object_id` de 61 dossiês**, `governance/EVIDENCE-STANDARDS.md`),
   e nada do que os READMEs declaram — os 462 testes do `Lia-Go`, os 15 suítes do `3d-create`, os
   18 do `ChibiCreate`, os 37 do `Lia-Studio`, os 34 do `Lia-AgentHub` — foi conferido. Os números estão
   aqui como **evidência de que existe teste escrito**, não como aprovação.
2. **A leitura foi de cabeçalho e estrutura**, com os pontos de decisão lidos inteiros (o contrato de
   animação, o `quality_gates.yaml`, o `recipe.py`, os `SKILL.md`, o `DevKit.bat`, o `rig_profiles.py`).
   Dos 47 componentes, **24** têm ao menos um arquivo lido no essencial (o campo `estado_real` de cada
   linha diz exatamente o que foi lido); os outros **23** foram conferidos por árvore — caminho, tamanho,
   idade, autor do head — sem leitura de corpo.
3. **O Forge continua não lido** (§1.1): 18 dos 44 handoffs terminam num "ponto de contato" que só fecha
   com acesso autorizado pelo dono.
4. **Custo de token segue sem régua na casa**: 0 arquivos com `tiktoken`, mesmo resultado da rodada 32
   (registrado em `RESEARCH-INDEX.md` §6). A recuperação não fecha essa lacuna porque ela não é de
   código — é de medição.
5. **Uma divergência de ponteiro foi conferida e não foi corrigida**: `projects/lia-agent-hub/INDEX.md` §5
   liga o gap **E-4** a `LR-AGENT-002`; a descoberta desta rodada dá a resposta factual ao **E-7** — o
   verificador já existe em `Lia-AgentHub` @ `a4bbb4749c` (`adapters/packager.py` 18.644 B vs 14.620 B na
   `main`; teste de integridade 10.500 B vs 7.942 B), com o handoff datado na `main`. Falta decisão de
   merge, não código.

---

## 9. Continuidade

Uma próxima ação, uma, e é a do protocolo (governança, §"resumo de rodada"):

> **Rodada 34 — mesclar ou arquivar.** Levar ao dono as 5 decisões de branch abertas desta matriz
> (`Lia-Studio@feat/forge-v1…`, `Lia-AgentHub@feat/file-provenance-pilot`, `Lia-Project@codex/forge-humanoid-stage`,
> `Lia-Project@codex/desktop-home-v2-r04`, `LiaVoiceStudio@arena/e6163ffc`) com a pergunta única:
> *mesclar na `main`, reabrir, ou arquivar?* — porque enquanto a resposta não existir, cada rodada desta
> base vai continuar descobrindo por acaso o que já foi feito.

Propagação escrita nesta rodada:

| Arquivo | Mudança |
|---|---|
| `data/inventory/internal-repos-2026-11-28.tsv` · `internal-trees-2026-11-28.tsv` · `internal-components-2026-11-28.tsv` · `internal-access-2026-11-28.tsv` · `internal-files-read-2026-11-28.tsv` | 5 inventários novos (35 + 35 + 47 + 26 + 43 linhas de dados) |
| `README.md` | contagem `.md` atualizada e linha da rodada 33 na tabela de verificação |
| `audits/README.md` | linha da rodada 33 na tabela, com a natureza declarada (inventário próprio, não conferência de upstream) |
| `RESEARCH-INDEX.md` | §6 com as **6** lacunas/achados novos da rodada (o digest é inventário próprio, não dossiê: não entra em §3 nem em `catalog/catalog.tsv`) |
| `RESEARCH-BACKLOG.md` | §5 com os itens **21–25** (a fila de recuperação P1 e os dois P0) |
| `RESEARCH-CHANGELOG.md` | entrada `CONSOLIDATE` da rodada 33 no topo (append-only) |

**Fechamento em 2026-11-29 (rodada 34).** A pergunta de continuidade acima foi respondida em parte sem
que a base fizesse nada: o `Lia-Studio` **mesclou** o `S-C1` na `main` (`6ef8f4cb1c`) e o `Lia-AgentHub`
agora tem **PR #1 aberto** para o `H-B3`. A conferência dos 35 ponteiros, a régua de 5 estados para as 47
linhas e a consolidação da Rodada 04 da issue #1 estão em `audits/RECOVERY-FOLLOWUP-2026-11-29.md`, com o
acompanhamento em `data/inventory/internal-recovery-tracking-2026-11-29.tsv`. Este digest não foi reescrito:
ele é o snapshot de 2026-11-28, e as correções de conteúdo feitas nele (47 × 17, 56 ossos, 574 commits,
âncoras reais do hairdeck e do pacote de Skills) já estavam aplicadas antes dessa data de referência.

**Emenda de 2026-11-29 (`DR-0024`, consolidação funcional).** Os **6** repositórios não legíveis deste
digest passam a **7**: `ProjectRacers` — citado pelo dono como projeto de jogo — responde **403** (existe,
privado), não 404, medido por conferência de existência. A classificação por classe (produto · jogo ·
ferramenta experimental · biblioteca · pipeline · laboratório · infraestrutura · acervo · ambiente de
validação) e a releitura das 47 linhas por família funcional estão no §10 do follow-up e em
`data/inventory/internal-consolidation-map-2026-11-29.tsv`. Nenhuma linha da matriz foi rebaixada.

Nenhum `projects/*/INDEX.md` foi editado **pela rodada 33** (a rodada 34 acrescentou uma seção de handoff em
cada índice de produto, apontando para o acompanhamento). Nenhum arquivo de produto foi tocado. Nenhum
material privado foi pedido.
