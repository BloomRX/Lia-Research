# RECUPERACAO-FOLLOWUP-2026-11-29 — Fechamento operacional da recuperação + consolidação da Rodada 04

| Campo | Valor |
|---|---|
| Rodada | **34** — acompanhamento dos componentes recuperados · consolidação das descobertas públicas da **Rodada 04** da issue `BloomRX/Lia-Research#1` |
| Data | 2026-11-29 (ponteiros medidos hoje; a referência interna da base segue 2026-11-28) |
| Natureza | conferência de ponteiros + camada de acompanhamento + síntese de rodada · **não** é dossiê de terceiro, **não** é adoção, **não** reabre as auditorias de 2026-11-28 |
| Não repetido de propósito | a matriz de 47 componentes (`data/inventory/internal-components-2026-11-28.tsv`), a varredura das 35 árvores, a conferência de upstream dos 61 dossiês, a triagem externa da rodada 32 |
| Método | `gh api` somente: `branches?per_page=100` (14 repositórios), `git/trees/<sha>?recursive=1` (6 árvores: Studio `main`/`feat`, Hub `main`/`feat`, `Lia-Project@main`, `3d-create@arena`), `compare/<a>...<b>` (4), `contents/<arquivo>` + `base64 -d` (5 arquivos lidos no topo). Nenhum clone, nenhuma execução, nenhum material privado pedido |
| Saída | este digest · `data/inventory/internal-recovery-tracking-2026-11-29.tsv` (47 × 12) · `data/inventory/internal-repoint-2026-11-29.tsv` (35 × 6) · 6 seções novas em `projects/*/INDEX.md` |
| O que **não** foi verificado | toda execução alegada nos produtos (o `Test-Lia.ps1`, o gate Electron do Studio, os 520 runs Godot headless da issue): são `REPORTED`; o conteúdo de `Lia-Forge` (403 re-medido); os 490 vídeos ainda sem ficha da issue |
| Estado da base | 0 dossiês novos · 0 `estado_pesquisa` alterado · 0 arquivos de produto tocados |

> **Por que esta rodada existe.** A rodada 33 terminou com uma pergunta (§9 do digest): *mesclar, reabrir ou
> arquivar?* A resposta chegou sozinha — e não é pequena: o `Lia-Studio` **mesclou** o contrato de animação na
> `main` enquanto a base escrevia o inventário. Isso expõe o buraco de processo, não o de pesquisa: a matriz
> de 47 componentes não tinha **nenhum lugar onde o estado de cada encaminhamento fosse registrado**, então
> uma mudança de ponteiro de produto não tinha como ser captada. Esta rodada cria esse lugar (§3) e o preenche
> com o que foi medido hoje.

---

## 1. Conferência de ponteiros: 32 dos 35 pararam de se mexer

`data/inventory/internal-repoint-2026-11-29.tsv` compara head a head os 35 `(repo, branch)` do inventário de
ontem com o `branches?per_page=100` de hoje.

| Estado | Qtd | O quê |
|---|---|---|
| **igual** | **32** | nada se moveu em `ChibiCreate`, `3d-sprite`, `3d-create`, `ComfyUI_Colab`, `LiaVoiceStudio`, `SilksongREA`, `Lia-Go`, `animations-free`, `Lia-VRM-Tests`, `BloomStudios-…-TEMP`, `Lia-AgentHub` (`main` **e** a branch do piloto), todas as branches `docs/readme-product-first-20261127`, e a `main` do `Lia-Project` |
| **moveu** | **3** | `Lia-Studio@main` `0e7b994919` → **`6ef8f4cb1c`** · `Lia-Studio@feat/forge-v1…` `f1fe046fa8` → `dec11b2638` · `Lia-Project@codex/forge-humanoid-stage` `14bfa81ef4` → **`e42ac87a74`** |
| **sumiu / renomeou** | **0** | nenhuma das 35 branches foi apagada |
| novo branch | **0** | nenhuma branch foi aberta desde a R33 |

Duas leituras: (i) a casa **não** está parado — o que está parado é o que a rodada 33 já tinha lido, e a
atividade se concentra exatamente nos dois produtos que a matriz colocou como "já instrumentados"; (ii) a
quantidade de movimento (3 de 35 em ~1 dia) é o ritmo real de merge da casa, o que dimensiona a fila: os
44 handoffs não vão "se resolver sozinhos" em uma rodada, mas também não vão apodrecer — o caso do Studio
mostra um piloto de 22 commits indo para a `main` em **dois dias** de trabalho do produto.

## 2. O que os agentes implementadores já fizeram com o que a rodada 33 apontou

### 2.1 `Lia-Studio` — o `S-C1` saiu de "branch não mesclada" para "está na `main`"

`compare/0e7b994919…6ef8f4cb1c`: **26 commits, 25 arquivos tocados, 12 adicionados**. Head da `main`:
`Merge pull request #2 from BloomRX/feat/forge-v1-json-workspace-20261126`.

| O que a R33 pediu (`S-C1`) | O que a árvore de hoje mostra |
|---|---|
| "não há gate de aceite a criar: há `verify_alpha.py` + suítes + um coletor Windows que a Research não usa" — e a recomendação era **mesclar**, não reimplementar | `verify_alpha.py` foi **modificado** (+3 linhas de diff) no mesmo merge; `.github/workflows/forge-v1-contract.yml` **1.326 B** na `main`; `tools/verify_forge_v1_electron.cjs` adicionado, com o comentário de topo «Gate em Windows com navegador e compositor reais, sem dependências do Studio» |
| o contrato `docs/ANIMATION-AUTHORING-V1.md` só existia na branch | está na `main` com **11.045 B**, e o `compare` marca o arquivo como `modified` (118 linhas somadas de adição+remoção) **dentro do próprio intervalo do merge** — ou seja, o documento mudou de versão no caminho, não é o mesmo byte a byte da branch que a rodada 33 leu |
| as 5 fixtures oficiais só na branch | `tests/fixtures/forge-v1-official/{concordancia,curiosidade,negacao,ocioso,saudacao}.json` na `main` (~1.960 B cada) |
| o editor/preview do workspace | `app/lia/forge_animation.py`, `app/lia/animation_authoring.py` (11.915 B), `app/static/forge-animation.{html,js}` (3.644 / 9.192 B) na `main` |
| — | duas suítes novas que a R33 não conhecia: `tests/test_forge_animation.py` (+197 linhas) e `tests/test_forge_animation_webview.mjs` (+139) |

Estado na régua: **pesquisa ✓ · recomendação ✓ · decisão = do produto (mesclou) · implementação = `main` ·
validação real = `REPORTED`** — este sandbox não executou nada, e o gate é de Windows/Electron por
declaração do próprio arquivo.

### 2.2 `Lia-Project` (Desktop) — o eixo do avatar humanoide ganhou corpo na branch

`codex/forge-humanoid-stage`: ahead **4 → 6**, arquivos tocados vs `main` **15 → 16**, dois commits novos de
2026-11-29 («Valida o rig humanoide no Stage instalado pelo NSIS» / «Registra a validação de avatares no
Stage instalado»). O que a R33 tinha registrado como "QA de avatar em branch" virou:

- **um defeito real resolvido com medida**: o documento novo `docs/reports/LIA-DESKTOP-FORGE-HUMANOID-WINDOWS.md`
  (90 linhas) descreve o `VRM.update()` sobrescrevendo as rotações do `AnimationMixer`, com o sintoma em
  número — *o cosseno de `leftUpperArm` era `1` onde a trilha de −60° previa `0,5`* —, e a regra de correção
  (impedir a cópia quando o clipe tem trilha de posição/rotação em junta humanoide; somar morphs durante o
  desenho e restaurar ao fim do quadro);
- **um contrato de entrega escrito do lado do consumidor**: 3 passos "Como entregar um avatar pelo Forge"
  — VRM autocontido com o clipe embutido, preset **Modelo 3D portátil** + destino *Lia Desktop · avatar VRM*
  com **SHA-256 conferido no manifesto do pacote**, importação no Stage;
- **o gate que a R33 citou como lacuna cresceu**: `lia/desktop/scripts/check-native-avatar-rig.mjs`
  **25.670 B → 27.901 B**;
- **a fixture com licença ao lado**: `lia/stage/test/fixtures/robo-pendulo.vrm` **47.888 B** +
  `robo-pendulo.LICENSE` **1.172 B** (MIT, «Copyright (c) 2026 Lia Forge contributors») e a nota de que o
  gate cria a variante animada **só na pasta de evidências**. Na `main` do `Lia-Project` há **0** arquivos
  `.vrm`/`.vrma`/`.glb` (medido na árvore de 686 blobs) — tudo isso é branch;
- um teste escrito novo: `lia/stage/test/presence-avatar-ipc.test.ts` (+15 linhas) e CI tocado
  (`.github/workflows/lia-native-windows.yml` +9).

Estado na régua: **`D-D5` EM CURSO · `F-A3` AGUARDANDO DONO, mas com o vizinho resolvendo o mesmo gate** —
e é a primeira vez que um item da matriz tem *prova de progresso* em vez de *prova de existência*.

### 2.3 `Lia-AgentHub` — o `E-7` continua a um clique de merge, e agora há PR aberto

`main` inalterada (`8c14ec85a7`), `feat/file-provenance-pilot-20261126` inalterada (`a4bbb4749c`), mas a
lista de PRs responde à pergunta que a rodada 33 deixou em aberto: **PR #1 `open`** (o piloto de
proveniência, 3 commits / 3 arquivos: `adapters/packager.py` 14.620 → 18.644 B,
`tests/security/test_integrity_and_packages.py` 7.942 → 10.500 B) e **PR #2 `open`** (o README de catálogo,
head `67408b8bc6` da branch `docs/readme-product-first-20261127`). Nada foi mesclado, nada foi arquivado. O `E-7` da pesquisa é, hoje, um clique — e a
recomendação da rodada 33 continua a mais barata da fila inteira.

### 2.4 `Lia-Forge` — a fronteira não mudou

Re-medido hoje: `gh api repos/BloomRX/Lia-Forge` → **403 `Resource not accessible by integration`**, e o
`git/trees/5b460111fe3584ef0242f3e647ba5291234f72b6` (o commit que o relatório do Desktop cita como fonte do
Robô Pêndulo e do manifesto) devolve o mesmo 403. Continua valendo o limite da rodada 33: **18 dos 47
componentes terminam num ponto de contato que só fecha com acesso autorizado pelo dono** — e a novidade é
que o *caminho* para essa autorização apareceu: o próprio produto publica a URL da árvore de exemplo.

## 3. A régua de 5 estados (o instrumento novo desta rodada)

`data/inventory/internal-recovery-tracking-2026-11-29.tsv` — 47 linhas × 12 colunas, uma por encaminhamento
da matriz (`F-A*`, `H-B*`, `S-C*`, `D-D*`, `E-E*`, `R-*`), com os cinco estados separados e cada um com sua
âncora:

| Estado | O que significa nesta base | Fonte do preenchimento |
|---|---|---|
| **Pesquisa** | o componente foi medido (bytes, caminhos, idade do head) e tem linha na matriz | `internal-components-2026-11-28.tsv` |
| **Recomendação** | existe um verbo (`reutilizar`/`adaptar`/`não recuperar`) + prioridade + parágrafo no digest | `audits/INTERNAL-RECOVERY-2026-11-28.md` §4 |
| **Decisão de adoção** | cabe ao dono ou ao produto — a pesquisa **não** decide; o estado é o que `decisions/` e o histórico do produto mostram | `grep` em `decisions/` (0 registros) + `gh api` de PRs |
| **Implementação** | o que a árvore do produto contém hoje | `git/trees` + `compare` + `contents` de 2026-11-29 |
| **Validação real** | execução conferida; `REPORTED` quando só o produto alegou | `data/testing/test-log.tsv` (0 linhas de primeiro-party) |

Como ficou o quadro inteiro (contagem pela coluna `decisao_adocao` do TSV):

| Estado de decisão | Linhas | Leitura |
|---|---|---|
| `AGUARDANDO` | **31** + 1 `AGUARDANDO DONO` (`F-A3`) | a massa da fila: nada foi decidido, nada foi portado |
| `NÃO ACOMPANHÁVEL AQUI` | **7** | destino Forge/Model Lab/pesquisa interna — sem árvore legível |
| `ABERTA` (risco, não adoção) | **3** | `R-1`, `R-2`, `R-3` |
| `JÁ INCORPORADO` | **2** | `D-D1`, `D-D2` — memória e voz já são o produto |
| `EM DECISÃO` (PR aberto) | **1** | `H-B3` — o piloto do Hub |
| `DECIDIDA` / `EM CURSO` | **2** | `S-C1` (mesclado na `main`) e `D-D5` (Desktop movendo o gate na branch); `F-A3` está na primeira linha, como `AGUARDANDO DONO` |
| **Total** | **47** | 31 + 1 + 7 + 3 + 2 + 1 + 2 |

Implementação, pelo mesmo critério medido: `IMPLEMENTADA 1` · `IMPLEMENTANDO/EM CURSO 2` ·
`EQUIVALENTE PRESENTE 5` (`H-B3` no Hub-branch, `H-B4`/`H-B5`/`E-E5`/`E-E8` no Desktop/Hub) ·
`PRESENTE 2` (`D-D1`, `D-D2`) · `NÃO INICIADA 27` · `não verificável 7` · `n/a 3`.

**Regra de continuidade declarada:** reexecutar esta tabela a cada rodada grande, do mesmo modo que
`tools/check_upstream.py` reexecuta a dos 61 upstreams. É a única forma de a recuperação não virar
fotografia.

---

## 4. Rodada 04 da issue #1 — o que é público, o que muda, o que não muda

O corpo da issue cresceu de 9.523 para **12.742 caracteres** (lido por `gh api` hoje; 0 comentários, `open`).
A Rodada 04 é a primeira que traz **números próprios de aceite** por frente, e não só candidatos:

| Frente | O que a Rodada 04 alega (transcrito, não conferido) | Próximo aceite que ela mesma pede |
|---|---|---|
| **Hub** | 36 células em Linux; dois corpora sintéticos com **−93,3%** e **−71,0%** de tokens locais de conteúdo, **48/48 evidências** por corpus; `RTK` OSS preservou códigos de saída e falhas mas **perdeu um aviso novo em 4 casos** | rodar o protocolo em **Windows** com baseline e ablações, qualidade pareada, tokens observados e cobrança efetiva |
| **Forge** | **11 saídas** Three.js + Manifold e Blender validadas pelo **Khronos glTF Validator** e importadas no Godot, com hierarquia, UV, variantes, LOD e animação rígida; kernels concordaram em **12 casos de volume** | repetir no Forge Windows, avaliar render/edição no Blockbench, testar rig esquelético |
| **Studio** | **1.664** casos estruturais, **128** reparos revalidados, **520** verificações Godot headless | validar dungeon em runtime, medir Windows pela rota normal, playtest humano |
| **Personagens** | fixture multiview detectou **6 defeitos**; o mesmo VRMA funcionou em **2 rigs** sintéticos; round-trip de GLB preservou morph e pesos verificados | provar com personagem autorizado e no Stage Windows; conferir licenças de modelos e o SDK |
| **Desktop + Foundation** | fixture Chromium passou em **6 combinações** de modo e janela, com menu contextual, foco, confirmação e eventos | validar Electron com Hub real, teclado, leitor de tela, voz e múltiplos monitores |
| **Retomada** | **345 de 836** IDs investigados (184 fichas novas por transcrição), 490 pendentes, 105 fichas completas + **1 em quarentena**, 165 fichas complementares (138 com revisão pendente) | fechar as 106 transcrições indexadas; a transcrição do **HairDeck** coincide com outro vídeo e **permanece em quarentena** |

**Nada disso é aceito por esta base.** As 6 linhas acima são `REPORTED` — o ensaio ocorreu na máquina do
dono, em Linux, com fixtures próprias. A régua da casa (`governance/EVIDENCE-STANDARDS.md`) continua em
**56 linhas / 36 `object_id`**, e nenhuma linha nova foi escrita aqui.

Uma reconciliação de números, porque as duas séries não se batem e não devem ser trocadas: a Rodada 02/03
registrou **100.872 → 18.216** (−81,9%) e **70.212 → 26.520** (−62,2%) de **tokens totais da chamada**;
a Rodada 04 registra −93,3% e −71,0% de **tokens locais de conteúdo**. Métricas distintas, não correção
uma da outra — a base passa a citar as duas com o rótulo de cada escopo.

---

## 5. Oportunidades complementares — onde a Rodada 04 e a matriz interna se cruzam

É a parte útil da consolidação: em cinco das seis frentes, o "próximo aceite" da issue pede uma coisa que
**já existe escrita em um repositório da casa** — o que transforma "experimentar candidato externo" em
"ligar as duas pontas e medir".

| # | O pede a Rodada 04 | O que a casa já tem (medido na R33/R34) | Lacuna real que sobra | O que eu faria primeiro | P |
|---|---|---|---|---|---|
| 1 | *Hub*: baseline/ablação em Windows, "tokens observados e cobrança efetiva" | a Skill `alethe` v19 **na `main` do Desktop** (`SKILL.md` 21.461 B, `metadata.version: "19"`) com a regra dura que o aceite da issue pede: «Reported-token budgets are not a hard per-call generation limit. Bound calls and wall time as well» + `playbooks.yaml` 22.394 B + `prices.json` 8.944 B + `schemas/plan.schema.json` 3.939 B | falta o **harness pareado** com o `RTK` e o registro de *aviso perdido* (4 casos) — nada na casa mede "aviso que sumiu" | protocolo de 4 casos de perda de aviso como fixture da frente de qualidade, usando as 5 fixtures `forge-v1-official` como molde de formato | P1 |
| 2 | *Forge*: 11 saídas validadas por Khronos + 12 casos de volume; "testar rig esquelético" | `3d-create/agent/bloom_agent/rig_profiles.py` — **56** ossos canônicos, 50 com par `.L/.R`, 30 de dedo, 4 perfis, importável sem `bpy` (`F-A3`); `probes/` com 5 JSON / 257.123 B de verificação de geometria (`F-A16`) | não há **verificador de rig no produto** — e o Desktop acabou de escrever o dele em branch, ainda fora da `main` | convergir: o `check-native-avatar-rig.mjs` (27.901 B, branch) + `rig_profiles.py` como vocabulário único, em vez de dois esqueletos privados | P1 |
| 3 | *Studio*: 1.664 casos estruturais, 520 verificações headless | o `S-C1` **foi mesclado**: `forge-v1-contract.yml` + `verify_forge_v1_electron.cjs` + 5 fixtures + `test_forge_animation.py`/`_webview.mjs` na `main` | o aceite da issue é **runtime Godot + playtest humano**; o gate do Studio cobre JSON/WebView, não o motor | registrar o par "gate do Studio existe / runtime não coberto" no backlog da frente C em vez de tratar 1.664 casos como qualidade de runtime | P2 |
| 4 | *Personagens*: 6 defeitos de fixture multiview; round-trip GLB com morph preservado | o nó de projeção multiview próprio (`ComfyUI_Colab/custom_nodes/ComfyUI-Lia-TextureProjection/`, 9 arquivos / 67.106 B, MIT lido, `unseen_mask` em `projection.py` 26.563 B, **3 testes** de CPU — `F-A10`) e `quality_gates.yaml` com `INPUT_VALID` ≥512/≤67.108.864 px e `max_semitransparent_ratio: 0.15` | falta o **conjunto de defeitos**: a issue achou 6, a casa tem um gate com 1 razão de semitransparência | transformar os 6 defeitos da issue em 6 casos de `quality_gates.yaml` (é dado, não código) | P1 |
| 5 | *Desktop + Foundation*: 6 combinações Chromium, WCAG 2.2, leitor de tela | `D-D3`/`D-D5` + o relatório novo do Stage com capturas por viewport/DPI; `lia/desktop/scripts/check-native-presence.mjs` e `check-native-install.ps1` tocados no mesmo commit | nada na casa mede **foco/teclado/leitor de tela**: `Tests/` tem 34 arquivos e a árvore de 686 blobs devolve **0** ocorrências de `a11y`, `accessib`, `aria-`, `screen-reader`, `leitor de tela`, `teclado` e `keyboard` (grep na árvore) | uma linha de política em `governance/` e um caso de fixture, antes de qualquer nova dependência de teste E2E | P2 |
| 6 | *Retomada*: 138 fichas com revisão pendente, HairDeck em quarentena | a quarentena tem causa técnica conhecida daqui: `colab/hairdeck_bloom.ipynb` 6.769 B + `agent/bloom_agent/bl.py` 11.370 B + `colab/test_bridge.ipynb` 5.468 B são **o hairdeck da casa** (`F-A4`) — e não existe `docs/HAIR_SYSTEM.md` nem `hairstyle_data.py` na branch | a transcrição do YouTube é de **outro vídeo**: a ficha não pode ser fechada por transcrição, só por descrição + docs | marcar a ficha como `parcial (fonte: descrição + doc do produto)` e usar o hairdeck próprio como referência, não o vídeo | P3 |

Complementaridade que importa para o registro, não para o código: a R04 **confirma** três escolhas da
matriz (evidência por arquivo no Hub = `H-B3`; licença por artefato = `F-A12`; contrato de animação =
`S-C1`) e **não** menciona nenhuma das 27 peças `NÃO INICIADA`. Nenhuma linha da matriz precisou ser
rebaixada por esta rodada.

---

## 6. Os dois P0 re-verificados (e o remédio que o próprio produto inventou)

1. **`R-1`/`R-2` continuam abertos.** Head de `3d-create@arena/01a0d27a-3d-create` inalterado
   (`9e4bc91f71`), `assets/` com 169 arquivos / 290.588.957 B e `plugins/` com 11 `.zip` / 109.897.978 B
   na árvore pública; nenhuma linha `CREDITS` na árvore inteira (282 entradas listadas). A recomendação da
   rodada 33 (tirar da branch, histórico intacto) não foi executada por ninguém — e não compete à pesquisa
   executá-la.
2. **O padrão de saída já existe na casa, e veio do produto.** Na branch do Desktop, a fixture `.vrm` de
   terceiros entrou **acompanhada de `robo-pendulo.LICENSE` com o MIT escrito ao lado** e da regra de que a
   variante animada só nasce na pasta de evidências. Isso é exatamente o `CREDITS.md`-por-arquivo que a
   rodada 33 pediu para o `3d-create`, resolvido por outro produto, sem comissão nenhuma. Proposta
   concreta (pesquisa, não decisão): o `governance/LICENSE-AND-PROVENANCE-POLICY.md` adotar **arquivo de
   licença ao lado do artefato** como forma canônica — com o precedente citado e datado.
3. Contraste medido: **12 dos 14 repositórios próprios seguem sem `LICENSE`** (§6 item 7 da rodada 33); o
   Desktop já pratica por artefato o que falta por repositório.

## 7. Números desta rodada

| Métrica | Valor | Método |
|---|---|---|
| Ponteiros conferidos | **35** | head a head contra `internal-repos-2026-11-28.tsv` |
| Movimentaram / sumiram / novos | **3 / 0 / 0** | `branches?per_page=100` |
| Árvores recontadas | **6** (810 · 242 · 242 · 199 · 199 · 282 entradas) | `git/trees?recursive=1`, `truncated=false` nas 6 |
| `compare` executados | **4** | Studio `main`/`feat`, Studio intervalo do merge, Desktop branch |
| Arquivos lidos no topo | **5** | `contents` + `base64 -d`: relatório do Stage (90 linhas), `robo-pendulo.LICENSE` (1.172 B), `verify_forge_v1_electron.cjs`, `check-native-avatar-rig.mjs` (27.901 B), `INDICE.md` do ComfyUI (releitura) |
| Linhas de acompanhamento | **47 × 12** | `internal-recovery-tracking-2026-11-29.tsv` |
| Estados de decisão | aguardando **32** · não acompanhável **7** · aberta (risco) **3** · já incorporado **2** · em decisão **1** · decidida/curso **2** | coluna `decisao_adocao` |
| Acessos pedidos | **0** | `Lia-Forge` re-medido como 403; nada privado foi solicitado |
| Ensaios executados | **0** | o log da casa continua em 56 linhas / 36 `object_id` |
| Produtos alterados | **0** | nenhum arquivo de produto foi tocado |

## 8. Limites e a fila que sai daqui

1. **Acompanhamento é estrutural, não de resultado.** Os três ponteiros que se mexeram são *evidência de
   atividade*, não de aceitação: o merge do Studio não mediu runtime, e o gate do Desktop está em branch com
   relatório próprio. Nada virou `PASS` nesta base.
2. **O que a issue alega em números segue `REPORTED`** — inclusive os −93,3%/−71,0% e os 520 runs. A régua
   de execução é a mesma de sempre (`governance/EVIDENCE-STANDARDS.md`).
3. **A fila operacional encolheu de 5 para 4 perguntas**: `Lia-Studio` respondeu sozinho. Restam
   `Lia-AgentHub` (PR #1 e #2 abertos), `Lia-Project@codex/forge-humanoid-stage`,
   `@codex/desktop-home-v2-r04` (parado em `77ff5885d5`) e `LiaVoiceStudio@arena/e6163ffc`.
4. **Próxima rodada proposta (35)**: reexecutar a régua de 5 estados só para as **18** linhas P0/P1 (P0 2 + P1 16, contadas na matriz)
   (`data/inventory/` + `compare` dos 4 produtos), que é o conjunto que pode mudar de estado em dias; e
   abrir a pergunta de política do item §6.2 (arquivo de licença ao lado do artefato) em `governance/` —
   uma linha, com o precedente do Desktop citado.

Proposta de propagação desta rodada (feita na mesma passada, registrada em §9 abaixo).

## 9. Propagação executada

| Arquivo | Mudança |
|---|---|
| `data/inventory/internal-repoint-2026-11-29.tsv` | novo — 35 × 6, conferência de ponteiros |
| `data/inventory/internal-recovery-tracking-2026-11-29.tsv` | novo — 47 × 12, régua de 5 estados |
| `audits/INTERNAL-RECOVERY-2026-11-28.md` | nada alterado no conteúdo medido: a §9 dele pedia exatamente esta conferência, e o apontador para este digest foi acrescentado na seção de continuidade |
| `projects/lia-forge/INDEX.md` · `lia-agent-hub` · `lia-studio` · `lia-project` · `lia-model-lab` · `lia-design-foundation` | § final de handoff com a linha do produto na régua (o que a pesquisa entrega, o que está em decisão, o que já mudou) |
| `RESEARCH-INDEX.md` | §6 com +4 linhas (fechamento do `S-C1`, `E-7` como PR aberto, P0 ainda aberto, quarentena do HairDeck) |
| `RESEARCH-BACKLOG.md` | §5 com os itens **26–30** (as 4 decisões restantes, o protocolo de 4 casos de aviso perdido, os 6 defeitos como gates, a política de licença ao lado do artefato, a reexecução da régua para as 18 linhas P0/P1) |
| `RESEARCH-CHANGELOG.md` | entrada `CONSOLIDATE` desta rodada no topo |
| `audits/README.md` · `README.md` | linha da rodada + contagem de `.md` |

Nenhum arquivo de produto foi tocado. Nenhum material restrito foi pedido ou aberto.

---

## 10. Releitura pela diretriz de consolidação funcional (`DR-0024`, 2026-11-29)

O proprietário enviou uma diretriz transversal depois da publicação: a recuperação **não** pode resultar em
criação indiscriminada de módulos, apps, serviços ou UIs independentes, porque a separação histórica dos
repositórios não é arquitetura. Esta seção é o efeito dela sobre o que já foi entregue — registro, não nova
auditoria: nada foi re-medido aqui além de uma conferência de existência (§10.3).

### 10.1 O que a diretriz confirma no trabalho já publicado (medido, não opinado)

| Checagem | Resultado |
|---|---|
| Linhas das 47 que recomendam módulo novo | **0.** `classificacao`: Candidato à reutilização 25 · Candidato à adaptação 10 · Pendente de validação 4 · Referência técnica 3 · Já incorporado 2 · Bloqueado 2 · Obsoleto 1. Verbo de `estrategia`: `reutilizar` 35 · `adaptar` 5 · `não reutilizar` 3 · `recuperar` 1 · `já incorporado` 1 · `consolidar em um` 1 · `atualizar` 1 |
| Onde a palavra «criar» aparece na matriz | Em **3** células, todas negando: `E-E3` «sem criar estrutura nova» · `E-E5` «não criar o sexto» · `E-E9` «não criar o terceiro» |
| Pergunta do princípio de adoção que resolve cada linha | **1 (já existe) → 8 · 2 (evoluir) → 15 · 3 (compartilhar) → 14 · 4 (adaptador) → 7 · fora do filtro (risco/passivo) → 3 · 5 (módulo independente) → 0** |
| Linhas reconhecidas como transversais (uma implementação, N consumidores) | **26** das 47 — exatamente as capacidades que a diretriz manda não duplicar: animação, spritesheet, texturização, exportação, proveniência, licenciamento, validação |
| Handoffs por **repositório de origem** | **nenhum**: os 44 handoffs são por **produto destino** — o inventário nunca tratou repo como fronteira arquitetural |
| Recomendações retiradas ou rebaixadas pela diretriz | **0** · Nenhuma linha da matriz mudou de prioridade por causa dela |
| Fragmentação que a própria base já denunciava | `E-E5`: o `project_cli.py` existe em **5 tamanhos** (69.003 · 67.982 · 64.159 · 63.959 · 63.586 B) e `DevKit.bat` é idêntico em 4 dos 5 — a recomendação é **nomear uma canônica**, não escrever a sexta |

### 10.2 Famílias funcionais — o mapa novo, e onde ele deixa buraco

`data/inventory/internal-consolidation-map-2026-11-29.tsv` (47 × 12) relê cada linha por **família**, **classe da
origem**, **alvo existente no produto** e **veredito anti-fragmentação**. Distribuição medida:

| Família | Linhas | Leitura |
|---|---|---|
| Infraestrutura transversal de produção | **26** | metade da recuperação inteira é infraestrutura compartilhada: proveniência, licenciamento, validação, catálogo, receitas, histórico, sync, instalação, exportação |
| Produção 3D | **5** | `F-A1` `F-A4` `F-A7` `F-A10` `F-A16` — motor de agente no Blender, cabelo, geometria procedural, projeção multiview, probe de geometria |
| Animação e movimento | **4** | `F-A3` `S-C1` `F-A13` `D-D5` — rig, contrato de animação, text-to-motion, QA de avatar: **quatro consumidores, um vocabulário** |
| Produção 2D | **4** | `F-A5` `F-A9` `S-C2` `F-A15` — spritesheet, máscaras/estilo, geração procedural, contrato de saída |
| Voz e áudio | **2** | `D-D2` `D-D4` — família própria do Desktop/Model Lab, não do Forge |
| Acervo (pesquisa · decisão · marca TEMP) | **3** | `S-C5` `E-E3` `E-E10` — documentação que se lê e se cita, não se reimplanta |
| Fora das famílias (risco/passivo) | **3** | `R-1` `R-2` `R-3` — saneamento e licença, não capacidade |
| **Efeitos visuais** | **0** | a família existe na taxonomia do dono e **não tem candidato recuperado**. Registrar vazio é a resposta correta; criar módulo para preencher taxonomia é exatamente o que a diretriz veda |

Por frente de produto (destino, contando multi-destino): `F-A*` 18 = Infra 8 · 3D 5 · 2D 3 · animação 2 —
com o Forge aparecendo em **23** linhas, das quais **17** transversais. Studio 16 (12 transversais) ·
Desktop 18 (7) · Agent Hub 10 (4) · Model Lab 3 (0).

### 10.3 Classificação dos repositórios — e um número que a diretriz fez mexer

| Classe | Repositórios da casa (medidos em 2026-11-28/29) |
|---|---|
| Produto do ecossistema Lia | `Lia-Studio` · `Lia-AgentHub` · `Lia-Project` (Desktop) · `Lia-Forge` (403) |
| Projeto de jogo | `maidcafe` · `waifus` · **`ProjectRacers`** (os três ilegíveis nesta sessão) · `SilksongREA`, usado como kit de clean room — classe a confirmar |
| Ferramenta experimental | `3d-create` (10 linhas, com acervo de terceiros versionado) · `3d-sprite` (5) |
| Pipeline | `ChibiCreate` (7) · `ComfyUI_Colab` (4) |
| Biblioteca / acervo | `animations-free` (1) · `BloomStudios-Branding-Review-TEMP` (1, TEMP) |
| Laboratório | `LiaVoiceStudio` (2) |
| Infraestrutura experimental | `Lia-Go` (2) — classe a confirmar com o dono |
| Ambiente de validação | `Lia-VRM-Tests` (1; `main` = 1 arquivo / 15 B) |
| Acervo de pesquisa | `Lia-Research` (esta base) |

**Aferição nova (2026-11-29).** Testando só a existência, sem ler conteúdo algum: **403**
(`Resource not accessible by integration` = existe e é privado) em `ProjectRacers`, `projectracers`, `Waifus`,
`waifus` e `maidcafe`; **404** (não existe para este token) em `project-racers`, `Project-Racers`,
`MaidCat-Cafe`, `MaidCat-Cafe-Game` e `Project-Racers-Game`. As grafias oficiais dos três jogos são, portanto,
`ProjectRacers`, `waifus` e `maidcafe` — e o quadro
de repositórios **não legíveis** da rodada 33, que era **6**, passa a **7**, com `ProjectRacers` entrando como o
terceiro jogo. Nada de conteúdo foi lido — é conferência de existência de ponteiro, o único tipo de medição
que a fronteira de privacidade permite aqui, e o `404` de `MaidCat-Cafe` serve exatamente para não publicar
uma grafia errada como se fosse um repositório novo.

### 10.4 Regra sobre os jogos, escrita onde ela pega

`MaidCat Café`, `Waifus` e `ProjectRacers`: **não viram módulo** do Forge, do Studio nem do Hub. Podem (a)
**consumir** os produtos Lia e (b) servir de **ambiente real de validação** — que é, aliás, a coisa que mais
falta nesta base: `data/testing/test-log.tsv` tem 56 registros e **0** primeiro-party, e a régua inteira está
presa em `validação real = nenhuma`. Ferramenta genérica nascida dentro de um jogo entra na fila de reuso
**isolada** do jogo: sem regra de gameplay, sem identidade artística, sem componente específico do título —
aí o princípio de adoção comum se aplica, pergunta 1 a 5.

### 10.5 O que a diretriz alterou nesta base, e o que não alterou

| Alterado | Não alterado |
|---|---|
| `MISSION.md` → v2.1 com o §4.1 (as 5 perguntas, as famílias, a classificação, os jogos) | A matriz 47 × 17 — nenhuma linha rebaixada, nenhuma prioridade trocada |
| `governance/RESEARCH-GOVERNANCE.md` → §6.1 (anti-fragmentação) + 2 proibições absolutas em §7 | A régua de 5 estados (47 × 12) — o que se mediu em 2026-11-29 continua válido |
| `decisions/ACCEPTED/DR-0024-…` (a diretriz registrada) + índice de `decisions/` | As 6 oportunidades complementares do §5 — todas já passavam no filtro (pergunta 1–4, nenhuma 5) |
| `data/inventory/internal-consolidation-map-2026-11-29.tsv` (47 × 12) | Os 4 handoffs de branch e os 2 P0 — continuam na fila do dono |
| `RESEARCH-BACKLOG.md` §5 itens **31–35** · `RESEARCH-INDEX.md` §6 · linhas de guarda nos 6 índices de produto | Nenhum arquivo de produto, nenhum repositório de terceiros, nenhum acesso privado |

## 11. Referência consolidada para consumo pelo Codex Principal (revisão de 2026-11-29)

Esta seção existe para que **uma** leitura basta a quem vai agir sobre a contribuição da rodada 06. Não é nova camada:
são ponteiros para documentos que já estavam na base, com os números já medidos aqui — nada precisa ser recontado por
quem consome, e nada aqui decide adoção.

**O que foi integrado e de onde veio.** A contribuição `BloomRX/Lia-Research` · branch `research/r06-3d-create-catalog`
· head **`182d5a8991e17442736ae9553d0125505e063c24`** (2 commits, 38 arquivos, +2.334/−6), partindo da ponta publicada
**`9961935b3231bb5f8d558358cbecf7af4606205f`** e entrando por fast-forward, com `DR-0024` já contida nela. A fonte
técnica dos 22 dossiês é `BloomRX/3d-create @ 9e4bc91f7115abb5137682e5814c170dd2f670ba`.

**O que ler, em que ordem.**

| # | Arquivo | O que entrega |
|---|---|---|
| 1 | `cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md` (`LR-LIC-007`) | §2 = tabela A–H das 22 ferramentas, agora com as 10 colunas preenchidas a partir do §8/§9 de cada dossiê; §7 = o que esta revisão conferiu na fonte e o que ficou `REPORTED` |
| 2 | `repositories/<slug>/REPORT.md` (22 fichas, `LR-FORGE-026`…`047`) | A evidência por trás de cada célula: §7 direitos, §8 vias, §9 alternativa e limites, §10 evidências com permalink por SHA |
| 3 | `cross-project/character-creation/FORGE-FUNCTIONAL-CONSOLIDATION.md` (`LR-FORGE-048`) | Matriz por capacidade (14 capacidades) com o que o produto já tem, o que recuperar/corrigir/evoluir e o gate; §3-bis = escopo medido da origem |
| 4 | `cross-project/character-creation/MODEL-PROBE-QA.md` (`LR-FORGE-049`) | Os 6 defeitos reproduzidos do inspetor histórico, o fallback de shape key e o protocolo de 3 comandos; §1-bis = conferência campo a campo dos 5 JSON |
| 5 | `data/inventory/license-matrix.tsv` | 83 linhas × 15 colunas; as 22 novas com `usar_como` = “adaptador opcional / pesquisa, conforme dossiê” |
| 6 | `data/testing/test-log.tsv` · `data/testing/r06-3d-create/` | 58 linhas · 37 objetos; as duas linhas de `LR-FORGE-049` e os quatro arquivos de fixture/oráculo |

**Como ler as quatro camadas sem confundi-las** (é a distinção que a revisão preservou): *recomendação* = via A–H do
item 1 e o campo `Recomendação` de cada ficha; *direitos verificados* = §7 da ficha, com `CONFIRMED` apenas para texto
oficial recuperado, `REPORTED` para uso histórico/compatibilidade declarada e `UNVERIFIED` para requisito pendente;
*homologação técnica* = o `Resultado de execução` (`STATIC_REVIEW_ONLY` nas 22) e o `test-log.tsv`, com Windows e
prova visual em `NOT RUN`; *decisão de adoção* = **inexistente** — o campo `Decisão de adoção` diz “— nenhuma
registrada” nas 22 fichas e nos dois documentos novos. Agir sobre a coluna A–H sem a camada de direitos é o erro que a
tabela existe para impedir.

**Números já medidos, para não recontar.** 22 ferramentas · 16 prioridades + 6 relacionadas · 11 com pacote `.zip` em
`plugins/` (109.897.978 B) · **5 só em documentação** (Braids Generator, Hair Card Studio, Goo Physics, Animation
Snapper Pro, MB UE5 Rig Creator Pro — sem pacote, portanto sem o que homologar dentro desta base) · tabela A–H:
`sim` em F nas 22, `sim` em C em 10, **`sim` zero em A e em B**, 11 escopos bloqueados em G, pendência nomeada em H
nas 22 · checkpoint de vídeo 371 concluídas / 464 pendentes / 1 em quarentena = 836 · portões: `validate.py`
**0 erros · 0 avisos · 8 notas**, `test_validate.py` **OK**, `build_catalog.py --check` **`catalog.tsv em dia (83)`**,
252 arquivos `.md`, 83 relatórios.

**O que a revisão deixou em aberto, de propósito** (fica com o dono, não com quem implementa): versão adquirida e
preço corrente por SKU; direitos de cada edição e dos arquivos não-código (presets, meshes, LUTs, texturas, vídeos de
demonstração); instalação real na máquina; homologação em Windows x64/Steam e em headless; aceite artístico. E duas
coisas que **não** são trabalho novo: as 5 ferramentas sem pacote entram na fila como documentação, e o
`versao: 2` do `plugins/asset_catalog.json` já é tratado pela `DR-0021 (proposto)` — não abrir frente para nenhuma.

**Limites de execução para quem consome isto.** Nada de novo módulo, app, serviço ou interface por coincidência de
nome com repositório antigo (`DR-0024` e governança §6.1); as 5 perguntas de `MISSION.md` §4.1 vêm antes; os jogos da
Bloom Studios são consumidores e ambientes de validação, não destinos de módulo. Esta base registra pesquisa: corrigir
produtos, habilitar add-on, distribuir pacote ou comprar licença não se fazem a partir daqui.
**Aditamento de 2026-12-03, sem mover nada do que está acima.** O pacote `LIA-RESEARCH-RETOMADA-ARENA` entrou sobre a
ponta `3b6880c15c85bb2a6be3851dc7d08b355e88e7cc` e acrescenta três leituras a quem vai agir:

| # | Arquivo | O que entrega |
|---|---|---|
| A | `cross-project/agents/AI-GAMEDEV-VIDEO-STUDY.md` (`LR-AGENT-020`) | exame integral de um vídeo público com mapa por capítulo, handoff por componente existente e a prova de planta 2D → colisores |
| B | `cross-project/character-creation/experiments/hair-anchors/` e `cross-project/forge-engine/experiments/views/` | os dois oráculos reproduzidos byte a byte nesta revisão: detecção de regressão de orientação de mechas e cobertura real de atlas com vistas reservadas |
| C | `data/testing/r08-work-resume/reproduction-2026-12-03.json` e `data/inventory/retomada-package-manifest-2026-12-03.tsv` | o que foi reexecutado, com quê, e o hash de cada arquivo recebido — para ninguém refazer verificação alheia |

Continua valendo o limite da seção: nada aqui decide adoção. Stack, bibliotecas, piloto e homologação Windows seguem
pendentes do proprietário (`DR-0025`) e os estados de implementação dentro dos produtos não são acompanháveis desta base.

### 11-bis. Aditamento de 2026-12-03 — PR #3 (Resource Catalog)

- **O que entrou:** método, schema v3, utilitário de consulta seletiva e reconciliação de identidades Fab
  (`catalog/RESOURCE-INVENTORY.md`, `catalog/resource-schema.sql`, `tools/resource_catalog.py`,
  `tools/test_resource_catalog.py`), com os 10 testes sintéticos reproduzidos nesta base e a peneira de exposição
  registrada no `data/testing/test-log.tsv`. O banco, as raízes, os relatórios e o mapa de projetos continuam fora.
- **O que o Research corrigiu ao consolidar:** três nomes de projeto e as tags que os descreviam saíram do código
  versionado para `LIA_RESOURCE_PROJECTS`; e o `check_orphans` do validador, que gerava órfão falso sob separador de
  Windows (a causa das cinco falhas legadas da suíte, preexistentes à contribuição), foi normalizado com teste portável.
- **O que continua com o dono:** a diretriz de consulta por projeto (fila #44), a homologação em Windows (#45), a
  decisão sobre o mapa de projetos (#47) e a autoria dos commits (#48). `DR-0024` e `DR-0025` não mudaram.

