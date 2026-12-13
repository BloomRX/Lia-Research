# Stefan 3D AI · auditoria técnica dos oito desafios e 24 entregas

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-061` |
| Nome | Stefan 3D AI · GPT-6.3 Astra Tests |
| Tipo | Pacote público de resultados de autoria por agentes |
| Fonte oficial | [Stefan 3D AI no Patreon](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139) |
| Versão analisada | Publicação 12/12/2026, ZIP SHA-256 `8d51a2af271b5a7d512f7aae217a0f685f1a257eee67e1b9ae576abcf50fc19e` |
| SHA completo | — objeto ZIP, sem commit Git único |
| Proveniência do SHA | INCOMPLETA_ORGANIZACAO · a identidade verificável é o SHA-256 do ZIP |
| HEAD atual | ETag `795c88aab57601cc4e701ae1e3d5b180-69`, observado em 13/12/2026 |
| Responsável | Stefan 3D AI |
| Categoria | Autoria 3D, jogo, simulação, rig e QA |
| Projetos beneficiados | Forge, Avatar, Studio, Hub, Alethe e consumidores Relatos/Project Arcane |
| Licença | NOASSERTION para o pacote. Dependências e mídia têm termos por artefato |
| Estado da pesquisa | PARTIALLY_TESTED |
| Resultado de execução | PARTIAL |
| Recomendação | **REFERENCE_ONLY** · validar técnicas com fixtures próprias |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-13 |
| Última verificação | 2026-12-13 |
| Próxima revisão | 2027-02-13 ou quando mudar o pacote |
| Confiança | Alta para escopo, integridade e testes localizados. Pendente para Windows/RX 580, qualidade pareada e direitos do pacote |

**Data de corte** 13/12/2026. **Escopo** as três variantes de cada desafio do vídeo, com foco em Astra e Fable, e os materiais históricos incluídos. Auditoria de arquivos e reprodução parcial de comportamento em Linux. O pacote, código, arte e mídia de terceiros ficam fora dos entregáveis da Lia.

## 1. Fonte, download e inventário

O post oficial **OpenAI Created a Beast – GPT-6.3 Astra: all 8 tests, prompts and results**, publicado por Stefan em 12/12/2026, liga ao mesmo ZIP fornecido no pedido. A descrição do post identifica os oito desafios e os três modelos. O índice entregue inicia em `GPT 6.3 Astra/index.html`. Dentro de cada teste, `compare.html` apresenta as variantes, `prompt.txt` preserva o brief, `inputs/` agrupa referências e `astra63/`, `fable52/` e `neon/` contêm os resultados. As 24 variantes têm relatório técnico Markdown. O índice e as páginas de comparação são peças de apresentação. As rotas de execução são distintas. [Post oficial](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139) · [ZIP oficial](https://pub-3cefa567f3264f86a869f765c25e4524.r2.dev/GPT%206.3%20Astra%20Tests.zip) · [Vídeo](https://www.youtube.com/watch?v=lsSZnc4SFS8)

| ID · pasta | Projeto | Entregáveis principais nas três variantes |
|---|---|---|
| T01 · 01-astral-tiger | The Astral Tiger | Web Three.js, GLB com skin e clipes, Blender, fontes e filme |
| T02 · 02-car-robot | The Yellow Camaro Becomes a Robot | Blender, Python, planos de rig, auditoria de 480 frames, stills e filmes |
| T03 · 03-grand-central | Grand Central, 1930 | Blender, Python, relatório dimensional, comparação histórica, detalhes e filme |
| T04 · 04-excavator | The Bucket-Wheel Excavator | Projetos Unity/C#, shaders, players Windows x64, ledgers CSV, relatórios e captura |
| T05 · 05-titanic | Titanic, Deck by Deck | Explorer Three.js, casco e interiores em código, cadastro `rooms.json`, filme |
| T06 · 06-castle-rematch | Castle Intro Rematch | Blender, kits, Python, Geometry Nodes e filmes |
| T07 · 07-tiger-run | Tiger Run: Starfall Night | Jogo Three.js, HTML standalone, lógica e derivados GLB, vídeos e métricas |
| T08 · 08-crash-derby | Crash Derby | Jogo Three.js, HTML standalone, simulação, autoplay, teste e replay de colisão |

Entradas históricas também inventariadas. Em T02, `last-time/` tem três WebPs de DeepSeek, Kimi 3.1 e Opus 5.5. Em T06, `last-time/` tem seis MP4 e manifesto para GPT‑6 Astra, Claude Opus 5.5 e Fable 5.2 anterior, incluindo comparação lado a lado e timelapses. São mídias históricas. Para essas comparações, o ZIP não entrega fontes de um novo projeto editável. Não localizei downloads independentes dos 24 resultados no post oficial. [Inventário por variante](INVENTARIO.tsv) · [Post](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

### Profundidade da inspeção

- **Arquivo real.** O ZIP64 de 4.602.616.466 B foi recebido completo em 138 intervalos HTTP 206, com ETag constante e comprimentos conferidos. O SHA-256 do objeto e os 2.119 SHA-256 por membro estão preservados, com verificação CRC-32, tamanho, nome e tipo. O ZIP contém 4.930.663.497 B lógicos. A leitura anterior de 919 membros e 57 prefixos cobre a análise de conteúdo. O inventário estrutural completo confirmou 37 GLBs e 14 arquivos Blender. [Todos os membros](MEMBROS.tsv) · [Metadados GLB](INTEGRIDADE.json)
- **Inspeção estática.** Comparei fontes, prompts, relatórios, locks, shaders, telemetria e 24 posters extraídos das páginas distribuídas, sem executar os HTMLs. Analisei a sintaxe dos 285 arquivos Python encontrados na amostra. A comparação visual usa imagens do pacote com câmeras e momentos do autor, e é insuficiente para pontuar fidelidade controlada.
- **Reprodução nesta auditoria.** Reexecutei em VM local e restrita os núcleos de Crash Derby Astra/Fable e funções geométricas de Titanic nos três braços. Recalculei estatísticas dos CSV de rigidez, conservação e frame time. Recalcular um CSV valida a leitura e sua aritmética. O pipeline que gerou o CSV continua com evidência do autor.
- **Limites.** Os players Unity ficaram fechados e os projetos Blender 5.1.0 receberam inspeção de prefixo e scripts, sem abrir cenas ou refazer renders. Esta sessão Linux não tinha Windows/RX 580, e não medi RAM/VRAM ou apresentação em GPU. Não instalei dependências, publiquei código ou usei APIs pagas. [Provas e procedimento](EVIDENCIAS.md)

## 2. T01 · Astral Tiger

**Astra.** O GLB entregue contém 76.768 triângulos, 44 joints, duas malhas skinned, dois materiais, três imagens e cinco clipes. O seed Tripo P2 tem 4.838 triângulos. `source/tools/rig.py`, `motion.py` e `weights.py` implementam rig, envelopes e movimento. O relatório descreve limpeza das folhas soltas, refinamento da silhueta, quatro influências, IK para patas e marcadores de contato. `actor.js`, `coat.js` e `water.js` separam ação, resposta emissiva, pelos e reflexão/distorção na água. A física da superfície espacial vem de shader e ondas de contato artísticas. A malha e a animação são dados reais.

**Fable.** O GLB entregue tem 22.372 triângulos, 43 joints, uma malha, um material, quatro imagens e cinco clipes. `source/blender/build_tiger.py` coloca juntas em grades métricas, usa bone heat, corrige influência cruzada de membros, resolve IK e grava chaves a 60 Hz. O emissivo por máscara, sistema de pontos e reflexão de malhas espelhadas pertencem ao renderer. O relatório reconhece dois avisos glTF, inclusive ausência de tangentes, o que afeta a comparação de normal map por engine. A geração comparou dois seeds Tripo P2. Neon passou a 38 joints, 28.728 triângulos, seis clipes e ajustou alcance da escápula após detectar deslizamento.

**Qualidade e transferência.** A amostra Astra dá mais volume à pelagem e ilumina melhor a silhueta, enquanto Fable oferece um derivado menor, 6,86 MB contra 16,19 MB, em um recorte de material e acessórios diferente. Os três dependeram de geração externa para a malha inicial. A evidência reaproveitável na Lia é o **oráculo de contato e mapa de sockets**, com trajetória em mundo, ajuste de unilateralidade, altura e distância ao plantar. Aplicar em AV2/F02 a um quadrúpede próprio, com rig nomeado e clipes headless. Formatos e quaternions servem mesmo quando o rig não é humanoide e não tem mapa VRM/VRMA. [Pacote e relatório T01](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## 3. T02 · Camaro → robô

**Astra.** Parte de um GLB Tripo H3.1 fornecido, com 1.931.752 triângulos no arquivo de entrada. A rota de `topology.py`, `rig.py`, `motion.py` e `validate.py` corta a malha calibrada, preserva UV por canto e dirige juntas e poses com `transform_progress`. O dossiê informa 93 sólidos cortados e 29 conjuntos internos novos, 122 peças e 854 canais dirigidos. Fit rígido SVD em todos os vértices, broad phase, FCL e winding de cascas tratam rigidez, interseção e enclausuramento. A silhueta externa é densa e o robô no poster tem mais conexões aparentes. O custo é maior complexidade geométrica e a necessidade de justificar as peças adicionadas.

**Fable.** `cut_parts.py`, `build_rig.py`, `animate.py` e `checks.py` compõem 43 peças e 37 eixos simples de dobradiça ou slider. O dossiê relata ausência de geração paga nesta rodada. A entrada é a mesma derivação Tripo, com ajuste uniforme de escala, reparo de slivers e caps próprios. As juntas são virtuais. O movimento existe, com peças e transforms editáveis, enquanto a mecânica visível do slider fica incompleta. O relatório declara exceção de 2,81 mm no sentido fonte→peças para vértices de slivers descartados. Neon apresenta uma armature de 49 joints e relatório de colisões de 480 frames.

**Reprodução.** Os CSVs de Astra e Fable têm 480 frames e registram zero pares de interseção no recorte medido. Picos de rigidez recalculados de 0,000284963 mm e 0,00014 mm, respectivamente, com métodos distintos. O centro de massa é um proxy de densidade uniforme. Os arquivos mostram rig cinemático e QA, sem prova física de que um Camaro real poderia se transformar. Para Forge, transferir invariantes de peça, scrub de retorno, tolerância bidirecional de superfície e união broad-phase/interseção/containment. Para Avatar/AV2, reusar o contrato de eventos e tempo, mantendo a autoria de transformação mecânica no Forge. [Pacote e relatório T02](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## 4. T03 · Grand Central 1930

**Astra.** `source/scripts/shell.py`, `kit.py`, `daylight.py`, `fit.py` e `windows.py` separam arquitetura modular, repetição de ornamentos, luz e ajuste fotográfico. Em `daylight.py` há uma luz SUN real atravessando aberturas, Volume Scatter e preenchimento por áreas controlado. As duas leituras de material, medidas e comparação Morey distinguem hipótese histórica de direção artística. O poster mostra detalhe e contraste em caixilharia e aeronave.

**Fable.** `build_01_shell.py` até `build_07_film.py` parametrizam montagem, detalhes, atlas, câmera e luz. `solve_camera.py` e `beam_vp.py` dão passagens independentes de câmera/ponto de fuga. `build_06_light.py` usa um SUN com rotação resolvida, volume e área para simular contribuição indireta de EEVEE. O poster de Fable fecha no quiosque com preenchimento mais difuso. Neon também usa um SUN animado, mede estrutura e empacota materiais e câmeras para reabertura.

**Limites e destino.** Luz que atravessa geometria e volume é mecanismo real de renderização, com preenchimento artístico e hipóteses de câmera, exposição e materiais. Exatidão histórica e resultado em outra engine continuam incertos. O EEVEE 5.1 pode requerer ajustes significativos de qualidade e custo na RX 580. No Forge, acrescentar **referência calibrada com incerteza explícita** à receita de ambientes e ao QA visual. Uma sala própria curta com régua, FOV, pontos de fuga, margem de erro, contraprova de oclusão e ângulos cegos serve de fixture ao Studio/Relatos depois dos gates. [Pacote e relatório T03](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## 5. T04 · Bucket-Wheel Excavator

**Astra.** O projeto Unity **6000.5.9f1** usa C# e shaders próprios. `Dig.cs` integra motores limitados e corte como campo de deslocamento. `Shift.cs` aplica transforms hierárquicos ao mecanismo. `MassFlow.cs` carrega lotes por estados, calcula tempo de voo e deposita volume no grid, com relaxamento de talude. `Ballast.cs` atualiza malhas dinâmicas por faixa e `Operation.cs` controla execução e coleta. Há uma simulação de processo e um modelo numérico próprio. A representação visual dos lotes e controles cinemáticos reduz custo e evita depender de milhares de corpos Unity.

**Fable.** `Excavator.cs` constrói vínculos Unity ArticulationBody, eixos e drives. Seguidores cinemáticos e instancing movem elementos como esteiras. `MineSim.cs` combina pool de corpos para torrões, fluxo por estágio, telemetria e recontagem. `SoilGrid.cs` gerencia corte e depósito. Neon usa ArticulationBody, malhas de treliça, grid de bancada e captura por `SoilLedgerRecorder.cs`. As três bases de código sustentam decisões e estado. A quantidade física por lote e sua representação visual são abstrações diferentes.

**Reprodução.** Astra, 21 linhas do trecho de apresentação, residual máximo ~1,0×10⁻⁹ m³ no balanço fechado, 3,68% ao somar só esteiras e pilha no pior ponto. Fable, 757 linhas em volume solto equivalente, residual de recomposição ≤0,002 m³ pela precisão gravada, diferença final parcial de 2,10%. Neon, 208 linhas, residual fechado recalculado ≤0,0046 m³ e inventário parcial vazio no arranque. Comparar transientes em estados equivalentes e separar volume em banco de volume solto. Os players `Shift288.exe`, `BucketWheelExcavator.exe` e `Bagger288.exe` existem e ficaram fechados. **Transferência** para o backend de execução/recebimento do Forge e para recipientes de prova Studio/Hub, reproduzir a invariante de inventário num exemplo próprio, trocando solo por quantidade de material ou unidades de estado. Não transportar player, PhysX ou C# Unity para o SDK Avatar. [Pacote e relatório T04](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## 6. T05 · Titanic Deck by Deck

**Astra.** `lines.mjs` modela estações e linhas do casco. `layout.mjs` cria IDs e limites de espaço por convés, com fato, fonte e razão para trechos inferidos. `hull.js` gera a geometria, `viewer.js` e `ui.js` oferecem cortes, picking, filtros e tour. O HTML standalone tem 721.078 B no ZIP descompactado. O relatório contabiliza cerca de 1,24 milhão de triângulos indexados. Tamanho baixo em disco, maior custo de criação e memória em tempo de execução.

**Fable.** `hull.js`, `data.js` e `builder.js` ligam dimensões, espaços e geometria agrupada por convés, classe e textura. Três.js, buffers de vértices, unificação de materiais, shader com pórticos/janelas, recorte e seleção espacial são mecanismos reais. O relatório registra 12 imagens geradas com fal.ai. O pacote offline tem 4,22 MB de HTML. Neon separa `shipSpec.js` e espaços, faz transformação de eixos de mão, usa móveis instanciados e descarte do oceano na cavidade do casco, além de texturas geradas WebP.

**Reprodução e uso.** Os três módulos de dimensões rodaram headless, com 10 conveses, 15 anteparas e boca ~28,19 m. O round-trip de eixos Neon devolveu [9, 2, −3]. O índice contém 1.040 registros Astra, 391 Fable e 142 Neon. Cabines esquemáticas, grupos, objetos e espaços têm granularidades diferentes. O oceano é um efeito de shader. Os planos não dão autorização geral sobre reprodução histórica ou imagens. No Forge, ligar a receita paramétrica às entidades persistentes e aos controles de seleção, seção e confiança. No Relatos, usar uma única sala ou corredor próprio para validar inspeção, hotspot e importação Unreal pelo Studio. [Pacote e relatório T05](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## 7. T06 · Castle Intro Rematch

**Astra.** Os estágios Python numerados separam fundações, torres, água, luz, jardins, câmera, cometa e fogos. `14_comet.py`, `12_shells.py`, `19_score.py` e `23_controls.py` documentam trilha, dispersão/vida de partículas, áudio sintetizado e controles. Grupos Geometry Nodes avaliam nascimento, drag, gravidade e decay por frame. O relatório mede mais de 123 mil vértices avaliados em um frame de trilha. Cena editável e reflexão misturam recursos de renderer e arte dirigida.

**Fable.** `ci_castle.py`, `ci_scene.py` e `ci_fx.py` montam 12 peças nomeadas de um kit instanciado, título e efeitos em função do frame. A cena compactada de 275.716 B é compatível com construção procedural e ausência de mídia externa declarada. O filme desta variante é silencioso. Neon usa carimbo de frame, seed, grupos Geometry Nodes e áudio sintetizado e empacotado. Os posters confirmam três paletas, gradações de reflexo e densidade de fogos diferentes. O efeito de cometa é arte controlável e reproduzível por tempo. A prova não exige resolver partículas em ordem anterior para scrubbing.

**Transferência.** Priorizar **avaliador de VFX sem estado dependente do histórico, com seed, frame, janelas de vida e controle de LOD**, compatível com o bloco F05. Usar primitives e áudio próprios, testar buscar o mesmo frame em ordem direta e inversa, captura visual e perfis 1/10/20 emissores com overdraw. Exportar um flipbook/curva ou adapter ligado à facilidade existente do Forge. Para Project Arcane, validar em uma arena descartável Godot. Os tempos de EEVEE publicados medem render da cena em outra máquina. [Pacote e relatório T06](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## 8. T07 · Tiger Run: Starfall Night

**Astra.** O HTML de 42,61 MB embute o tigre da rodada 1 e sete outros GLBs. `game/simulation.js`, `path.js`, `rig.js`, `obstacles.js` e `actors.js` separam geração de pista, controles, regras, visual e reuso de rig. Há três pistas, saltos, deslizes, ações registradas e autoplay. Materiais e ambiente utilizam Three.js, GLSL, batching e Web Audio. A presença dos glTF embutidos sustenta o uso de assets reais. O relatório declara geração externa de céu, pedra e folhagem.

**Fable.** `source/src/tigerclips.js` gera rotações por osso e `tools/assets.mjs` grava novos clipes no mesmo rig. O GLB passa a 12 clipes, 43 joints, 22.372 triângulos e 1,63 MB, com EXT_meshopt_compression, EXT_texture_webp e KHR_mesh_quantization. Usa derivações de looters e templo com mídia auxiliar documentada. Neon preserva 38 joints e 12 clipes, com GLB de arquivo de 14,18 MB e runtime de 2,11 MB via WebP. O jogo mantém rigs e sockets e divide runtime, assets e tooling de geração. Suporte de compressão varia por consumidor.

**Desempenho e destino.** Nos CSVs Astra, recalculei 179,25 fps no perfil desktop e 178,83 no mobile emulado, com máximos de 211,3 ms e 116,7 ms. A média oculta travadas. Emular CPU 4× ainda usa a GPU desktop. As entradas de T07 são os tigres próprios de T01, logo comparam pipelines diferentes e não o mesmo rig congelado. Para Forge/AV2, priorizar **derivação auditável** com SHA pai, contagem de joints, nomes/clipes, morphs, sockets e matriz por extensão. Provar em um GLB próprio, com e sem meshopt/WebP, comparando qualidade, pico de RAM, tempo de primeiro frame, pausas e compatibilidade de dois consumidores. Para Arcane, só como caso de stress posterior no adapter Godot. [Pacote e relatório T07](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## 9. T08 · Crash Derby

**Astra.** `sim.js`, `drive.js`, `rules.js` e `damage.js` separam corpos orientados, SAT/contato, carro, IA e deformação. A simulação avança a 120 Hz. Um campo plástico gaussiano desloca vértices localmente, satura amassamento com `tanh` e degrada motor, rodas e direção conforme dano. O replay guarda estados e seleciona evento por energia. É física aproximada de jogo com resposta acoplada. A deformação localizada funciona sem efeitos de câmera.

**Fable.** `src/sim.js` mantém 12×5 colunas, quatro alturas para a vinculação visual, contatos elásticos, escoamento plástico com encruamento, relaxamento de vizinhos e conservação de separação. Muda rodas, potência, vidro e painéis. Integra quatro subpassos a 240 Hz por frame nominal de 60 Hz. `carview.js` aplica a lattice ao render. Neon implementa outra deformação por molas em `deformation.js` e física em `physics.js`, com aleatoriedade em alguns efeitos, sem reprodução headless no recorte.

**Reprodução funcional em Node.** Parede 30/60/90 km/h: Astra amassou 0,167/0,463/0,791 m e Fable 0,206/0,532/0,834 m. O offset à esquerda em 60 km/h deu Astra 0,356/0,055 m e Fable 0,693/0,095 m (esquerda/direita). As partidas bot encerraram em 45,33 s e 50,25 s de relógio simulado no seed testado. Isso prova lógica e saída local do núcleo para estas condições. A diferença de magnitude não é erro de aderência sem dados físicos de referência. A qualidade visual continua separada. Para Forge e Project Arcane, usar **eventos/replay determinístico com relógio virtual e oráculo de ação não visual**, depois rodar arena autorizada com miss, contato, cancelamento e replay. [Pacote e relatório T08](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## 10. Comparação de método, custo e desempenho

O índice editorial atribui Astra a **Codex Max**, Fable a **Claude Code Max** e Neon a **Antigravity XHigh**, com a mesma tarefa textual por desafio e sem respostas humanas durante a produção. Os relatórios documentam Blender via MCP em algumas rodadas, Python de autoria por arquivo, Unity Editor e builds, capture de viewport, FFmpeg, Playwright e ferramentas externas de mídia. Fable relata subagentes e pausas por limite em algumas rodadas. “Trabalhou sozinho” descreve a ausência de um operador respondendo ao modelo e não um controle uniforme de processos, perfis e políticas. T07 muda o asset inicial por braço com a linhagem de T01. São resultados de três stacks completas. [Post oficial](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

Valores editoriais de `index.html` e `compare.html`. Em cada célula, duração, entrada incluindo cache, saída e equivalente API em USD. Manter M/k como valores arredondados na fonte.

| Teste | Astra Max | Fable Max | Neon XHigh |
|---|---|---|---|
| T01 | 51 min · 26,4M / 104k · $15,86 | 1h31 · 33,9M / 478k · $39,50 | 39 min · 14,3M / 208k · $6,47 |
| T02 | 1h50 · 70,7M / 175k · $38,32 | 2h03 · 27,0M / 641k · $45,12 | 1h37 · 36,2M / 346k · $12,70 |
| T03 | 1h17 · 39,0M / 146k · $23,78 | 2h05 · 50,2M / 1,0M · $75,33 | 55 min · 23,2M / 260k · $8,76 |
| T04 | 1h14 · 32,8M / 129k · $19,97 | 1h50 · 19,9M / 621k · $41,62 | 1h17 · 22,1M / 278k · $8,92 |
| T05 | 1h19 · 28,3M / 161k · $19,96 | 1h36 · 22,4M / 492k · $37,07 | 43 min · 12,7M / 221k · $6,29 |
| T06 | 1h01 · 21,7M / 115k · $15,33 | 53 min · 22,7M / 486k · $39,66 | 42 min · 19,9M / 268k · $8,37 |
| T07 | 56 min · 25,1M / 111k · $18,72 | 1h25 · 38,6M / 601k · $51,01 | 36 min · 13,7M / 207k · $6,24 |
| T08 | 1h05 · 38,6M / 127k · $22,64 | 1h36 · 37,6M / 888k · $59,76 | 49 min · 19,1M / 244k · $7,74 |
| Total divulgado | **9h36 · $174,59** | **13h03 · $389,07** | **7h19 · $65,47** |

Os valores estimam custo equivalente de API. O autor usou logins por assinatura. Créditos Higgsfield/Tripo e chamadas de geração têm recibos e unidades próprias. Alguns relatórios congelam a métrica antes do encerramento e tratam esperas e compactações de modo diferente. T03 Fable documenta 29.222.214 tokens e $41,51 no seu recorte, enquanto a comparação publica $75,33. T07 Fable relata 1h23m59s até o corte sem espera por franquia e 3h51m48s de relógio desde o primeiro lançamento. O ZIP não permite reconciliar todo o histórico. A soma das células arredondadas resulta em $174,58, $389,07 e $65,49. O total editorial permanece separado. Não há dado suficiente de horas ativas, correções humanas ou aceites independentes para calcular custo por entrega aprovada. Não somar custo editorial a estimativas internas, nem converter tokens com cache em custo efetivo da assinatura. [Comparações dentro do ZIP oficial](https://pub-3cefa567f3264f86a869f765c25e4524.r2.dev/GPT%206.3%20Astra%20Tests.zip)

| Família | Evidência de qualidade e desempenho | Gate de compatibilidade Windows/RX 580 |
|---|---|---|
| Blender 5.1.0/EEVEE · T01–T03 e T06 | O prefixo identifica 5.1 em todos os 14 Blends. O autor mede frames em GPU RTX e usa compositor e propriedades da versão, além de PBR e texturas grandes | Abrir uma fixture própria em versão suportada, com perfil isolado e autoexec desligado. Medir primeira abertura, duas câmeras, frames frios/aquecidos, volumetria/partículas reduzíveis e picos de RAM/VRAM. Não contar fps do filme como fps do viewport |
| Unity 6000.5.9f1 · T04 | O Windows é alvo dos três players. Astra registra média de 59,30 fps na captura com p99 de 26,56 ms. Fable relata 60 fps limitado; os números acima do limite em outros cenários são de outra configuração. A captura Astra usa NVENC no fluxo relatado | Conferir driver/feature level e D3D11/D3D12 em build próprio, sem executar os binários de terceiros. Usar encoding CPU se necessário. Medir simulação, render e captura separadamente. Comparar carga de lotes/corpos, não só vídeo |
| Three.js/WebGL2 · T01, T05, T07, T08 | Pacotes de HTML e fontes editáveis. Three.js 0.187.0 pinado para Astra/Fable no recorte npm, e r172/r174 no Neon. Playwright/esbuild e, em algumas rodadas, sharp, glTF Transform e meshoptimizer cumprem tarefas de build ou derivação. Os casos usam ANGLE/RTX; Fable T08 admite um frame de 122 ms apesar das médias altas | Cenas próprias em Edge/Chrome no adaptador Radeon real, 1080p e 720p, do primeiro frame ao idle/máxima carga. Medir p50/p95/p99, pior frame, draw calls, triângulos, texturas e texturas/meshes desalocados após 10 trocas. WebP, meshopt, bloom e assets inline precisam de fallback medido |

Metas iniciais na bancada Lia Ryzen 5 5500/16 GB/RX 580 8 GB. Rodar uma carga pesada por vez, três repetições de 120 s após warm-up e uma janela de 15 min para retenção e troca. Propor 16,67 ms p95 a 60 Hz ou 33,33 ms p95 a 30 Hz conforme o perfil. Registrar VRAM dedicada e compartilhada, RAM de processo e sistema, perfil e largura de banda, backend/driver, resolução e custos de decode/upload. Fazer um run de lógica sem GPU, um teste de render e uma captura com relógios e recibos separados. Tokens, créditos, wall-clock e tempo ativo usam campos separados. Usar a bancada pareada da missão 07 para autoria, com escalação de esforço só quando um defeito persistir. [Protocolo anterior](https://github.com/BloomRX/Lia-Research/blob/89758bc587255679249c78eb2e37644987984fb3/cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md)

## 11. Direitos e proveniência

| Artefato | Evidência no ZIP | Tratamento |
|---|---|---|
| Código dos projetos, relatórios e prompts | Nenhuma licença geral localizada no diretório central. Metadados ISC em três package.json amostrados, UNLICENSED no T07 Astra, além de manifests sem campo. T01 Astra traz NOTICE e T05 Astra traz Three-LICENSE | Separar escopo de cada metadado e aplicação. Referência documental e técnicas para implementação independente. Não incorporar o pacote ou derivar conteúdo sem cadeia verificável |
| Dependências | Texto MIT do Three.js e OFL 1.1 para fontes Cinzel/Manrope no NOTICE de T01 Astra. Locks registram versões e avisos próprios. Unity players incluem assemblies, solver e licenças de plataforma a conferir. Biblioteca Blender tem termos próprios | Conferir cada licença/provedor no pin e emitir notices/SBOM de dependências escolhidas separadamente, sem atribuir MIT a uma cena, jogo ou mídia |
| Seeds, referências, texturas e mídia | T01 relata Higgsfield/Tripo P2; T02 tem seed Tripo H3.1 em inputs e Camaro, marcas e referência de design. T03 usa fotografias históricas e fact sheet, com distinções de status inclusive referência Getty e prints institucionais. T05 usa planos e referências históricas e texturas variáveis. T06 recebe conceitos. T07 herda T01 e inclui looters e derivações. T08 varia entre geração de mídia e texturas procedurais | Download aberto e geração por ferramenta não garantem licença de produção. Tratar design, marca, fotograma, peso, fonte, texturas, música, ferramenta, output e pacote separadamente. Em jogos e demos do SDK, usar assets próprios/autorizados |
| Binários e builds | Unity executáveis/assemblies, scripts de build e empacotadores locais, relatórios referenciam logs e evidências que nem sempre estão no ZIP | Leitura inerte e códigos simuladores allowlisted em VM. Execução e eventual distribuição de derivados dependem de proveniência revisada e gate próprio |

Somente o inventário, os hashes, o script de verificação e os registros derivados dos testes integram o acervo documental. Direitos de reutilização continuam pendentes no nível de cada artefato. [Termos do Three.js](https://github.com/mrdoob/three.js/blob/dev/LICENSE) · [Licença Blender](https://www.blender.org/about/license/) · [Matriz de direitos da Lia](https://github.com/BloomRX/Lia-Research/blob/89758bc587255679249c78eb2e37644987984fb3/data/inventory/license-matrix.tsv)

## 12. Transferência priorizada para os componentes existentes

| Prioridade · missão 07 | Componente que recebe a melhoria | Ação e oráculo |
|---|---|---|
| P0 · AV0/AV2/F02 | **Lia Forge**, editor de movimento, retarget, exportador VRMA e auditor de deformação. **Lia Avatar 3D**, etapa de avaliação de clipe | Acrescentar à fixture existente um manifesto de clipe pai/derivado, sockets de contato e teste em coordenada mundial. Usar um quadrúpede próprio em GLB para validar skin/clipe e um humanoide separado para VRMA. Reabrir em dois consumidores e registrar exatidão, drift, tempo, reparo e extensão. Os defeitos de carga e a regressão VRM de AV2 vêm primeiro. |
| P0 · AV1/AV4 e F03 | **Lia Avatar Core**, relógio, eventos e scheduler já propostos | Usar o caso T08 como inspiração para fixture própria determinística. Verificar step fixo, ordenação dos eventos, resultado após scrub, degeneração e retomada. Gravar estados/resumos compactos e comparar replay sem renderer. Fora do Core ficam jogo, cenas, partículas e visual. [Handoff Avatar](https://github.com/BloomRX/Lia-Research/blob/89758bc587255679249c78eb2e37644987984fb3/cross-project/lia-avatar/HANDOFF.md) |
| P1 · F01/F08 | **Forge**, fluxo Blender, Asset Bank e QA visual. **Studio**, admissão de recurso e rota UE | Transferir do T02 o QA por peça e do T03/T05 o mapa dimensão↔evidência. Fixture pequena de três peças em um interior próprio, com plano, órbita, limites e três falhas injetadas. Validar escala, erro bidirecional, abertura, alinhamento, UV e reimportação em artefato descartável. Técnica independente, sem retrabalho do radar, plugin ou ferramentas pagas. [Admissão Studio](https://github.com/BloomRX/Lia-Studio/blob/c653bb5494a84b42bab8d6c1fcd2431370bbfff2/app/lia/resource_admission.py) |
| P1 · F05 | **Forge** VFX/flipbook e **Project Arcane**, arena Godot existente como consumidor posterior | Comparar um emitter próprio com seed/tempo explícitos, LOD, flipbook e renderer da arena. Testar 1/10/20 emissores, início frio, volta no tempo, áudio e cue/replay sem GPU. Controlar alfa, overdraw e VRAM. A prova fica em fixture isolada. |
| P1 · C02/C03/C04 | **Studio**, orçamento/telemetria e execução supervisionada. **Agent Hub**, grants, envelope de capacidade e recibos existentes | Conferir se o recibo distingue snapshot ou final, modelo/esforço, input/cache/output, tempo ativo/parede, mídia, pipeline, SHA dos artefatos e estágio da evidência. Teste negativo com retry após quota, log ausente ou duplicado e ETag novo. Adaptar o contrato existente e transportar manifestos, não payloads de gigabytes. Não liberar plugin no Studio. [Orçamento](https://github.com/BloomRX/Lia-Studio/blob/c653bb5494a84b42bab8d6c1fcd2431370bbfff2/app/lia/agent_budget.py) · [Supervisão Hub](https://github.com/BloomRX/Lia-AgentHub/blob/c2676a94f06ab91e66135233f892f613389c45a6/docs/architecture/SUPERVISED-EXECUTION-V1.md) |
| P1 · C01/C02 | **Alethe**, fila persistente/inventário de tentativas do Lia-Project | Propor caso de teste de retomada com cutoff, dedup por resposta e idempotência por tentativa, com captura concorrente e histórico de falha preservado. Locks de GPU, stop/timeout e limpeza pertencem ao runner atual. A #75 foi observada aberta no head histórico bb7153e. A conferência documental posterior observou b985150e279a6075227c254428d79a9b146b01c1, sem novo aceite funcional. Não antecipar estado ou autorização de merge. [Fila Alethe #75](https://github.com/BloomRX/Lia-Project/pull/75) |
| Pós-gates · C03/F05/F08 | **Relatos**, arquitetura UE 5.9 e inventário de assets, via Studio | Depois da homologação de fixture UE descartável, adaptar uma peça de cenário própria para teste de medida, ponto de interesse, colisão e importação de materiais. Aceite artístico em separado. O jogo e o roadmap mantêm o seu fluxo. |

Ordem sugerida. Primeiro contratos e oráculos em arte própria, avançando apenas em frentes cuja base e autorização já estejam liberadas. Depois a prova curta de preservação rig/clipe e a fixture de inferência de cena. Só então portar procedimentos de VFX e testar consumidores reais. O catálogo, a fila e os adapters existentes são os destinos. A investigação não abre um novo produto, não altera C2/C3, não reabre o radar de 44 candidatos e não decide a implantação da missão 07. [Fechamento por diferenças](../../audits/MISSAO-07-FECHAMENTO-2026-12-13.md)
