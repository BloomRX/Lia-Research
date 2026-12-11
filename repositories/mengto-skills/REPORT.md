# Meng To — autoria espacial, produção de assets e revisão de níveis

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-055` |
| Nome | `MengTo/Skills` e inventário dos repositórios públicos do autor |
| Tipo | repositório de skills, exemplos e demonstrações com inventário adjacente |
| Fonte oficial | https://github.com/MengTo/Skills |
| Responsável | Meng To |
| Categoria | autoria de ambientes, level design, mídia e workflows de agentes |
| Projetos beneficiados | Forge, Studio e Agent Hub (P0). Desktop e Design Foundation (P1) |
| Versão analisada | `main@7064d61dc9e1df72e561bff9f7d3d4b039b22a86` |
| SHA completo | `7064d61dc9e1df72e561bff9f7d3d4b039b22a86` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · Git e API conferidos |
| HEAD atual | `7064d61dc9e1df72e561bff9f7d3d4b039b22a86` |
| Upstream conferido | 2026-12-11 · snapshot fixado |
| Licença | MIT (CONFIRMED na raiz de Skills). Mídia, dependências e serviços por fonte e termos próprios |
| Estado da pesquisa | PARTIALLY_TESTED |
| Resultado de execução | LOCAL_TESTS_PASS |
| Recomendação | **ADAPT** · adaptar contratos, verificadores e padrões em componentes Lia existentes |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-11 |
| Última verificação | 2026-12-11 |
| Próxima revisão | 2027-03-11 |
| Confiança | Alta para metadados, código e fixtures testadas. Parcial para UX em site hospedado, declarações do autor e compatibilidade de outros motores |

## 1. O que aproveitar

O caminho de maior valor é editar a mesma planta estruturada que alimenta a geometria e a revisão do nível. O Forge pode produzir um documento com unidades, identidade de cada parte e versões. O Studio pode verificar se o espaço exportado funciona no motor de destino. A demo Kyoto inspira a revisão por câmera, a leitura da planta e a transição para 3D. A conversão de uma imagem de planta, a autoria e os gates de jogo são problemas próprios, com provas distintas.

O documento de integração deve conservar [DR-0024](../../decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md), [DR-0025](../../decisions/ACCEPTED/DR-0025-MOTOR-PROPRIO-DO-FORGE.md) e as [missões em curso](../../audits/TRANSFER-PACKAGE-2026-12-11.md#5-complemento-meng-to--autoria-de-ambientes). A transferência abaixo propõe extensão nos mesmos componentes, com Relatos e Project Arcane como consumidores opcionais após a pausa.

## 2. Inventário do ecossistema

O perfil e duas consultas do GitHub conferiram **29 repositórios públicos**, com dois forks identificados e segunda página vazia. Foram consultados os READMEs, a existência de `LICENSE` na raiz e o commit de referência de cada um. A lista explica o que é código, protótipo, distribuição de binário, serviço, material didático ou acervo de skills. O índice do Lia Research na base auditada não tinha registros de MengTo ou ThreeUI. [29 repositórios e classificação](../../data/inventory/mengto-repositories.tsv) · [Perfil](https://github.com/MengTo?tab=repositories)

Em Skills, a árvore fixada tem **2.383 caminhos rastreados**, **289 arquivos SKILL.md em 12 categorias** e **2.349 caminhos sob as skills**. O inventário registra individualmente referência, script, teste, demo HTML, mídia, manifesto, licença local, links, imports detectados e tecnologias mencionadas. Há **179 skills com algum HTML**, **46 com scripts ou exemplos sem HTML** e **64 instruções sem código identificado por esse critério**. A presença de HTML indica superfície executável potencial. Há 163 `index.html` em árvores de demo e três skills com fontes de teste identificadas por nome. A listagem `DEMOS.md` é editorial e pode divergir da árvore. Os imports e ferramentas declaradas orientam triagem, com dependências dinâmicas ainda sujeitas a inspeção. [289 skills](../../data/inventory/mengto-skills.tsv) · [Gerador](inventory.py) · [Demos](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/DEMOS.md)

| Famílias | Contagem | Triagem |
|---|---:|---|
| Web design, UI e ilustração | 117 + 8 + 15 | P1, com P0 para interação espacial, referência e inspeção |
| 3D, game development e combate | 43 + 43 + 7 | P0, uso como referência de autoria, QA, rigs e gameplay |
| Codex e workflow | 20 + 5 | P0, aplicar seleção, brief, captura e revisão quando houver lacuna |
| Vídeo, filme procedural e mídia | 12 + 9 + 7 | P1, com revisão de câmera e produção de assets em P0 |
| macOS | 3 | P2 para o destino Windows |

## 3. Autoria de nível e gameplay

| Skill | Mecanismo verificado em código ou documentação | Transferência e limite |
|---|---|---|
| [3d-floorplan-intro](https://github.com/MengTo/Skills/tree/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/3d/3d-floorplan-intro) | As referências compõem Canvas de planta à escala da cena, coordenadas mundo → papel, dobradiças e revelação por fases | Gerar a mesma projeção de cima e vista 3D a partir de IDs estáveis. O exemplo visual parte de geometria já definida e não demonstra reconhecimento de plantas arbitrárias |
| [scroll-3d-scene-tour](https://github.com/MengTo/Skills/tree/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/3d/scroll-3d-scene-tour) | Keyframes por capítulo, spline, interpolação de horário, orbitar e retornar, transições sem carregar mídia a cada frame | Percurso reproduzível nas revisões e troca planta → câmera. A câmera de inspeção tem trilha distinta do movimento do jogador |
| [author-game-levels](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/author-game-levels/SKILL.md) | Um plano de gameplay, dados de geometria e colisão separados, clearance, zonas, gates e estado verificável | Brief de blockout e testes de percurso positivo/negativo no consumidor, mantendo autoridade do motor |
| [build-game-map-editor](https://github.com/MengTo/Skills/tree/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/build-game-map-editor) | Relato de Vesperfall com documento versionado, rascunho reversível, identificadores, canvas de inspeção, export e revisão antes de write-back | Projeção de uma revisão no Forge/Studio. Código integral do editor de produção não recuperado nesta fonte |
| [build-ultra-realistic-game-interiors](https://github.com/MengTo/Skills/tree/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/build-ultra-realistic-game-interiors) | Notas Nocturne Hotel com blocos percorríveis, desgaste por material, luz motivada, áudio e detalhe na distância do jogador | Primeiro medir escala e percurso. Adicionar material e iluminação por comparação de cenas. Capturas autorais são evidência visual declarada |
| [design-an-environmental-mystery](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/design-an-environmental-mystery/SKILL.md) | Pistas físicas, separação entre descoberta e palpite, teste de todos os lados do gate | Codificar fluxo de pista no consumidor com tags e estados. Ensaiar caminho normal, palpite indevido e recarga em fixture |
| [build-game-camera-controls](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/build-game-camera-controls/SKILL.md) | Limites, seguir, transição, oclusão, lock-on e controle de shake separados do input | Testes com câmera presa, bloqueio de parede, troca de alvo, teclado e zoom. Transferir comportamento e casos, mantendo engine responsável pela execução |
| [3d-modular-buildings](https://github.com/MengTo/Skills/tree/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/3d/3d-modular-buildings) | Demo HTML e guia com footprint, vão em coordenadas próprias, fachadas e detalhe por distância | Receita de módulo com encaixes, IDs e unidades. Validação de aberturas e acessibilidade fica com o editor e o motor |

Terreno e vegetação aparecem em `threejs-landscape`, `texture-3d-game-landscapes`, `interactive-topography` e Sylva. Água tem referências `3d-harbour-water`, `3d-ultra-realistic-water` e `3d-underwater-god-rays`. São candidatos para parametrizar seed, densidade, instâncias, distância e material, com testes de custo separados de pathfinding. Brackenmere documenta controles de espada e feitiço, alvo e HUD. Bellwater é exemplo de lógica testável de pesca, cultivo e cozinha. Tideworks traz rota de direção e garagem. Aproveitar sem transportar gameplay, identidade ou conteúdo desses jogos. [Guia de jogos](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/README.md)

## 4. Produção de assets e dependências

- **Personagens e rig.** As rotas estudadas partem de fichas e vistas consistentes, pose neutra e escala. Os exemplos distinguem master de geometria, retopologia ou LOD de jogo, rig e clipes. Conferir pesos, juntas e animação no GLB aberto. O manifesto de `image-to-3d-character` fixa glTF Transform 4.5.1 e Meshoptimizer 1.3.0. Tripo, Meshy e Fil são rotas externas com direitos e custos próprios. O Forge já tem rotas GLB/rig e validação. Priorizar importação sob versão, preservação de pivôs e manifesto com a revisão artística, sem adicionar um gerador obrigatório. [Personagem 3D](https://github.com/MengTo/Skills/tree/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/image-to-3d-character) · [Rig](https://github.com/MengTo/Skills/tree/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/image-to-rigged-character)
- **Materiais, shaders e efeitos.** Madeira, metal, papel, tecido, água e partículas combinam malha/UV com acabamento procedural, luz direcional e composição. Three.js/WebGL e dependências de CDN atendem ao exemplo, com custo de passes separado do motor de destino. Usar cobertura por material, amostra de sombras e distância de câmera em Forge. Medir lotes, draw calls, frame time e memória no Windows/AMD antes de adotar DOF, reflexos ou densidade de vegetação.
- **Alfa, 2D/2.5D e vídeo.** `ink-brush-heading` usa luminância de borda, polaridade automática, recorte e recoloração em RGBA reto. O fundo precisa ser separável. Alfa para lettering, recorte de personagem e matting de cabelo pedem métricas próprias. Canvas/Three.js e relógio de timeline são reaproveitáveis para QA. FFmpeg, Pillow e Blender permitem composição, trim e revisão locais. O arquivo final deve preservar transparência, pivôs, intenção de cor, nomes e direitos. [Ink](https://github.com/MengTo/Skills/tree/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/web-design/ink-brush-heading)
- **Método observado nas fontes.** O autor relata Seedream para referências de personagem e mídia, Tripo/Meshy em geração de malha, Three.js e scripts para composição, e revisão iterativa por capturas de cenas reais. A origem Neuform aparece em 38 `demo/source.json` e exige revisão de conteúdo e ativos. A captura e a reconstrução são etapas distintas. Os tempos, créditos e qualidade dos exemplos hospedados continuam alegações de origem.

Os controles de turnaround são mais transferíveis que a escolha de gerador. Registrar lateralidade, escala, linha de apoio, A-pose e recorte das vistas antes da reconstrução. No rig modular, o teste sugerido para inversão de joelho projeta o deslocamento perpendicular ao eixo quadril–tornozelo e compara o sinal com a direção anatômica calibrada. Para props, medir distância e rotação do socket da outra mão em poses amostradas. São candidatos a oráculos na validação de rig existente. A rodada leu a técnica. A reprodução ainda fica com o mantenedor. [Turnaround](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/game-development/character-turnaround-sheet/SKILL.md) · [Rig modular](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/3d/rig-modular-characters/SKILL.md)

Para filmes e percursos, fixar beats, IDs de plano, frame inteiro e trilha. Uma captura por beat facilita comparar câmera, áudio e luz sobre a mesma revisão. Reusar o relógio do visualizador para exportar quadros e trocar o modo de inspeção. [Filmes procedurais](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/procedural-film/direct-procedural-short-films/SKILL.md)

## 5. Repositórios, sites e demonstrações associadas

| Grupo | Evidência | Valor |
|---|---|---|
| ThreeUI Community | Repositório e pacote `@designcodeio/threeui` v1.2.0 no snapshot. MIT no código da edição Community. O catálogo web tem oferta comercial independente | Comparar inspeção de componentes, parâmetros, variantes e exemplos ao vivo. Revisar direitos de cada mídia e família. [Código](https://github.com/MengTo/threeui) · [Site](https://threeui.com/) |
| Seijaku, Kage e Sublevel Studio | HTML/PROMPT recuperados. Caminhada arquitetônica com horários, tour de templo e lobby com interações, respectivamente. Links de demos anunciados pelo autor | Roteiros de câmera e inspeção. Licença raiz não confirmada nas sondas que constam no inventário. [Seijaku](https://github.com/MengTo/seijaku) · [Kage](https://github.com/MengTo/kage) · [Sublevel](https://github.com/MengTo/sublevel-studio) |
| Towers, Sylva, Complete Shelf, A Long-Expected Party e Sketchbook | HTML e documentação disponíveis conforme a linha do inventário. Há torre paramétrica, vegetação instanciada, interação de leitura, relógio procedural de filme e portfólio web | Estudar técnicas e derivados sintéticos. Direitos de mídia, música, marcas e obra adaptada são separados do código. [Lista fixada](../../data/inventory/mengto-repositories.tsv) |
| Fil, Aura e DesignCode | Fil tem plugin documentado com MCP hospedado e créditos. Aura tem repositório de distribuição macOS. DesignCode é conteúdo e contexto de produção | Referências de canvas e catálogo. As ofertas externas permanecem fora da prova local. [Fil](https://fil.design/docs/claude-code-plugin) · [Aura](https://github.com/MengTo/aura-releases) · [DesignCode](https://designcode.io/) |
| Kyoto Tea-Loft, Vesperfall, Nocturne, Tideworks, Bellwater, Brackenmere, Exuvia, Folvra, Saltmere e Cloud Pass | Exemplos, imagens, skills e notas de autor associados ao mesmo acervo. Os ensaios executados nesta rodada são os descritos abaixo | Registrar demo documentada e distinguir de jogo completo. Verificar fonte, execução controlada e aceitação no consumidor em etapas próprias. [Demos e índice](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/README.md) |

## 6. UX, seleção e eficiência

O acervo separa observação, captura, prompt de reprodução e remix. Capturas de tarefa, isolamento de um componente e evidência do resultado são úteis para review. A Design Foundation mantém autoridade sobre identidade e revisão. Desktop mantém modo de inspeção opcional com fallback 2D, teclado e movimento reduzido. Projeções 3D podem começar pausadas e suspender trabalho quando saem do foco. Revisar trajetos e enquadramentos por preset de viewport, sem importar uma landing page.

| Referência existente | Diferença útil | Uso sem duplicação |
|---|---|---|
| Alethe e lia-agent-orchestration | MengTo descreve uma arte ou operação e fornece referências por skill. A Lia já governa escopo, revisão, custo, autorização e retomada | Catálogo consulta por tarefa e entrega o manifesto e apenas as refs necessárias |
| Gemini DemoLab | Planos de parallax e QA de captura em navegador têm afinidade com tours e composição de camadas. O fluxo de geração exige rota separada | Reusar fixtures de viewports, movimento reduzido, arquivo ausente e contraste. Uma cena 2.5D e um rig profissional têm critérios próprios. [Registro existente](https://github.com/BloomRX/Lia-Research/issues/1#issuecomment-7574264928) |
| Mr. Mak | Acompanha missões e artefatos de trabalho. O acervo MengTo fornece receitas específicas e exemplos enxutos | Continuar com a coordenação existente e compartilhar manifesto com um selecionador, preservando a autoridade do Studio. [Ficha](../mr-mak-workspace/REPORT.md) |
| ArtCraft/PhotoCraft | Editor orientado a operações de assets, seleção e oráculos de borda. Ink oferece um caso complementar de composição por luminância | Reaproveitar testes de alfa/halo, com ordem de camadas e ajustes reversíveis no Forge. [Ficha](../artcraft/REPORT.md) |

Três aplicações imediatas em QA são promissoras. `iterate-until-verified` converte brief em gates com evidência, falha e bloqueio. `workflow-score-to-target` registra a linha de base e os mesmos enquadramentos na revisão, com juízo humano quando o critério é visual. `web-technique-to-skill` isola a técnica em um demo, verifica viewport e movimento reduzido, e registra custo e referência. O Hub pode usar os critérios para selecionar a próxima prova. A Foundation mantém o desenho aprovado e usa arte própria. [Loop de verificação](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/codex/iterate-until-verified/SKILL.md) · [Revisão comparativa](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/workflow/workflow-score-to-target/SKILL.md) · [Demonstrações isoladas](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/agent-skills/codex/web-technique-to-skill/SKILL.md)

Seleção estática medida apenas em `SKILL.md`: **1.987.362 bytes** no conjunto e **40.899 bytes** nas nove prioritárias. A diferença é 97,9% de payload antes de carregar as referências necessárias. Nada nessa conta mede tokens, faturamento ou sucesso do agente. Aceite real exige tarefa/prioridade equivalentes, comparação com leitura atual e revisão de avisos, licenças, falhas e reexecuções. [Leitura seletiva](https://github.com/BloomRX/Lia-AgentHub/blob/00613b87452211ee80aa752c7cb002a9f5d567f2/docs/operations/SKILL-CONTEXT-SELECTIVE.md)

## 7. Experimentos e evidência reproduzível

| Prova | Resultado observado | Limite |
|---|---|---|
| Planta estruturada e revisão | Seis casos. A parede foi de X=5,0 a X=5,5 m. A mesa manteve posição manual, o material da parede permaneceu e a estante ancorada preservou seu offset local ao se deslocar 0,50 m. Edição órfã e objeto dentro da parede produziram diagnósticos e bloquearam exportação. Duas compilações byte a byte idênticas | Um pavimento, salas retangulares, caixas e revisões por ID, sem extrair planta raster, importar edições da malha de volta ou resolver conflito automaticamente |
| Godot 4.7.2 headless | Quatro glTF reabertos com 14–15 nós de malha posicionados como no recibo, duas câmeras e uma luz. Cápsula de 0,60 m aceitou as rotas base/revisada com 31 pontos e bloqueou abertura de 0,45 m e porta fechada. Varredura por corrente de segmentos no resultado positivo | Colisores de caixas compilados do documento. Sem NavMesh nativo, iluminação renderizada, controle de usuário ou build de jogo |
| Blender 4.3.2 headless | Importou a revisão com 14 objetos com atribuições de material conferidas pelo recibo, duas câmeras e uma luz | Foco em identidade de objetos e metadados, sem validar estética ou todos os formatos |
| Aceites antigos G2-1 | O oráculo anterior confirmou 5/5, 5/0 e 0/0 células (grade/física). Dois PNGs de borda foram decodificados no Godot e os SHA-256 RGBA8 bateram | Importador editorial de textura e execução Windows/GPU ficam pendentes |
| Código do autor | **9/9** testes puros de Bellwater em Node 24.24.0. Extrator Ink em Pillow 13.0.0 aprovou duas polaridades, manteve 208 pixels semitransparentes por placa sintética e recusou uma placa vazia | Três regras de simulação e duas placas sintéticas. Outros demos, provedores e qualidade em produção não foram homologados |

[Reprodução](../../cross-project/forge-engine/experiments/plan-to-level/README.md) · [Resultados e hashes](../../cross-project/forge-engine/experiments/plan-to-level/resultados.json) · [glTF sintético revisado](../../cross-project/forge-engine/experiments/plan-to-level/revised.gltf) · [Sonda Ink](ink_probe.py)

## 8. Matriz de aproveitamento e complementos aos mantenedores

| Prioridade | Resolução e componente existente | Handoff e aceite |
|---|---|---|
| P0 · Forge / Engine | Adaptar a planta tipada à autoria de cena, às operações determinísticas de malha, catálogo, materiais, revisão e exportação GLB. Checar IDs/medidas antes de reconstruir | Complemento M1 após o gate da candidata atual e reabertura GLB. Entrada versionada → sólidos, orifícios e assets → diff preview → pacote exportado. Preservar escala, ID, material, pivô e edição por sala. Falha de órfão/colisão impede promoção. Fixture de 2 cômodos primeiro |
| P0 · Studio | Reusar tarefas, workspace de projeto, recibos, inspeções e o adaptador de motor do projeto | Complemento Studio, após reaproveitar a homologação de contas e gates. Rodar QA do mesmo snapshot importado, comparar percurso, transição, bloqueio, clareza de pista e rollback. Exportar recepção e divergências ao Forge. Sem segundo editor de geometria ou orquestrador |
| P0 · Agent Hub | Catálogo, pins, dependências, seleção e registro de licença existentes | Oferecer as nove entradas e suas refs declaradas como índice de descoberta. Selecionar só as necessárias, manter origem/licença e evitar execução de scripts por leitura. Medir chamadas, bytes, erros e reexecuções, além dos tokens realmente disponíveis |
| P1 · Desktop | Visualizadores e controles de acessibilidade existentes | Painel sob demanda com viewport limitado, rótulo textual, teclado, pausa e snapshot. Liberar memória da cena ocultada e medir tempo/VRAM na RX 580 |
| P1 · Design Foundation | Handoff Stitch, tokens e revisão sob V1.2.0-FROZEN | Referências Ink, variantes e reenquadramento como técnicas. Provas WIDE/COMPACT, contraste, foco, movimento reduzido e retorno da inspeção. Aprovação visual por superfície e revisão |
| Consumidores de teste | Fixtures neutras antes dos jogos | Relatos e Project Arcane continuam pausados. Jogos podem homologar o pacote depois de autorização e gate no produto que o gera |

## 9. Portabilidade e evolução do ambiente

O contrato candidato contém `unit=m`, `axes`, `schemaVersion`, `revision`, `sourceHash`, `entityId`, `room/edge/span`, classe de collider, pivô e âncora, overrides por ID, estados de portais, dependências e direitos. O pacote transporta glTF/GLB, recibo de geometria e semântica, além de trajetos e presets de luz. A importação mantém estes dados rastreáveis em vez de inferir jogabilidade de triângulos. A revisão é um diff entre a planta aprovada anterior, o documento regenerado e os overrides. Apresente dependência órfã e conflito espacial para resolução humana.

| Alvo | Interface proposta | Verificação |
|---|---|---|
| Godot | glTF importado, reconstrução de colisores e navegação do runtime | Importador e cápsula em Linux passaram. Adicionar `NavigationRegion3D`, bake por tamanho de agente, import editor e percurso dirigido em Windows. [Navigation Mesh](https://docs.godotengine.org/en/stable/tutorials/navigation/navigation_using_navigationmeshes.html) |
| Unreal | Importar geometria pelo importador suportado. Conversão de metros para cm e eixos no adaptador. Colisão e navegação sob responsabilidade da engine | Comparar bounds, pivô de porta, blocker, build e PIE do mesmo cenário sintético. Controle da revisão pelo Studio e Unreal MCP autorizado. Teste no Windows/UE, sem operar em repo de jogo pausado. [Navigation System](https://dev.epicgames.com/documentation/en-us/unreal-engine/navigation-system-in-unreal-engine) |
| Unity | Definir importador glTF versionado no alvo e mapa de collider/âncora | Verificar GameObjects, escala, materiais, collider e caminho do agente via AI Navigation em cena isolada. [AI Navigation](https://docs.unity3d.com/Packages/com.unity.ai.navigation%402.0/manual/index.html) |
| Forge | Usar próprios documentos, revisões, receitas e editor. Exportadores são consumidores do snapshot | Aplicar adaptador ao domínio existente. Testar idempotência, preservação de edição, conflitos e round-trip antes de promover esquema |

A próxima expansão valida paredes inclinadas e dois pisos após o corte ortogonal. Depois acrescentar escada, portais condicionais e regras de interação só quando o consumidor provar as transições. Materiais, vegetação e água avançam com orçamento por passe, resolução, estabilidade e alternativas de qualidade. Compare p50/p95 de frame time, RAM, VRAM, custo de draw calls e tempo de importação sob a mesma câmera. A homologação tem como alvo Windows, Ryzen 5 5500 e RX 580 8 GB. Esta rodada comparou comportamento nativo headless em Linux.

## 10. Direitos, custo e decisões

O MIT da raiz autoriza estudar e adaptar software de Skills, preservando avisos em partes copiadas. Licença de HTML, JS vendorizado, fontes, screenshots, som e modelos exige checagem por arquivo antes de redistribuição. Há avisos locais de Three.js e fontes no inventário. Os repositórios visuais sem confirmação de licença ficam como referência de técnica. Os assets e provas da Lia nesta rodada são sintéticos e próprios. Não houve credencial, assinatura adicional, API externa nem conteúdo definitivo de jogo. [MIT no pin](https://github.com/MengTo/Skills/blob/7064d61dc9e1df72e561bff9f7d3d4b039b22a86/LICENSE) · [Política Lia](../../governance/LICENSE-AND-PROVENANCE-POLICY.md)

As etapas locais são edição do JSON, geometria, colisão, grafo, export, alfa, montagem e testes. Antigravity pode executar trabalho local com ferramenta e perfil já aprovados. Reutilização da assinatura exige conferir quota e bloqueio de créditos extras, conforme os termos vigentes. Nano Banana 3 pode fornecer referência visual e variações de concept no plano existente quando a conta mostrar disponibilidade. Não acionar rota de API ou Fil, Tripo, Meshy, Seedream, Higgsfield e complementos pagos dentro deste ensaio. Aprovar formato, importadores, redistribuição ou novo serviço só após os gates correspondentes. [Configuração Antigravity](https://antigravity.google/docs/settings/) · [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)
