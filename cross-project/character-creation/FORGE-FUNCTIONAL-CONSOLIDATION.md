# Lia Forge · consolidação por capacidade de produção

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-048` |
| Data | 2026-11-29 |
| Estado | DOCUMENTED |
| Recomendação | ADAPT serviços e backends existentes |
| Decisão de adoção | — nenhuma registrada |

## 1. Arquitetura que absorve as capacidades

O parecer aplica a [DR-0024](../../decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md) e usa a [classificação existente](../../data/inventory/internal-consolidation-map-2026-11-29.tsv). A revisão do Forge confirmou os pontos de extensão para projeto, catálogo de capacidades, adaptadores, ferramentas externas, backend Blender, workflows e histórico, Asset Bank e validação de direitos. A proposta usa esse percurso. Uma mesma capacidade recebe opções de backend e produz um artefato com o mesmo contrato. O Studio permanece consumidor de pacotes produzidos pelo Forge. [Fronteira pública Forge–Studio](https://github.com/BloomRX/Lia-Studio/blob/main/docs/LIA-FORGE-NA-PIPELINE.md) · [Arquitetura de criação já pesquisada](CHARACTER-CREATION-ARCHITECTURE-RECOMMENDATIONS.md).

Produção 3D, produção 2D, animação e movimento, efeitos visuais e infraestrutura são formas de agrupar capacidades para o usuário. Texturização, spritesheets, exportação e animação atravessam essas áreas. Centralizar projetos, Asset Bank, catálogo, provedores, backends, workflows, receitas, histórico, proveniência, licenciamento, QA e exportação onde os contratos permitem. Antes de ampliar arquitetura, verificar a capacidade existente, seu ponto de extensão, se o uso cruza áreas e se um adaptador resolve. Modularidade interna preserva fronteira de backend sem multiplicar aplicativos, telas ou catálogos.

| Origem | Tipo | Reaproveitamento |
|---|---|---|
| 3d-create | Ferramenta experimental, receitas e adaptador Blender | Rig, peças, proporção e QA no fluxo de produção existente. |
| 3d-sprite | Renderer e ferramenta experimental | Backend de render/empacotamento de spritesheets com um contrato de frames, pivô e metadados. |
| ChibiCreate | Pipeline de produção 2D e laboratório | Máscaras, identidade e receitas dentro das operações de imagem. |
| animations-free | Conversores experimentais | Formatos e retarget na capacidade de movimento, com regressões R06. |
| ComfyUI_Colab | Pipeline, nó e infraestrutura de laboratório | Backends opcionais de processamento. TextureProjection tem licença MIT em escopo próprio. |
| Produtos Lia | Forge, Studio, Desktop e Agent Hub. Research é acervo e laboratório de avaliação. | Forge produz, Studio consome em jogos, Desktop consome ativos aprovados, Hub coordena execução autorizada. |
| Jogos da Bloom Studios | Projetos consumidores e ambientes de validação real | Investigar ferramentas genéricas isoladamente. Gameplay, arte e identidade pertencem ao jogo. |

## 2. Matriz para decisão humana

As fichas canônicas detalham A–H, versão histórica e atual, distribuição, dependências e preços. A matriz distingue código observado de validação. [Direitos por ferramenta](../licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

| Capacidade e o que queremos produzir | Bloom Agent implementa no commit fixado | Nativo e ferramentas existentes | Direitos e recomendação |
|---|---|---|---|
| **Modelagem** · corpo e peças editáveis | Primitivas, câmera, proporções, corpo de banco ou manequim e separação por ilhas. Fitting 3DMM é plano. | Blender: malha, curvas, BMesh, remesh e Shrinkwrap. MPFB core CC0, CharMorph/Vitruvian CC0, Avatar Creator/AVC Wrap. | **Recuperar** lógica de corpo/peças e **evoluir** sockets. Usar nativo para geometria própria, biblioteca quando uma base autorizada ajudar e AVC adquirido para wrap se superar a receita nativa. Bases MB-Lab, Genesis e MetaHuman têm termos próprios. |
| **Retopologia** · loops úteis à deformação | Operações de adaptação e malha. Retopologia dedicada sem prova de implementação. | Edição, snapping, Shrinkwrap e QuadriFlow. RetopoFlow 3.4.10 público e série 4 por compra oficial. | **Evoluir** QA de loops, densidade e deformação. Usar RetopoFlow para trabalho manual. Usar código próprio para automação e gates. GPL do código e direitos de não código verificados separadamente. |
| **UV** · ilhas com margem, cobertura e lado | Smart UV no uv_and_bake. | Seam unwrap, Smart UV, pack islands e bake. Braids Generator inclui UV em versões descritas. | **Recuperar** a etapa nativa e **evoluir** validação própria de overlap/margem/lateralidade. Usar Braids adquirido para tranças quando necessário. Setup comercial tem licença independente. |
| **Texturização e materiais** · atlas e materiais iguais à identidade autorizada | Shader anime regional, rampas, outline e bake difuso. SDF avançado segue em estudo. | Texture Paint, shader nodes e bake. ChibiCreate para máscara, nó TextureProjection para atlas, Stylized Asset Suite para trabalho licenciado. | **Evoluir** máscaras/vistas e material exportável. Usar projeção existente se passar vista reservada. Criar receitas próprias de toon/SDF. Licenças de LUT, brushes, presets, imagens e modelos precisam de confirmação. |
| **Rigging** · esqueleto de deformação e rig de controle | Armadura canônica de 56 ossos, vínculo e remapeamento de nomes. Naming não prova compatibilidade de consumidor. | Armature, IK, Rigify, drivers e shape keys. MB UE5 Rig Creator Pro e MPFB. | **Recuperar** convenção se alinhada ao contrato existente. **Corrigir** equivalência de bind e perfis. Usar Rigify sem reimplementar autoria de rig. MB UE5 adquirido e testado no consumidor, com termos próprios de templates. |
| **Skinning** · todo vértice deformável com peso e deformação aceitável | Automatic Weights ao criar rig e vincular peças. A prova R06 usou pesos sintéticos conhecidos. | Automatic Weights, Normalize All, pintura, Data Transfer e Corrective Smooth. Voxel Heat. | **Corrigir** QA por vértice, **evoluir** comparação de deformação nativa. Usar Voxel Heat instalado pelo usuário só se beneficiar malhas difíceis. Código GPL, executável não GPL, pacote completo sem rota de bundle confirmada. |
| **Cabelos** · curvas/cartas editáveis e animáveis | Separação de peça, importação e caminho de coleta de HairDeck. Morph de penteados é hipótese. | Curvas/GN, armatura/morph e SpringBone no destino. Braids, Hair Card Studio e HairDeck. | **Evoluir** receita própria de curvas e teste de lado. Usar Braids ou Hair Card Studio adquirido se reduzir trabalho e direitos da saída estiverem verificados. HairDeck e pesos têm gates separados e transcrição em quarentena. |
| **Roupas** · peças ajustadas, com pesos, UV e materiais | Adapt_asset importa, ajusta ao corpo e prepara peça/rig. Contatos e camadas precisam de teste. | Shrinkwrap, Surface Deform, Data Transfer e Cloth. Quaternius e MPFB core por item, roupa adquirida e Avatar Creator. | **Recuperar** encaixe com entradas próprias ou licenciadas. **Evoluir** QA de penetração e prova de origem. Usar soluções existentes para vestir e bake. Criar regras de aceite do Forge para casos específicos. |
| **Física** · movimento secundário com bake reprodutível | Receitas de molas, corrective shapes e GN. A ação idle é separada da física. | Cloth, Soft Body, constraints e cache. Wiggle Bones, RTX, Jiggle Physics, SquishyFX, Jiggle Maker e Goo Physics. | **Substituir** o Wiggle 2 legado quando incompatível. **Evoluir** processamento de bake no backend existente. Usar extensão aberta ou paga GPL identificada onde tiver melhor resultado. Presets/meshes e versão continuam em revisão. |
| **Animação** · ações, expressões, variantes e sprites | Idle com 96 frames a 30 FPS. Expressões e motion mais abrangentes têm metas históricas. | Actions/NLA, F-Curves, constraints, Bake Action, Grease Pencil. Animation Snapper Pro e SpriteForge. | **Evoluir** o pipeline de animação. Usar Snapper adquirido como etapa de UI com Action entregável. Usar renderer de sprites existente. Origem do rig, movimento e referências viajam com a saída. |
| **MoCap** · curvas esqueléticas de fonte autorizada | Nenhum extrator de vídeo homologado no Bloom. Motion2MixamoRig aparece como ferramenta separada. | Blender recebe e edita clips. Motion2MixamoRig e prompt2rig têm modelos restritos. | **Descartar** a rota comercial completa nas condições atuais. **Evoluir** ingestão própria por arquivo e consentimento. Usar provedor só com direitos sobre cada peso e suporte comprovado. Release Motion2MixamoRig analisada oferece binário macOS Apple Silicon. |
| **Retargeting** · clipe equivalente em rigs distintos | Remapeamento por perfil, sem prova de retarget por base, pose e escala. | Blender constraints/bake, Mixamo e AccuRIG/UE5 por termos, roteiro R06 com BVH independente e VRMA. | **Corrigir** ordem, unidade, eixos e ancestrais no caminho legado. **Evoluir** o contrato corrente de retarget. Usar ferramenta externa se resolver um perfil; preferir validar root, quaternions e deformação internamente. |
| **Exportação** · pacote correto e verificável | .blend, GLB, FBX e tentativa VRM com GLB alternativo acompanhado de aviso. | glTF e FBX nativos, VRM Add-on, Validator, ufbx, three-vrm. | **Recuperar** capacidades já existentes e **corrigir** status de resultado alternativo. Usar plugins de formato onde úteis. VRM Add-on MIT/GPL documentado, distribuição condicionada à BOM. Conservar licença do asset e metadados VRM. |
| **Validação** · relatório reprodutível e critérios por consumidor | Probe, contagens de cena, prévias. Há limites e erros medidos no probe. | Blender Python/Depsgraph, triangulação, validadores de formatos e consumidores. | **Recuperar e corrigir** o inspetor dentro do QA. Desenvolver invariantes, usar parsers e engines existentes. Separar arte tecnicamente apta do aceite humano de silhueta, expressão, materiais e movimento. |

[Handlers implementados](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/agent/bloom_agent/tools/handlers.py) · [Receitas](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/docs/ANIME_RECIPES.md).

## 3. Descoberta e integração opcional

1. Descobrir ID, versão, origem autorizada e arquitetura local, incluindo Blender Steam. Registrar instalado, habilitado, compatível, autorizado e homologado separadamente. Ler metadados sem ativar addon.
2. Reusar o dispatcher e os limites do workflow por operação. Headless só para operadores pinados e com teste. Operação modal entra como passo assistido por usuário e devolve o artefato com recibo.
3. Checar licença por componente e saída, perfil local/remoto, direitos das dependências, orçamento e parâmetros antes de executar. Configurar explicitamente destino, envio, retenção e consentimento quando houver operação remota.
4. Usar processo isolado, autoexec desligado, allowlist de bytes e formatos, limites e logs íntegros. Compra, login e ativação ocorrem pelo fluxo oficial. Recusa ou incompatibilidade gera aviso auditável e opção nativa, quando houver.
5. Reusar proveniência, QA, gestão de projetos e exportação do Forge. O instalador verifica BOM com cada arquivo, texto, NOTICE e fonte exigida. Ferramentas detectáveis não se tornam componentes do instalador ao serem listadas.

[Blender Python API](https://docs.blender.org/api/current/) · [Blender Extensions CLI](https://docs.blender.org/manual/en/latest/advanced/extensions/command_line_arguments.html) · [Proveniência](../licensing/ASSET-PROVENANCE-REGISTRY.md).

## 3-bis. Escopo medido da fonte fixada

Para que a tabela A–H de direitos seja lida sem suposição: na árvore `9e4bc91f71` de `BloomRX/3d-create`
(`git/trees/<sha>?recursive=1`, 282 entradas, `truncated: false`) há **11 arquivos `.zip` em `plugins/`**
— SKkeeper 1.8.2, wiggle_bones 1.1.2, mmd_tools 4.5.14, VRM Add-on 4.10.2, SquishyFX 3.3.0, Voxel Heat 3.5.3,
Retopoflow 4.0.2, SUPERTABs 1.3.0, Stylized Asset Suite 4.0 Pro, jigglemaker 2.2.2 e Motion2MixamoRig v0.1.8,
109.897.978 B no total. **Não há** zip de Braids Generator, Hair Card Studio, Goo Physics, Animation Snapper Pro
nem MB UE5 Rig Creator Pro — a presença desses nomes nos `plugins/README.md` e `asset_catalog.json` é, literalmente,
nome em catálogo, não pacote no repositório. `plugins/asset_catalog.json` (4.244 B) declara `versao: 2` com 12
entradas de `assets`. Nada disso é novo nesta rodada — é a contagem da recuperação das rodadas 31–34
(`data/inventory/internal-components-2026-11-28.tsv` e `audits/RECOVERY-FOLLOWUP-2026-11-29.md` §2/§8, linha `R-2`),
registrada aqui para o leitor desta tabela não precisar procurá-la. Consequência prática: as cinco ferramentas sem
pacote não têm o que homologar dentro deste repositório, e o `schemaVersion` 2 do catálogo de assets é exatamente o
assunto da proposta `DR-0021 (proposto)` — não é pauta nova, não abre frente nova.

## 4. Evidência e recomendação para decisão

| Nível | Escopo |
|---|---|
| Técnica estudada | Toon por normais/rampa, SDF, outlines, overlays, cabelo em curvas/cartas, corrective shapes, peça modular e rig de controle. |
| Funcionalidade planejada | Fitting 3DMM, morph completo de penteado, geração avançada por peça e conformidade ampla de consumidores. |
| Implementação observada | Corpo e manequim, adaptação, UV/shader/bake, rig e aliases, ação idle, tentativa de exportação, encaminhamento de jobs e probe. |
| Testado | R06 integrou rig, atlas, movimento e SpriteForge em peça sintética. Nesta frente, o probe histórico e o bake nativo foram executados sobre fixtures mínimas no Blender 4.3.2. |
| Tecnicamente válido | R06 confirma invariantes nos arquivos e runtimes testados. O bake preservou topologia e interpolação no caso ensaiado. O probe exibiu medidas incorretas ou incompletas que exigem correção. |
| Qualidade artística | A avaliação requer revisão humana em referência e uso reais. A validade estrutural e as demonstrações da R06 não estabelecem aceite artístico. |

**Primeiro corrigir e recuperar QA.** Depois, homologar no Windows os gates do nativo, as rotas de formatos e add-ons abertos candidatos. Habilitar ferramentas adquiridas conforme lacunas concretas e termos. Projetos de jogos podem validar o fluxo como consumidores. As decisões de adoção, distribuição e aceite artístico seguem para revisão humana. [QA do inspetor](MODEL-PROBE-QA.md).

## 5. Estados após a retomada do Work (2026-12-03)

Linhas da matriz de §2 que ganharam **evidência reproduzida** nesta data, com o estado de cada uma separado por
camada. Nada aqui altera `Recomendação` nem `Decisão de adoção` de linha alguma: evidência sintética não é
funcionalidade aprovada, e o estado de implementação dentro dos aplicativos **não é acompanhável desta base** (os
cinco repositórios de produto não são legíveis aqui — o que o pacote relata como implementado entra como `REPORTED`).

| Capacidade de §2 | O que a retomada acrescentou | Estado da evidência | O que continua aberto |
|---|---|---|---|
| **Cabelos** · curvas/cartas editáveis e animáveis | prova sintética de 24 âncoras sob duas tesselações (16 → 296 faces) com três métodos de correspondência; **a regressão de orientação das mechas é o caso que a prova detecta**: eixo derivado por aresta erra até 94,17°, o mesmo eixo pelo domínio paramétrico da carta erra 1,95° | `LOCAL_SMOKE_PASS` — reproduzida byte a byte nesta revisão em Python 3.11.2, 13/13 gates (`experiments/hair-anchors/CONSOLIDACAO.md`) (`cross-project/character-creation/experiments/hair-anchors/`) | retopologia com correspondência real; regressão de exportação no produto; rig de produção; Windows; aceite artístico |
| **UV** · ilhas com margem, cobertura e lado | máscara de observação do atlas: a média das 6 vistas "cobre" 12.000 texels, mas só 6.910 são observados; na vista reservada por baixo, 541 de 1.169 pixels sem observação | `LOCAL_SMOKE_PASS` — 8/8 artefatos com o mesmo SHA-256 (`cross-project/forge-engine/experiments/views/`) | mips, costuras, canais PBR, interpolação e render real |
| **Texturização e materiais** · atlas e camadas | camada sintética de 32 texels aplicada à parte: os outros 11.968 conservaram valor exato — isolamento de edição medido, não prometido | `LOCAL_SMOKE_PASS`, mesma prova | edição manual em GUI, oclusão no avatar real |
| **Animação** · variantes e sprites | alfa de borda: média RGBA direta dá erro composto de 27,98 a 28,25 nas 48 bordas parciais; integração em cor pré-multiplicada dá 0,19 a 0,21 | `LOCAL_SMOKE_PASS`, mesma prova; a **decodificação** pelo `Image` do Godot 4.7.2 segue `NOT_RUN` aqui (sem binário no sandbox) | importador de texturas do editor, GPU, Windows |
| **Validação** · relatório reprodutível e critérios por consumidor | prova de planta 2D → colisores: mesma BFS e mesma folga geométrica reproduzidas em Python fecham 3/3 fixtures **e** o log do fracasso inicial | `NOT_RUN` no runtime alegado (Godot ausente); conferência analítica `PASS` | executar no motor, importar, playtest, navmesh, rampas, movimento real |
| **Retargeting** e **MoCap** | nada nesta retomada toca as duas linhas | sem mudança | como em §2 |

**Leitura honesta do que "implementado no aplicativo" quer dizer aqui.** O pacote afirma que partes disso já rodam
nos produtos. Esta base não tem como confirmar nem desfazer essa afirmação: registra o método, os números e os gates
abertos, e mantém a coluna de decisão intacta. Quem age sobre o produto confirma no produto; a régua de
`data/inventory/internal-recovery-tracking-2026-11-29.tsv` não muda por evidência sintética.
