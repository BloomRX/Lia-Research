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
