# Fundamentos gráficos, geometria e intercâmbio

## Renderização e computação

| Candidato | Uso | Critério de decisão |
|---|---|---|
| Three.js | Consumidor do laboratório e candidato ao viewport. WebGL2 como piso candidato no host existente, WebGPU com testes específicos. | Provar que seleção, layout por partes, animação e captura consomem a própria semântica da receita. Three r187 consumiu o GLB do laboratório. [Código MIT](https://github.com/mrdoob/three.js) |
| WebGPU e wgpu | API portátil de browser/desktop e shaders WGSL. O wgpu oferece seleção de backends, incluindo Vulkan e D3D12 conforme plataforma. | Registrar adaptador real, limites, recursos, perda de dispositivo e driver. Provar imagem e tempo com o fallback CPU. [Especificação W3C](https://www.w3.org/TR/webgpu/) · [wgpu](https://github.com/gfx-rs/wgpu) |
| Vulkan e Direct3D 12 nativos | Controle de memória, sincronização e filas. Direto em cada API para recursos que abstrações deixam indisponíveis. | Evitar dois renderizadores de produção até existir ganho medido. Reservar diagnósticos e profiling para a máquina de referência. [Vulkan](https://www.khronos.org/vulkan/) · [Direct3D 12](https://learn.microsoft.com/en-us/windows/win32/direct3d12/direct3d-12-graphics) |
| Bevy | ECS de runtime, asset pipeline, cenas e render graph. Alternativa para preview/estrutura de runtime Rust. | Comparar manutenção e custo de integração de editor nativo, seleção, histórico, cancelamento e app atual. [Fonte oficial](https://github.com/bevyengine/bevy) |
| Filament | Renderização PBR e preparação de materiais. Alternativa C++ para render embutido ou worker. | Provar leitura de canais e saída na mesma câmera, controle de shader e profiling. [Apache-2.0](https://github.com/google/filament) |
| resvg e Vello | Rasterização SVG CPU e render vetorial GPU, respectivamente. | Comparar máscaras, fontes, gradientes e filtros do subconjunto autorizado. Anexar diferenças por pixel e informar elementos não suportados. [resvg](https://github.com/linebender/resvg) · [Vello](https://github.com/linebender/vello) |

Na máquina RX 580, testar host atual e GPU do dispositivo com aceleração observada, memória residente e fallback. O driver e o contexto Electron/browser podem afetar o resultado mesmo quando a placa suporta a API nativa. Provas desta entrega medem CPU Linux e um consumidor Three em Node. [Protocolo Windows](WINDOWS.md)

## Geometria e QA

| Operação | Candidatos e contrato | Evidência |
|---|---|---|
| Primitivas, sweeps e hierarquias | Código próprio para receitas pequenas, parâmetros declarados e transformações explícitas. JSCAD como referência programática. Fixar eixos, unidades, pivôs, IDs e ordem de avaliação. | Prova integrada produziu três partes por malha e variantes com hash geométrico estável quando a cor mudou. [JSCAD](https://github.com/jscad/OpenJSCAD.org) |
| Booleanas sólidas | Manifold3D. Validar orientabilidade, finitude, entradas degeneradas, volume e fronteiras. | Prova CPU com volumes analíticos e entradas inválidas. [Manifold](https://github.com/elalish/manifold) |
| Remeshing e reparo | libigl por componente, respeitando MPL-2.0 do núcleo, GPL nas partes copyleft e termos de cada dependência. Blender opcional para remesh artístico. | Pesquisa documental. Ensaiar preservação de bordas, UV, pesos e identidade antes de autorizar reparo automático. [Licenciamento libigl](https://libigl.github.io/license/) |
| Subdivisão e retopologia | OpenSubdiv é candidato para avaliação de superfície e fronteiras, Blender para retopologia assistida. Para LOD, medir erro de silhueta e deformação, além de triângulos. | Pesquisa documental. Subdivisão e LOD exigem proveniência e cobertura de UV/rig. [OpenSubdiv](https://github.com/PixarAnimationStudios/OpenSubdiv) |
| UV e texel | xatlas para charts/seams novos, repack condicionado a âncoras e regiões protegidas. Cópia de pesos e atributos precisa usar remapeamento para vértices nas costuras. | Prova com 9 charts e 69,66% de ocupação, sem sobreposição detectada no oráculo. A dimensão retornada precisa ser medida e confrontada com o alvo. [xatlas](https://github.com/jpcy/xatlas) |
| Simplificação e otimização | meshoptimizer para simplificação, ordem de vértices, compressão e malhas orientadas a render. Gerar LODs como derivados. | Pesquisa documental. Aceite por erro visual, normal/UV/skin e importador alvo. [MIT](https://github.com/zeux/meshoptimizer) |

[A matriz de geometria reproduzível](../experiments/geometry/README.md) mede booleanas e empacotamento sob condições registradas. A geometria aberta continua válida para várias classes de asset e precisa de política diferente da exigida por um operando sólido.

## Intercâmbio por destino

| Destino | Formato e conversão | Fronteira a validar |
|---|---|---|
| Jogo/preview | glTF/GLB para malha, slots, materiais PBR reduzidos, skin e animação suportados. | Validador independente e consumidores reais. Comparar aparência em câmeras/iluminação fixas. Definir perdas para extensões, LODs e materiais fora do subconjunto. [glTF](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) |
| Avatar | VRM 1.0 e VRMA para licença/metadados, humanoide, expressões e animação com semântica da extensão. | Confirmar humanoide, eixos, quaternions, root motion, spring bones, expressões e consumidores. [VRM](https://vrm.dev/en/vrm1/) |
| DCC | OpenUSD para composição de cenas, referências, camadas e variantes quando o consumidor justificar. MaterialX para redes materiais compatíveis. | Fixar extensões, plugins, resolução de dependências e comportamento do bake. A ordem e os tipos de nós precisam mapeamento. [OpenUSD](https://openusd.org/release/) · [Licença TOST do pin OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD/blob/72d7fe3b8e67828e8d8f1d7c80ffe22b1536a16c/LICENSE.txt) · [MaterialX](https://materialx.org/) |
| Legado | BVH com dialeto explícito e FBX sob contrato do adaptador. glTF/GLB como outro destino disponível. | Verificar distribuição do SDK FBX, unidades, canais, ordem Euler, frames e importador. Reparos exigem evidência. [Autodesk FBX](https://aps.autodesk.com/developer/overview/fbx-sdk) |
| 2D e áudio | SVG para vetor interoperável, ORA para subconjunto editável, KRA/XCF/PSD por adaptador, PNG+manifesto para sprites, WAV PCM para master experimental, OTIO para edição. | Preservar ICC, alfa, pivôs, duração por frame, taxa de amostra, canais e revisões. Avisar efeitos e ajustes que foram achatados. [OpenRaster](https://www.openraster.org/) · [OpenTimelineIO](https://opentimelineio.readthedocs.io/) |

Separar cor de trabalho, espaço de display e dados de mapa. Misturar cor em luz linear com alfa premultiplicado quando a operação pedir. Base color e emissivo têm tratamento de cor distinto de normal, metalness e roughness. Registrar perfil ICC e parâmetros de transformação. Aplicar OCIO quando o pipeline de cena/filme justificar, com versão de configuração e transformações. [OpenColorIO](https://opencolorio.org/)
