# Lia Forge Engine — mapa de capacidades e critérios de aceite

**Estado da entrega** — Requisitos candidatos, cenários de validação e condições de aceite. O ponto de partida é a base do Lia Research no checkpoint 50134d91c2b043465b19dd28c75e6e5004dfbe71. Este mapa amplia as 14 capacidades de produção da consolidação anterior. Ele mantém as fronteiras de produto e a organização por finalidade da DR-0024. [Consolidação funcional](https://github.com/BloomRX/Lia-Research/blob/50134d91c2b043465b19dd28c75e6e5004dfbe71/cross-project/character-creation/FORGE-FUNCTIONAL-CONSOLIDATION.md) · [DR-0024](https://github.com/BloomRX/Lia-Research/blob/50134d91c2b043465b19dd28c75e6e5004dfbe71/decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md).

As famílias ajudam a localizar requisitos. Uma operação pode atuar em várias famílias e recebe um contrato único de execução e evidência. **Primeira produção** significa necessário para o primeiro kit integrado — as 13 linhas marcadas na coluna **Horizonte** das seções 1 a 4. (O texto recebia essa definição “na seção 7”, que não existe neste documento: referência corrigida na integração, sem alterar critério, linha ou horizonte algum.) **Expansão** indica uma capacidade desejada com dependências de validação ou de engenharia. **Investigação** indica escopo ou viabilidade a testar. Os critérios a seguir são propostas verificáveis. Limiares de qualidade, latência e uso de memória recebem valores a partir das fixtures e do uso esperado de cada consumidor.

## 1. Contexto de produção e identidade

| Capacidade | Resultado esperado | Critério verificável | Horizonte |
| --- | --- | --- | --- |
| Brief, referências e ficha | Brief versionado com finalidade, consumidor, referências autorizadas, vistas, estilo, dimensões e requisitos de exportação | Reabrir uma versão anterior e recuperar as referências e restrições usadas no resultado. Referência removida, expirada ou sem direito de uso altera o estado da operação que a solicita. | Primeira produção |
| Direção visual e sonora | Paleta, tokens, materiais de referência, linguagem de formas e camadas sonoras de um projeto | Reutilizar um mesmo token em três documentos. Mudar um token na versão candidata e listar exatamente os derivados afetados. Comparar cor em espaço declarado, envelope e espectro sonoro. | Primeira produção |
| Variantes e identidade | Personagem, objeto ou efeito conserva uma identidade com derivados e combinações editáveis | Produzir duas variantes com diferença explícita e preservar os invariantes selecionados de silhueta, lateralidade e referência aprovada. Reverter a variante sem alterar a revisão-pai. | Primeira produção |
| Comparação de abordagens | Decisão de autoria sobre versões manual, procedural, programática, generativa ou híbrida | Apresentar lado a lado o mesmo brief, perfis de destino e vistas, com alterações editáveis e recibos de dados, tempo e custo. Registrar revisão escolhida e motivo. | Primeira produção |

## 2. Produção visual

### 2D, composição e tipografia

| Capacidade | Resultado esperado | Critério verificável | Horizonte |
| --- | --- | --- | --- |
| Ilustração e pintura raster | Documento com pinceladas, camadas, histórico e resolução de trabalho | Gravar e reabrir uma pintura com oito camadas identificáveis e repetir a exportação no mesmo runtime. Conservar pixels protegidos após operação limitada por máscara. | Expansão |
| Pincéis customizáveis e mesa digitalizadora | Presets versionados de traço, textura, pressão e inclinação | Registrar amostras de pressão e inclinação por dispositivo, reproduzir espaçamento de carimbo na mesma trajetória e medir latência input–preview sob carga. Alterar curva de pressão com histórico íntegro. | Expansão |
| Vetores, ícones e logos | Curvas editáveis, strokes, preenchimentos, formas compostas e fontes como dependências | Editar uma curva e preservar hierarquia, regra de preenchimento e continuidade do contorno. Exportar SVG e comparar rasterizações em duas escalas. | Primeira produção |
| Texto e tipografia | Identidade da fonte, shaping, substituição e conversão de texto em contornos | Alterar uma palavra em documento editável. Comparar ligaduras, diacríticos e múltiplas linhas. Reportar fallback. Comprovar direitos de fontes incorporadas ou de conversão em contornos. | Expansão |
| Composição de imagem | Pilha com camadas, máscaras, clipping, modos de blend, alfa e filtros reversíveis | Executar a mesma pilha na GUI e no headless. Comparar regiões dentro e fora da máscara e pares com alfa premultiplicado. Alterar uma camada preservando as fontes. | Primeira produção |
| Pixel art e tilesets | Paleta indexada, grade, padrões e metadados de tile | Renderizar a grade com sampler adequado, comprovar mapeamento à paleta e importar tiles com seus metadados de colisão em consumidor de teste. | Expansão |
| Sprites, atlas e flipbooks | Sequência de frames identificáveis, pivôs, origem, margens e animação | Extrair frames do atlas e verificar pixels, pivôs, margens, ordem e duração contra a sequência fonte para dois layouts. Medir bleed no sampler do consumidor. | Primeira produção |
| Personagem 2D animável | Camadas, partes, rig por malha ou deformações e expressões editáveis | Reabrir e reanimar pose de três partes com ordem de camadas preservada. Alterar uma expressão e verificar silhueta e limites de deformação nas poses de referência. | Expansão |

Pressão, inclinação e coalescimento têm referência normativa para GUI baseada em browser. A homologação de mesa gráfica depende do Windows, driver e periférico específicos. A exportação vetorial usa subconjunto SVG verificado. [Pointer Events](https://www.w3.org/TR/pointerevents/latest/) · [SVG 2](https://www.w3.org/TR/SVG2/).

### Geometria 3D, cenas e renderização

| Capacidade | Resultado esperado | Critério verificável | Horizonte |
| --- | --- | --- | --- |
| Modelagem e edição direta | Malha com partes identificáveis, primitivas, transformações, instâncias e edição de componente | Criar peça, editar face ou parâmetro e repetir undo/redo preservando IDs lógicos. Validar unidade, eixos, bounds, normais, volumes fechados declarados e orçamento no destino. | Primeira produção |
| Geometria procedural e ferramentas por código | Objetos, construções, cenários e acessórios que partem de parâmetros, seed, restrições e instâncias | Reproduzir o grafo com a mesma versão e seed. Alterar um parâmetro e verificar as partes afetadas. Cobrir booleana válida e degenerada no corpus e registrar remediação ou erro. | Primeira produção |
| Escultura, remesh e subdivisão | Superfície detalhada editável com níveis de detalhe de trabalho | Alterar uma região, comparar as superfícies, preservar máscaras, detectar buracos e medir mudança de silhueta e custo por nível. | Expansão |
| Retopologia e otimização | Malha de produção com distribuição de polígonos e deformação adequadas ao destino | Validar contagem triangulada, ausência de degenerações, loops nas partes avaliadas e deformação nas poses. Comparar erro de superfície e silhueta no LOD distante. | Expansão |
| Personagem, cabelos, roupas e acessórios | Peças removíveis, pontos de encaixe, IDs de parte e limites de sobreposição | Trocar roupa e cabelo mantendo o ID do corpo. Testar encaixe em pose neutra e extrema e medir penetrações por região. Comparar as vistas frontal, lateral, traseira e três quartos autorizadas. | Expansão |
| Terreno e vegetação | Heightmaps, áreas de vegetação, densidade, colisores e LODs | Recriar trecho por seed e medir juntas entre tiles. Validar altura, distribuição de instâncias, colisão e número de recursos exportados em recorte maior. | Expansão |
| Câmeras, lentes, enquadramento e luz | Cena com câmera salva, projeção, exposição e configuração de luz/sombra reproduzíveis | Renderizar a mesma câmera em GUI e headless no mesmo backend e comparar dimensão, clipping, posições de três marcadores e sinais de sombras. | Primeira produção |
| Render, pós-processamento e passes | Imagem, sequência, transparência e passes nomeados com espaço de cor e alfa definidos | Conferir número e timestamps dos frames, cobertura alfa e existência dos passes. Comparar composição de passes com referência. Reexecutar preservando a fonte. | Primeira produção para imagem e atlas com alfa, expansão para passes |
| Perfis por plataforma | Perfis de LOD, textura, instância, orçamento e consumidor | Exportar versões para duas classes de destino. Calcular triângulos, memória de textura, compatibilidade e qualidade à distância prevista. Registrar motivo de requisito impossível. | Expansão |

### Texturas, materiais e cor

| Capacidade | Resultado esperado | Critério verificável | Horizonte |
| --- | --- | --- | --- |
| UV, empacotamento e baking | Ilhas UV identificáveis, padding, escala por parte e mapas derivados | Medir cobertura, regiões fora da UV, overlap indevido e continuidade de costura. Verificar mapa por faces e imagem no consumidor. | Primeira produção para UV simples, expansão para atlas por parte |
| Pintura e projeção 3D | Atlas e camadas editáveis com vistas calibradas, máscara protegida e diagnóstico | Reservar uma vista fora do processo de criação. Verificar lateralidade, cobertura e mudança fora de máscara. Reprovar controle de vistas invertidas mesmo com cobertura total. | Expansão |
| Materiais estilizados, PBR e procedurais | Grafo ou parâmetros editáveis, texturas, variantes e preset rastreável | Modificar parâmetro conservando a revisão aprovada. Validar maps por semântica e comparar renders sob duas luzes. Testar equivalência no formato de destino. | Primeira produção para material parametrizado, expansão para grafo |
| Gerenciamento de cor | Configurações de trabalho, visualização, importação e entrega com perfis versionados | Verificar cor e alfa de cartela em GUI, CPU e GPU quando disponíveis. Comparar em espaço linear e de entrega. Tratar normais e máscaras como canais de dados. | Primeira produção para contrato de cor, expansão para perfis e displays |

OpenColorIO é referência candidata para gestão de cor e transformadas. glTF é referência de entrega e recebe ensaios de material, skin e curvas. [OpenColorIO](https://opencolorio.readthedocs.io/en/latest/) · [Registry glTF](https://registry.khronos.org/glTF/) · [Khronos Validator](https://github.com/KhronosGroup/glTF-Validator).

## 3. Movimento, simulação e efeitos

| Capacidade | Resultado esperado | Critério verificável | Horizonte |
| --- | --- | --- | --- |
| Rig, skin e poses | Esqueleto de controle e deformação, bind, pesos e poses reutilizáveis | Todos os vértices deformáveis têm pesos finitos e soma no intervalo aceito. Testar lacuna, limite de influências, bind e poses com erro de deformação e alongamento medidos. | Expansão |
| Keyframes, curvas e timeline | Ações, curvas editáveis, base de tempo comum e resampling explícito | Medir parâmetros nas mesmas amostras em GUI e headless. Verificar em três eventos timestamps, ordem, interpolação e repetição. Registrar erro de conversão entre FPS e samples. | Primeira produção para keyframes simples |
| Expressões e visemas | Expressões e visemas nomeados e combináveis com animação corporal | Produzir piscada, boca e conflito de expressão. Validar intervalo, mapeamento e ordem de combinação no consumidor. Revisão autoral julga legibilidade, atuação e timing. | Expansão |
| Captura corporal e facial | Take autorizado com tracks, timebase, confiança e lacunas por origem | Documentar consentimento, proveniência e erro por marcador/lado em sequência própria. Marcar oclusão, perda de quadro e baixa confiança. Comparar custo e tempo das rotas disponíveis. | Investigação |
| Retargeting e biblioteca de clipes | Clipes com mapeamento, pose neutra e tratamento de root motion | Usar o mesmo clipe em dois rigs e medir trajetória, direção de rotação, contato de pé e tempo. Reportar joint ausente e escala incompatível. | Expansão |
| Restrições e contatos | Colisores, drivers, limites, articulações e comportamento mecânico editável | Validar ausência de NaN, limite de penetração, respeito a posições fixadas e resposta à colisão. Medir desvio em simulação longa. | Expansão |
| Física secundária | Cabelo, cauda, tecidos, acessórios e partes flexíveis com massas, colisões, damping e cache | Comparar amplitude, fase, energia e tempo até estabilizar. Testar step, tolerância, poses extremas, gravidade e repetibilidade dentro do runtime. | Expansão |
| Tecido corporal e volume de deformação | Controle de jiggle, regiões macias e deformação preservando a forma de referência | Medir excesso de alongamento e perda de volume, verificar penetração no movimento de referência e inspecionar resultado em escala e poses reais. | Investigação |
| Bake de física e animação | Clipes ou cache com versão do solver, step, eventos e dependências | Reamostrar simulação e bake na mesma base de tempo. Comparar curvas e validar política de root motion e transformação no consumidor. | Primeira produção para movimento simples, expansão para tecido e rigs |
| VFX procedural | Partículas, trails, impactos, efeitos elementais, distorções e shaders animados | Registrar seed e ordem de emissão. Comparar contagem, trajetória, bounds e tempo de vida. Exportar flipbook ou payload de evento e medir orçamento e legibilidade. | Primeira produção para pulso e partículas simples, expansão para trails e shaders |
| Volumetria, fluidos e campos | Fumaça, líquidos, campos temporais editáveis, bake e custo | Reproduzir volume delimitado, verificar conservação ou dissipação e registrar memória e tempo por step. Comparar render offline e fallback visual para preview. | Investigação |
| Composição audiovisual | Evento compartilhado que referencia ação, VFX, luz e SFX em tempo inteiro ou racional | Medir onset de cada trilha, verificar alinhamento depois de trocar FPS e comparar playhead e render offline. | Primeira produção |

Os formatos glTF e VRM/VRMA servem ao teste de transferência. Playback e políticas internas exigem teste próprio. [glTF · animações](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#animations) · [VRM](https://github.com/vrm-c/vrm-specification) · [VRMA](https://github.com/vrm-c/vrm-specification/tree/master/specification/VRMC_vrm_animation-1.0).

## 4. SFX, conversão e entrega

| Capacidade | Resultado esperado | Critério verificável | Horizonte |
| --- | --- | --- | --- |
| Síntese e camadas de SFX | Impactos, feedback, ambientes, variações, filtros, envelopes e mix por receita | Renderizar WAV na taxa declarada. Conferir duração em samples, headroom, amplitude máxima, DC, faixas de espectro e onset. Comparar variantes por seed. | Primeira produção |
| Foley e edição | Gravações autorizadas, cortes, redução de ruído, normalização e fades reversíveis | Aplicar e retirar edição sobre a mesma fonte. Conferir margem de corte, integridade do PCM e artefatos de processamento. | Expansão |
| Ambientes e loops | Ambientes, efeitos em camadas e loops sem degrau audível | Conferir extremos, fase ou crossfade e artefatos em repetição. Verificar reprodução no consumidor após resample ou codificação. | Expansão |
| Música, voz e vídeo | Música, voz editável, corte audiovisual, timeline longa e composição cinematográfica | Especificar provas de sincronização, direitos de voz e músicas, retenção e custo. Submeter escopo e aquisição a decisão própria. | Investigação |
| 2D para 3D e reconstrução | Geometria de referência ou parte reconstruída com vistas, escala e incerteza | Projetar em vista reservada, medir silhouette IoU, erro de marcadores, UV e oclusões. Uma referência ambígua mantém sua incerteza em revisão. | Investigação |
| 3D para sprites, LOD e colisores | Render e embalagem por câmera, alfa, pivô e bounds por destino | Confirmar pixels, frames, pivôs e escala entre prévia e importação. Medir memória e chamadas no destino onde disponível. | Primeira produção para sprites, expansão para LOD/colisores |
| Interoperabilidade editável | Perfil por consumidor, fontes de autoria preservadas e relatório de perdas | Round trip de camada raster, vetor, malha e, onde declarado, skin, material e clipe. Comparar semântica e registrar atributos descartados e warnings. | Primeira produção para SVG, PNG, GLB e WAV. Outros formatos por consumidor |
| Pacote de entrega | Artefatos, manifesto de versões, direitos, dependências e validação | Consumidor sem aplicativos de autoria abre o pacote offline. Perturbar um byte, retirar dependência ou incluir formato inesperado deve gerar diagnósticos distintos. Preservar o pacote aprovado durante nova geração. | Primeira produção |

A API Web Audio fornece referências para tempo em samples e render offline. O backend escolhido deve manter os mesmos critérios de teste. [Web Audio API](https://www.w3.org/TR/webaudio/#OfflineAudioContext).


**Nota de 2026-12-03 (integrada com o mapa intacto).** Cinco linhas deste mapa passaram a ter prova reproduzível anexa ao
estudo: *Sprites, atlas e flipbooks*, *Câmeras, lentes, enquadramento e luz*, *Pintura e projeção 3D*,
*3D para sprites, LOD e colisores* e *Perfis por plataforma* — ver `../experiments/views/CONSOLIDACAO.md` e
`../../agents/experiments/level-blocking/README.md`. Critério de aceite nenhum foi rebaixado nem promovido: uma
linha com prova sintética continua **não homologada** para o primeiro piloto, que depende de render real, mips,
edição manual, UV no produto, Windows e GPU — todos `NOT RUN` nesta base.

## Atualização de transferência · 2026-12-10

Os [gates do corte atual](../../../audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) precedem expansão de formato ou backend.

- **CSG.** Contato por face, aresta e vértice, sólido versus coleção, topologia, rollback e reabertura GLB. O teste Forma permanece associado ao pin histórico. O [upstream atual é Sculta](https://github.com/wrong-nebula/sculta).
- **Atlas.** RGBA, offset, pivô, âncora, página, extrusão, sampler e continuidade no consumidor. A reconstrução byte a byte do Diorama pertence à fixture de quatro quadros.
- **Personagens.** T11 usa camada revisada, com origem, papel, visibilidade, alfa, máscaras e derivações por espelho. Para 3D, testar colisão por segmento e poses extremas, skin+morph e round-trip. Aceite no consumidor e revisão artística permanecem separados.
- **Adoção.** O fluxo existente de autoria, QA, catálogo e exportação absorve os critérios. Qualquer escolha de formato ou tecnologia externa precisa de hipótese, teste, direitos e decisão rastreável.

## Expansão candidata · planta estruturada e blockout revisável

A planta 2D pode ser uma vista do documento autoral do Forge Engine, com entidades que geram paredes, vãos e posições para assets existentes. O contrato declara unidade/eixos, revisão, ID da entidade, referência à sala, pivô/âncora e overrides de geometria ou material. O derivado editável e o recibo versionado mantêm a relação com a entrada. A captura de revisão pode animar a passagem da vista de planta à câmera 3D usando os mesmos IDs.

Começar com um teste ortogonal de dois cômodos. Deslocar uma parede. Confirmar que geometria e vão se atualizam, a posição manual da mesa permanece e a estante mantém sua âncora. Recusar override órfão e objeto em conflito, preservando o snapshot anterior. Validar o GLB com Khronos e comparar pivôs, materiais, câmeras e volumes após reabertura no consumidor. Forge estabelece o contrato físico e de interoperabilidade. Studio orquestra e confere o teste do consumidor vinculado ao mesmo hash. Paredes curvas, escadas, múltiplos pavimentos e leitura de plantas raster têm critérios e fixtures próprios. [Prova headless](../experiments/plan-to-level/README.md) · [Transferência M1](../../../audits/TRANSFER-PACKAGE-2026-12-11.md#5-complemento-meng-to--autoria-de-ambientes).
