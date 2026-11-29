# Direitos de ferramentas e assets do 3d-create para o Lia Forge

| Campo | Valor |
|---|---|
| ID | `LR-LIC-007` |
| Categoria | licenciamento e integração por capacidade |
| Data | 2026-11-29 |
| Estado | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY para add-ons e assets de terceiros |
| Recomendação | ADAPT a descoberta e a política no fluxo atual |
| Decisão de adoção | — nenhuma registrada |
| Proveniência | BloomRX/3d-create @ `9e4bc91f7115abb5137682e5814c170dd2f670ba`, documentação e metadados de árvore |

## 1. Escopo e leitura da evidência

As 16 ferramentas solicitadas têm fichas canônicas, com seis registros adicionais. O commit documenta os 16 itens e a árvore aponta para 11 ZIPs em plugins. O nome ancora presença, sem evidência de instalação ou igualdade com a release do fornecedor. Braids Generator, Hair Card Studio, Goo Physics, Animation Snapper Pro e MB UE5 Rig Creator Pro aparecem em documentação, sem ZIP correspondente. Pacotes, pesos e assets ficaram fora da coleta. Valores em dólar são da consulta, sujeitos a promoção, região e assentos.

[Inventário](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Banco](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/assets/README.md) · [Fluxo Asset Bank](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/ASSET_BANK.md) · [Pipeline](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/docs/PIPELINE.md) · [Receitas anime](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/docs/ANIME_RECIPES.md) · [Fontes do banco](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/asset_catalog.json).

- **Venda e licença são dimensões independentes.** GPL admite comércio, modificação e redistribuição sob condições. Superhive distingue código de assets. O texto de RetopoFlow descreve tratamento separado de não código. Voxel Heat exclui o executável C++ da licença GPL do wrapper. Um instalador precisa de composição exata, licenças e fontes correspondentes quando aplicável. [Blender FAQ](https://www.blender.org/support/faq/) · [GPLv3](https://www.gnu.org/licenses/gpl-3.0.html) · [Superhive](https://support.superhivemarket.com/article/54-available-licensing-options).
- **Aquisição individual.** Forge pode detectar a instalação, encaminhar à loja oficial ou receber o artefato produzido pelo usuário no escopo de seu contrato. A ativação fica com usuário e fornecedor. Licença do programa, direitos dos dados de entrada, licenças transitivas e distribuição da saída são verificações próprias.
- **Processamento remoto.** Uma operação guarda destino, dados, retenção e autorização para upload quando houver. Rotas locais preservam a fronteira de rede. Downloads explícitos de dependências não concedem autorização para upload.
- **Código da casa.** O commit do 3d-create não traz licença de distribuição na raiz. As técnicas e a adequação funcional podem ser pesquisadas. Para transferir código próprio recuperado, registrar titularidade e autorização de reutilização/publicação para os arquivos escolhidos. Reutilizar uma técnica documentada não importa junto o código, as texturas, os shaders ou os modelos de referência.
- **Adoção.** As fichas alimentam [catálogo](../../catalog/README.md) e [matriz de licenças](../../data/inventory/license-matrix.tsv). Usam estados e recomendações separados da decisão. [Política](../../governance/LICENSE-AND-PROVENANCE-POLICY.md).

## 2. Vias A–H

A incorpora código à capacidade existente. B distribui no instalador. C instala separadamente pela origem oficial. D usa a instalação licenciada do comprador. E é somente pesquisa no escopo corrente. F indica alternativa aberta. G mostra o escopo bloqueado. H identifica evidência pendente. **cond** exige confirmação de edição, direitos e teste; “—” indica via sem indicação para esse uso. Cada célula abaixo reproduz o parecer registrado em §8 do dossiê ligado na coluna 2, com a alternativa de §9 anexada a F — a tabela não introduz juízo novo, e nenhum parecer aqui é decisão de adoção. A frase comum aos 22 dossiês («começar com trabalho local, entradas sintéticas e autorização de cada alvo; UI, suporte Windows x64 e desempenho não se deduzem do número da versão») vale para toda linha F e por isso aparece uma vez aqui, não repetida 22 vezes.

| ID | Ferramenta | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|---|
| LR-FORGE-026 | [SKkeeper](../../repositories/skkeeper/REPORT.md) | cond | cond | sim | — | — | sim — Shape keys nativas, Data Transfer e bake controlado | — | Windows e conjunto exato do release |
| LR-FORGE-027 | [Wiggle Bones](../../repositories/wiggle-bones/REPORT.md) | cond | cond | sim | — | — | sim — Spring/constraints nativas ou Jiggle Physics | — | bake headless e Windows |
| LR-FORGE-028 | [MMD Tools (mmd_tools)](../../repositories/mmd-tools/REPORT.md) | cond | cond | sim | — | — | sim — Blender e formatos GLB/VRM para entradas próprias | G para ativos sem direitos | regressão de importação PMX/VMD |
| LR-FORGE-029 | [VRM Add-on for Blender](../../repositories/vrm-addon-blender/REPORT.md) | cond | cond | sim | — | — | sim — glTF nativo para GLB; three-vrm para leitura/validação no runtime | — | bake Windows e BOM final |
| LR-FORGE-030 | [SquishyFX](../../repositories/squishyfx/REPORT.md) | H | H | cond | cond | — | sim — Soft Body/Cloth e deformação procedural no Blender | ZIP histórico sem prova | licença específica e componentes |
| LR-FORGE-031 | [Voxel Heat Diffuse Skinning](../../repositories/voxel-heat-diffuse-skinning/REPORT.md) | H | G | cond | cond | — | sim — Automatic Weights, Data Transfer + Corrective Smooth | utilitário no bundle sem licença expressa | EULA exata e teste CPU |
| LR-FORGE-032 | [RetopoFlow](../../repositories/retopoflow/REPORT.md) | H | H | sim | cond | — | sim — Retopo nativa com snapping, BMesh/Shrinkwrap e release 3 GPL quando compatível | ZIP pago e conteúdo não autorizado | release 4.x exata e BOM |
| LR-FORGE-033 | [Stylized Asset Suite](../../repositories/stylized-asset-suite/REPORT.md) | H | G | cond | cond | — | sim — Nodes toon, Grease Pencil, compositor e MToon | redistribuição sem autorização | termos 4.0 Pro e versão/preço corrente |
| LR-FORGE-034 | [SUPERTABs](../../repositories/supertabs/REPORT.md) | — | H | cond | cond | — | sim — Preferências e workspaces do Blender | — | termos 1.3.0 e versão atual |
| LR-FORGE-035 | [Jiggle Maker](../../repositories/jiggle-maker/REPORT.md) | H | H | cond | cond | — | sim — Jiggle Physics, Wiggle Bones e Cloth nativo | ZIP/presets sem prova | licença exata e bake exportável |
| LR-FORGE-036 | [Braids Generator](../../repositories/braids-generator/REPORT.md) | — | G | cond | cond | — | sim — Curvas + Geometry Nodes com receita própria | bundle do setup sem autorização | licença exata e geometria derivada |
| LR-FORGE-037 | [Hair Card Studio](../../repositories/hair-card-studio/REPORT.md) | H | H | cond | cond | — | sim — Curvas + GN + atlas próprio; HairDeck segue pesquisa com quarentena de vídeo | — | manifesto histórico, direitos de presets e teste AMD |
| LR-FORGE-038 | [Goo Physics](../../repositories/goo-physics/REPORT.md) | H | H | cond | cond | — | sim — Wiggle Bones / Jiggle Physics e spring bones VRM quando aplicável | — | versão exata e testes de bake |
| LR-FORGE-039 | [Animation Snapper Pro](../../repositories/animation-snapper-pro/REPORT.md) | H | H | cond | cond | — | sim — Constraints Child Of, Bake Action e offsets nativos | — | identificação da versão e API |
| LR-FORGE-040 | [MB UE5 Rig Creator Pro](../../repositories/mb-ue5-rig-creator-pro/REPORT.md) | — | G | cond | cond | — | sim — Rigify ou Bloom rig + perfis + ferramentas UE5 do comprador | pacote e templates sem autorização | contrato exato e compatibilidade |
| LR-FORGE-041 | [Motion2MixamoRig](../../repositories/motion2mixamorig/REPORT.md) | H | G | cond | H | sim | sim — Conversor/retarget de BVH próprio com movimentos autorizados | pipeline completo comercial e build Windows | perfis separados ou licenças comerciais dos pesos |
| LR-FORGE-042 | [Wiggle 2 (original)](../../repositories/wiggle-2/REPORT.md) | — | — | sim | — | sim | sim — Wiggle Bones ou Wiggle 2 RTX | — | compatibilidade atual |
| LR-FORGE-043 | [Wiggle 2 RTX Edition](../../repositories/wiggle-2-rtx/REPORT.md) | cond | cond | sim | — | — | sim — Wiggle Bones e Jiggle Physics | — | versão final e benchmark |
| LR-FORGE-044 | [Jiggle Physics](../../repositories/jiggle-physics/REPORT.md) | cond | cond | sim | — | — | sim — Blender nativo, Wiggle Bones | — | headless e escape de movimento |
| LR-FORGE-045 | [MPFB2 (MakeHuman Plugin for Blender)](../../repositories/mpfb/REPORT.md) | cond | cond | sim | — | — | sim — Base própria/Bloom e Vitruvian CC0 específico | — | direitos de packs externos e Windows |
| LR-FORGE-046 | [CharMorph](../../repositories/charmorph/REPORT.md) | cond | H | sim | — | — | sim — MPFB core CC0 ou base própria | uso de base com termos incompatíveis | licença/hash da base e ensaio |
| LR-FORGE-047 | [Avatar Creator / AVC Wrap](../../repositories/avatar-creator-blender/REPORT.md) | — | G | cond | cond | — | sim — Shrinkwrap, Data Transfer e base editável própria | empacotar cores e ativos sem autorização | SKU e termos da saída |

**Limites desta tabela.** Fontes: os dossiês ligados na coluna 2. Data da pesquisa: 2026-11-29. A checagem corrente cobre texto, árvore fixa e metadados de manifesto ou release; versão adquirida, preço atual, direitos de cada edição, instalação na máquina do dono e homologação em Windows continuam `REPORTED`. Nada aqui cria decisão de adoção, distribuição, ativação de componente nem aprovação de produto.

**Agregados medidos nas 22 linhas** (contagem no arquivo, por `cut -f` da tabela, não por memória): via A — `H` 9 · `cond` 8 · `—` 5; via B — `H` 8 · `cond` 7 · `G` 6 · `—` 1; via C — `cond` 12 · `sim` 10; via D — `cond` 12 · `—` 9 · `H` 1; via E — `—` 20 · `sim` 2; via F — `sim` 22 (as 22 alternativas registradas em §9 de cada dossiê, sem exceção); via G — `—` 11 · escopo bloqueado nomeado 11; via H — pendência nomeada em 22 de 22. **Nenhuma linha tem `sim` em A nem em B**, o que significa que nenhuma das 22 ferramentas recebeu parecer favorável a incorporar código ou distribuir no instalador no estado atual dos direitos; as portas abertas são a origem oficial (C), a instalação licenciada do comprador (D) e a alternativa aberta (F).
## 3. Assets, .blend e direitos

| Material identificado por metadados | Estudo | Modificação, uso comercial e redistribuição |
|---|---|---|
| Modelos próprios, receitas de peça, rigs e animações sintéticas | Candidato quando autoria e versões forem registradas | Titularidade e insumos autorizados. Registrar direitos por saída e aprovação de publicação. |
| Bases feminina e masculina do índice local, topologia e rig modular | Formato e tags documentados. Autoria/licença ausentes do índice | Direitos não verificados. Bloquear redistribuição até declaração de origem e termos. |
| Aplaybox Hsin/Wuthering Waves, Invisigal/Genesis, referência de artista e SquishBulge | Metadados históricos para técnica, topologia, rigs e métodos | Uso de arte, modelo, morph, roupa ou textura no produto sem autorização comprovada. |
| Shaders, LUT, SDF facial, mapas e presets | Analisar técnica e atribuir fonte pública | Mesmo referências descritas como genéricas precisam de termo. Preferir receitas e entradas próprias. |
| Roupas, cabelos, acessórios e packs comprados | Conforme SKU e titular | Royalty Free pode permitir uso comercial e modificação. Checar peça extraível, projeto-fonte, sublicença, assento e atribuição. |
| Modelos MMD, jogos, Arcana/Warudo e telas de demonstração | Referência de processos. HoYoLAB é pista histórica | Termos por modelo/publisher ainda não verificados. Itens ficam fora da distribuição até comprovação. |
| Mixamo, Rigify e animações | Verificar mapping com fixture autorizada | Mixamo permite categorias de uso em projetos segundo Adobe. FBX cru, biblioteca recuperável, rig e conteúdo de terceiros precisam de suas permissões. [Adobe](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html). |

O manifesto histórico traz 12 fontes e não fixa arquivos para aquisição automática. [Quaternius Fantasy](https://quaternius.com/packs/modularcharacteroutfitsfantasy.html), [Universal Base](https://quaternius.com/packs/universalbasecharacters.html), [Ultimate Modular Women](https://quaternius.com/packs/ultimatemodularwomen.html) e [Kenney](https://kenney.nl/support) oferecem candidatos por ficha. A variante Source segue a forma de aquisição do autor. O [kit de Sketchfab](https://sketchfab.com/3d-models/clothing-and-character-kit-10-cc0-7c733dceb2e04c4fb7e7dbd85316c1e7) se declara CC0. Busca por CC0, catálogos Meshy e [CGTrader](https://help.cgtrader.com/hc/en-us/articles/360015124437-Royalty-Free-License) exigem licença por item. A licença do set Creazilla citado ficou pendente. [VRoid Hub](https://vroid.pixiv.help/hc/en-us/articles/360011648594-Can-other-users-use-my-characters-without-permission) tem condições por personagem. [Meshy](https://www.meshy.ai/terms-of-use) declara CC BY 4.0 e crédito nas saídas do plano gratuito, conforme seus termos e direitos das entradas. MPFB tem código GPL e assets core CC0. Packs comunitários têm termos próprios.

Reusar [LR-LIC-004](ASSET-PROVENANCE-REGISTRY.md) e o manifesto do Forge. Complementar versão, autor, origem, termos, data, hash, atribuição, dependências, opção de licença, derivação e destino onde faltarem. Origem desconhecida pode ficar em quarentena no banco local. Sem direitos comprovados, bloquear os atos afetados no perfil de publicação. CC0 verificado dispensa crédito obrigatório. CC BY exige atribuição, indicação da licença e mudanças quando aplicável.

## 4. Histórico além das fichas

| Família | Outras ferramentas, modelos e pistas |
|---|---|
| Base, modelagem e retopo | Blender (curvas, metaballs, BMesh, Shrinkwrap e remesh), Rigify, Blender 3DMM e Bodiez (origem/versão em aberto), MPFB/CharMorph, Genesis 9/DAZ, UE5/MetaHuman. Registrar a edição e base exata antes de usar. [Rigify](https://extensions.blender.org/add-ons/rigify/) · [MetaHuman](https://www.metahuman.com/en-US/license). |
| Cabelo, materiais e peças | Geometry Nodes, MToon, LUT, SDF facial, Face SDF Generator/MeshBites (produto/licença em aberto), outlines, Braids, Hair Card Studio, HairDeck. Usar [LR-FORGE-021](../../repositories/hairdeck/REPORT.md) e manter a quarentena de transcrição. |
| Física e animação | Wiggle 2 e RTX, Wiggle Bones, Jiggle Physics, SquishyFX, Jiggle Maker, Goo Engine separado de Goo Physics, Onion Skinning 3D e BlendAuUn removidos ou sem pin, Grease Pencil, UniVRM spring bones, Unity, Warudo, FACS e AIRI/WYPL histórico. O nome de perfil local vrm2 não identifica uma especificação VRM 2.0. [VRM](https://github.com/vrm-c/vrm-specification). |
| Modelos e texturas | TRELLIS.2, Hunyuan3D/Hy3D, Tripo/Smart Mesh, ComfyUI, SDXL, IPAdapter, ZLUDA, Wan 2.x, Modddif. Separar código, checkpoint, termos e destino. TRELLIS.2 declara MIT no upstream. Hunyuan3D 2.1 publica requisitos de VRAM superiores a 8 GB. [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) · [Hunyuan3D](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) · [Modddif](https://docs.modddif.com/project/texture/). |
| Segmentação e edição | AssetHub Composer, PartLLM (Apache-2.0 no código, checkpoints e dependências por camada), Charakuru [LR-FORGE-020](../../repositories/charakuru/REPORT.md), Mixar (lead), EdenLive (DINOv3 e pesos em licença própria) e image-to-3dlab (NOTICE com stack mista). [PartLLM](https://github.com/czvvd/PartLLM) · [EdenLive NOTICE](https://github.com/VAST-AI-Research/EdenLive/blob/main/NOTICE) · [image-to-3dlab NOTICE](https://github.com/Bingeljell/image-to-3dlab/blob/main/NOTICE). |
| MoCap e retarget | Motion2MixamoRig, GVHMR, SMPL-X, MANO opcional, HMR2, RTMPose/ViTPose, YOLOv8, Mixamo, AccuRIG/ActorCore, prompt2rig, DirtyMoCap, Kimodo e ActionForge em triagem. DirtyMoCap oficial trata marcadores de captura. “Vídeo sujo” do histórico exige confirmação. prompt2rig separa o fluxo comercial e modelos restritos. [prompt2rig](https://github.com/blendi-remade/prompt2rig) · [DirtyMoCap](https://wanglongzju.github.io/DirtyMoCap-Project-Page/) · [AccuRIG](https://manual.reallusion.com/ActorCore-AccuRIG-1/Content/ENU/1.0/03-Introducing-the-User-Interface/System_Requirements.htm). |
| Infraestrutura | Gemini/AI Studio, Colab, ngrok, Drive, DevKit, Blender Steam, jobs, receipts e batch. Gemini 3D, Anthropic anim, GLOSS e PAMI são pistas sem versão e termos confirmados. [Colab](https://research.google.com/colaboratory/faq.html). |
| Bancos e proveniência | Quaternius, Kenney, Sketchfab, Creazilla, CGTrader, Meshy, VRoid Hub, BOOTH, lojas, ArtStation/Superhive, arquivos MMD e do portfólio de artistas. Ver §3. |

A tabela preserva as menções do histórico com escopo de triagem. Versões, licenças exatas, condições remotas e APIs ainda abertas dessas pistas exigem ficha conforme se tornem candidatas. Charakuru e HairDeck já têm ficha canônica e são referenciados no lugar.

## 5. Continuidade da Rodada 06

O checkpoint por vídeo fica em **371 concluídas e 464 pendentes**, com quatro pedidos de captura e HairDeck em quarentena. As leituras oficiais deste incremento não contam como revisões de transcrição. A prova adicional usa Blender 4.3.2 e uma shape key sintética. O [encaminhamento funcional](../character-creation/FORGE-FUNCTIONAL-CONSOLIDATION.md) leva a recuperação de avisos ao preflight de add-ons e reusa os gates de BVH, FBX, multiview e replay. O [registro da rodada](https://github.com/BloomRX/Lia-Research/issues/1) preserva os resultados anteriores.

Estas 22 vias são a camada **direitos verificados**. A arquitetura que cada via serviria está no mapa de capacidades
e nas decisões candidatas da trilha do motor — resumo em `../forge-engine/FORGE-ENGINE-DIGEST.md` (`LR-FORGE-051`),
direção registrada pelo dono na `DR-0025`, com stack, bibliotecas e piloto ainda pendentes. A rota aberta de skills
livres tem dossiê próprio em `../../repositories/open-3d-skills/REPORT.md` (`LR-FORGE-050`).

## 6. Gates em aberto

Conferir versão adquirida e composição por arquivo. Confirmar outputs e ativação conforme a edição. Homologar Windows x64 com perfis, Steam e máquina alvo. Validar UI, headless, acessos e CPU/GPU isoladamente. A leitura documental não prova instalação, desempenho ou direito sobre conteúdo produzido.

## 7. Conferência independente desta revisão (2026-11-29)

Nada aqui reabre a pesquisa: são os números que a própria rodapé do documento alega, re-medidos contra a
fonte fixada (`BloomRX/3d-create@9e4bc91f71`), por `gh api` de `git/trees/<sha>?recursive=1`
(**282 entradas, `truncated: false`**) e `contents` + base64 — sem clone, sem execução e sem acesso a nada
privado.

| Alegação da rodada 06 | Re-medido | Veredicto |
|---|---|---|
| 11 ZIPs em `plugins/` | 11 ZIPs, 109.897.978 B | **CONFERIDO** — bate com a contagem da rodada 33/34 (`R-2`), que corrigira o valor antigo (13 / 109.905.523 B) |
| as 16 prioridades, sendo 5 só em documentação | 11 ZIPs cobrem SKkeeper, Wiggle Bones, MMD Tools, VRM Add-on, SquishyFX, Voxel Heat, RetopoFlow, SUPERTABs, Stylized Asset Suite, Jiggle Maker e Motion2MixamoRig; busca por `braids`, `hair-card`/`haircard`, `goo`, `snapper` e `ue5` nos nomes dos ZIPs devolve **0** | **CONFERIDO** — exatamente as cinco nomeadas |
| o script de inspeção `model_probe.py` em `tools/` do repositório de origem (não deste catálogo), no blob `cee3ca3e1d…` | blob do arquivo na árvore = `cee3ca3e1d2aebc0983b719539e1201cfd10f868`, 5.359 B | **CONFERIDO** — e é o mesmo hash gravado em `data/testing/r06-3d-create/model-probe-result.json` |
| os cinco relatórios de inspeção preservados | `probes/model_probe_*.json` = **5** arquivos (75.092 · 68.843 · 71.865 · 34.770 · 6.553 B) | **CONFERIDO** |
| tabela de §1 de `MODEL-PROBE-QA.md` (malhas · armaduras por objeto · materiais, e `armaduras` global vazio nos cinco) | recontado campo a campo nos 5 JSON: 133/2/59 · 151/1/44 · 52/1/53 · 135/1/2 · 9/1/4, com `armaduras: []` nos **5** e 1–2 objetos `ARMATURE` nas listas | **CONFERIDO nos cinco** — os números batem 1 a 1, inclusive a anomalia que sustenta o pedido de correção |
| «manifesto histórico traz 12 fontes» | `plugins/asset_catalog.json` = 4.244 B, `versao: 2`, `assets` com **12** itens | **CONFERIDO** — e o `versao: 2` é exatamente o ponto que a proposta **`DR-0021 (proposto)`** (`schemaVersion: 3` de proveniência) endereça: não é assunto novo |
| checkpoint 371 concluídas · 464 pendentes · HairDeck em quarentena | 371 + 464 + 1 = **836** | **COERENTE** com o total registrado na Rodada 04 (345 + 490 + 1 = 836); a diferença é avanço de 26 IDs, não divergência de total |

**O que a conferência não cobre, e continua `REPORTED`:** versão adquirida e preço corrente por SKU, direitos
de cada edição, presença real de instalação na máquina do dono e qualquer homologação em Windows. O
`LOCAL_TESTS_FAIL` de `data/testing/test-log.tsv` é **resultado esperado** do confronto do script histórico
com o oráculo — é evidência de defeito reproduzido, não regressão da base: das 7 chaves medidas no oráculo,
**6** divergem do que o script reportou, e a sétima (`armatures_in_object_rows = 1`) é justamente a prova de
que a armadura existe nos objetos e falta no resumo.
