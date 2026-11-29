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

A incorpora código à capacidade existente. B distribui no instalador. C instala separadamente pela origem oficial. D usa a instalação licenciada do comprador. E é somente pesquisa no escopo corrente. F indica alternativa aberta. G mostra o escopo bloqueado. H identifica evidência pendente. **cond** exige confirmação de edição, direitos e teste. “—” indica via sem recomendação para esse uso.

| ID | Ferramenta | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|---|
| LR-FORGE-026 | [SKkeeper](../../repositories/skkeeper/REPORT.md) | Shape keys nativas, Data Transfer e bake controlado |
| LR-FORGE-027 | [Wiggle Bones](../../repositories/wiggle-bones/REPORT.md) | Spring/constraints nativas ou Jiggle Physics |
| LR-FORGE-028 | [MMD Tools (mmd_tools)](../../repositories/mmd-tools/REPORT.md) | Blender e formatos GLB/VRM para entradas próprias |
| LR-FORGE-029 | [VRM Add-on for Blender](../../repositories/vrm-addon-blender/REPORT.md) | glTF nativo para GLB |  three-vrm para leitura/validação no runtime |
| LR-FORGE-030 | [SquishyFX](../../repositories/squishyfx/REPORT.md) | Soft Body/Cloth e deformação procedural no Blender |
| LR-FORGE-031 | [Voxel Heat Diffuse Skinning](../../repositories/voxel-heat-diffuse-skinning/REPORT.md) | Automatic Weights, Data Transfer + Corrective Smooth |
| LR-FORGE-032 | [RetopoFlow](../../repositories/retopoflow/REPORT.md) | Retopo nativa com snapping, BMesh/Shrinkwrap e release 3 GPL quando compatível |
| LR-FORGE-033 | [Stylized Asset Suite](../../repositories/stylized-asset-suite/REPORT.md) | Nodes toon, Grease Pencil, compositor e MToon |
| LR-FORGE-034 | [SUPERTABs](../../repositories/supertabs/REPORT.md) | Preferências e workspaces do Blender |
| LR-FORGE-035 | [Jiggle Maker](../../repositories/jiggle-maker/REPORT.md) | Jiggle Physics, Wiggle Bones e Cloth nativo |
| LR-FORGE-036 | [Braids Generator](../../repositories/braids-generator/REPORT.md) | Curvas + Geometry Nodes com receita própria |
| LR-FORGE-037 | [Hair Card Studio](../../repositories/hair-card-studio/REPORT.md) | Curvas + GN + atlas próprio |  HairDeck segue pesquisa com quarentena de vídeo |
| LR-FORGE-038 | [Goo Physics](../../repositories/goo-physics/REPORT.md) | Wiggle Bones / Jiggle Physics e spring bones VRM quando aplicável |
| LR-FORGE-039 | [Animation Snapper Pro](../../repositories/animation-snapper-pro/REPORT.md) | Constraints Child Of, Bake Action e offsets nativos |
| LR-FORGE-040 | [MB UE5 Rig Creator Pro](../../repositories/mb-ue5-rig-creator-pro/REPORT.md) | Rigify ou Bloom rig + perfis + ferramentas UE5 do comprador |
| LR-FORGE-041 | [Motion2MixamoRig](../../repositories/motion2mixamorig/REPORT.md) | Conversor/retarget de BVH próprio com movimentos autorizados |
| LR-FORGE-042 | [Wiggle 2 (original)](../../repositories/wiggle-2/REPORT.md) | Wiggle Bones ou Wiggle 2 RTX |
| LR-FORGE-043 | [Wiggle 2 RTX Edition](../../repositories/wiggle-2-rtx/REPORT.md) | Wiggle Bones e Jiggle Physics |
| LR-FORGE-044 | [Jiggle Physics](../../repositories/jiggle-physics/REPORT.md) | Blender nativo, Wiggle Bones |
| LR-FORGE-045 | [MPFB2 (MakeHuman Plugin for Blender)](../../repositories/mpfb/REPORT.md) | Base própria/Bloom e Vitruvian CC0 específico |
| LR-FORGE-046 | [CharMorph](../../repositories/charmorph/REPORT.md) | MPFB core CC0 ou base própria |
| LR-FORGE-047 | [Avatar Creator / AVC Wrap](../../repositories/avatar-creator-blender/REPORT.md) | Shrinkwrap, Data Transfer e base editável própria |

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

## 6. Gates em aberto

Conferir versão adquirida e composição por arquivo. Confirmar outputs e ativação conforme a edição. Homologar Windows x64 com perfis, Steam e máquina alvo. Validar UI, headless, acessos e CPU/GPU isoladamente. A leitura documental não prova instalação, desempenho ou direito sobre conteúdo produzido.
