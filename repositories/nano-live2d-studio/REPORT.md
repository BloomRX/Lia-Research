# NanoLive2D Studio — investigação P0 de autoria e execução de personagens 2D

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-059` |
| Nome | `Return7-T/nano-live2d-studio` |
| Tipo | Repositório público WebGL2, React, Electron e serviço opcional de geração |
| Fonte oficial | https://github.com/Return7-T/nano-live2d-studio |
| Responsável | Return7-T e NanoLive2D Studio Contributors |
| Versão analisada | Revisão de 2026-12-11 fornecida pelo solicitante |
| SHA completo | `ca352758f5fc292deae8e3564612df1d5452d144` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · pin fornecido pelo solicitante e confirmado no Git remoto |
| HEAD atual | `ca352758f5fc292deae8e3564612df1d5452d144` |
| Upstream conferido | 2026-12-13 |
| Categoria | Rig parametrizado, troca PSD, autoria assistida e runtime de avatar 2D |
| Projetos beneficiados | Lia Forge e Lia Desktop (Lia-Project) |
| Licença | MIT na raiz para o código coberto. MediaPipe separado. Direitos de presets, mídia e origem de formulações compartilhadas em aberto |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **REFERENCE_ONLY** · investigar primitivas por implementação própria no motor existente após os gates do piloto |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-13 |
| Última verificação | 2026-12-13 |
| Próxima revisão | 2027-01-13 ou antes de qualquer ensaio de integração |
| Confiança | Alta para os caminhos de código lidos e a identidade dos binários amostrados. Qualidade visual, generalização e desempenho pendentes |

## 1. Parecer P0

A arquitetura mostra um caminho para executar personagens em camadas com WebGL2, rastreamento facial local e voz. O pin liga a maior parte da deformação de rosto, costuras e física a papéis específicos e a landmarks frontais. O primeiro critério para Forge é reproduzir o fluxo com arte própria e um rig explícito em personagens de topologias distintas. Para Desktop, o critério é executar um rig 2D opcional pelo Stage atual e repetir os controles VRM. A prioridade P0 é documental. C2/C3 seguem os gates já definidos, e os DRs continuam sendo a fonte de autoridade. [Árvore auditada][nano] · [DR-0024][dr24] · [DR-0025][dr25] · [Roadmap vigente](../../RESEARCH-ROADMAP.md)

O empacotamento declara a versão de projeto 1.0.0, scripts Vite/React para web, Electron para Windows e macOS e um servidor Express ou Cloudflare Worker opcional. Em 13/12, a API do GitHub mostrava repositório ativo, uma issue aberta e nenhuma release. O SHA auditado não traz suíte de testes, CI ou binário de release. O anúncio de 60 FPS e 38 camadas ajuda a delimitar a demonstração. Compatibilidade, atualização e custo permanecem perguntas de execução. [Scripts][package] · [Issues][issues] · [Releases][releases] · [README][upreadme]

## 2. Núcleo e especializações do avatar

| Recurso | Implementação observada | Limite de generalização e controle |
|---|---|---|
| ArtMesh | Grade triangular UV por parte, com densidade configurável. O código amostra alfa, expande células ocupadas para preservar a borda e monta índices de 16 bits. A CPU atualiza os vértices deformados e o WebGL2 recebe o buffer a cada frame | A grade, UV e descarte de células são reutilizáveis como técnica. O pin oferece uma malha regular, com pouca autoria topológica em torno de pálpebras, dobras e silhuetas complexas. Confirmar recortes finos, vértices invertidos, custo por camada e limite de índices. [Renderer][renderer] |
| Bézier 4×4 | A avaliação bicúbica usa 16 pontos e bases cúbicas nos dois eixos. A grade da cabeça é calculada com landmarks, yaw, pitch e termos cruzados. Papéis diferentes recebem intensidades e transformações específicas | O avaliador é genérico. A montagem da grade pressupõe geometria da face frontal. A árvore analisada oferece controles de calibração para esse rig. Hierarquia de deformadores arbitrária e edição livre dos 16 pontos ficam por demonstrar. [Renderer][renderer] · [Inspetor][inspector] |
| Rotação | A função de rotação 2D opera em torno de um pivô. Cabeça, ombros, braços e acessórios recebem pivôs, pesos e sinais diferentes nos ramos de deformação | Isolar rotação e composição com warp como primitivas. Pivôs semânticos, herança e precedência precisam ser explícitos e editáveis no Forge. [Renderer][renderer] · [Tipos][types] |
| Parâmetros e keyforms | `RigParams` reúne pose e controles faciais. O inspetor oferece pad com posições discretas. `keyformOffsets` guarda deslocamento X/Y e escala nas quatro direções. O runtime soma contribuições cardinais e multiplica a translação por um fator diagonal de 1 a 1,12. A escala usa apenas a soma ponderada | Quatro posições cardinais, termo diagonal e transferências por papel compõem a aproximação observada. A validação de uma interpolação autoral de quatro cantos exige quatro estados independentes, denominadores explícitos, continuidade nos limites e recuperação exata de cada canto. [Tipos][types] · [Inspetor][inspector] · [Renderer][renderer] |
| Glue | Pesos por região fazem o pescoço acompanhar a mandíbula. Orelhas, franja, caudas de cabelo e ombros têm rotas próprias de encaixe e compensação de pose | Tratar como estudo de costura procedural. Um Glue autoral precisaria de pares de âncoras ou vértices, espaço de coordenadas, pesos e prioridade entre deformadores. Esses vínculos não são armazenados como grafo no rig do pin. [Renderer][renderer] |
| Máscaras | `clipBy` resolve por ID ou papel. Stencil permite teste normal e invertido. Há regras adicionais por papel para olhos, cílios, franja e sombras | Composição por máscara é genérica. Testar instância com papéis repetidos, alvos ausentes, bordas alfa e custo de limpar/escrever o stencil para camadas recortadas. [Renderer][renderer] · [Tipos][types] |
| Ordem dinâmica | Campos de limiar yaw/pitch e deslocamento em Z mudam a prioridade. A ordem também incorpora exceções para orelha distante, cabelo e outras partes | A mudança discreta pode oscilar no limiar com mocap ruidoso. Ensaiar empate determinístico, histerese, oclusão e continuidade antes de generalizar. [Renderer][renderer] |
| Física encadeada | Doze instâncias `PendulumChain` com segmentos, amortecimento, limites e propagação do movimento entre elos. Os destinos incluem cabelo, ahoge, acessórios, olhos, cílios e braços | O integrador pode inspirar um nó de física. Canais, números e pesos estão ajustados ao avatar. Provar invariância prática de timestep e oferecer mapeamento explicitado no rig. [Física][physics] |
| Expressões e piscar | Presets de expressões e movimentos, mistura com entradas manuais, webcam e áudio. O palco ajusta o piscar automático conforme a fonte ativa e a configuração | Os visemas, estados das pálpebras e grupos de boca pressupõem partes compatíveis. Testar arbitragem e retorno ao neutro na troca de fonte. [Presets][presets] · [Stage][stage] |
| Lip sync | Web Audio usa FFT 512, nível RMS, bandas espectrais e heurística para escolher vogais A/I/U/E/O e boca fechada. Funciona por microfone ou arquivo | Gera candidatos de abertura/visema por evidência acústica. Contrastar com transições de vogal, fala em português, sibilantes, música e silêncio. A inferência disponível é espectral, sem alinhamento por fonema. [Áudio][audio] · [Stage][stage] |
| MediaPipe | `face_landmarker.task` e WASM locais, modo vídeo de uma face, tentativa de GPU com fallback de inicialização por CPU, suavização One Euro. A matriz facial fornece rotações e os blendshapes alimentam um subconjunto de controles | Yaw, pitch e roll úteis são limitados no código a ±30°. Movimento vertical inclui estimativa de nariz. Os valores sintéticos de confiança e o FPS exibido não substituem ensaio de perda, latência e precisão. [Rastreador][tracker] · [Stage][stage] |

O catálogo de papéis, âncoras e expressões parece suficiente para a família de avatares usada na demonstração. Para personagem humano assimétrico, sem olhos humanos ou em semiperfil, a precisão de landmarks padrão, a regra de espelhamento e os vínculos por papel são as hipóteses de maior risco. Uma camada `custom` consegue entrar no modelo. Ela precisa de um binding para participar das deformações anatômicas. Uma única imagem frontal também precisa de conteúdo amodal desenhado nas regiões descobertas pelo movimento. [Tipos][types] · [Renderer][renderer] · [Kit PSD anterior](../still2rig-psd/REPORT.md)

## 3. Autoria manual, agentes e persistência

- **Autoria manual.** O editor permite manipular partes no inspetor, calibrar landmarks e ajustar elementos de cabelo, recorte e ângulos. Os keyforms do pad e as heurísticas do renderer delimitam os graus de liberdade. O código observado é base para avaliar operações específicas de autoria. A edição de topologia, Glue por seleção de vértices e grafos de deformer ficam a cargo de um eventual desenho no editor existente. [Aplicação][app] · [Inspetor][inspector] · [Stage][stage]
- **Autoria por agentes.** O pin expõe arquivos estruturados de rig e serviços para decomposição e landmarks. A árvore consultada não traz um contrato de edição transacional por agente com validação e histórico. Para Forge, propor preview de diff por revisão, operações tipadas sobre identificadores estáveis, validação de referências e reversão no editor atual. O agente pode propor recorte, pivô, vértices, keyforms e encaixes. A revisão visual confirma alinhamento, silhueta e áreas ocultas. O Agent Hub só seria relevante depois que essas operações existirem no Forge. [Árvore][nano] · [Serviço][server] · [Layer2D Agent Guide][l2dagent]
- **Importação PSD.** O leitor percorre a árvore de grupos, extrai camadas raster e atribui papel por heurística de nome. Usa pivôs e landmarks iniciais heurísticos. Clipping por papel depende da resolução no renderer, com risco de ambiguidade em papéis repetidos. Preservação de grupos, máscaras PSD complexas, objetos inteligentes, efeitos, texto e perfis de cor requer testes próprios. IDs gerados de posição e papel limitam estabilidade ao reordenar camadas. [Arquivo de rig][archive] · [Renderer][renderer]
- **Exportação PSD.** O compositor grava camadas RGBA de 8 bits ordenadas por Z, com nome, posição, visibilidade, opacidade e indicação de clipping. Keyforms, pivôs, dinâmica, alvo/inversão da máscara e bindings sobrevivem apenas por formato de rig compatível ou sidecar. Provar a abertura em editor independente com transparência, bounds e composição de referência. [Arquivo de rig][archive]
- **ZIP e histórico.** O exportador grava `nanolive2d/v1`, `rig.model.json`, PNGs e, se disponível, fonte. A importação aceita `rig.model.json` ou `rig.json`, preenche defaults e pula imagens ausentes sem validar o valor de `schema`. `komarig/v1` aparece no comentário de compatibilidade. IndexedDB mantém modelos do histórico. As calibrações auxiliares têm estado próprio no aplicativo. O recibo Forge deve validar esquema, versão, hashes, presença e identidade por camada, limites descomprimidos e referências, além de testar round-trip do sidecar e revisão de entrada. [Arquivo de rig][archive] · [Histórico][history] · [Aplicação][app]

## 4. Partes de Google Flow ou de agentes sem API Gemini paga

O caminho de decomposição, landmarks e regeneração do Nano usa chaves e chamadas Gemini conforme servidor e cliente. O conector tem tratamento explícito para exigência de conta faturada e limites RPM/TPM. Os identificadores de modelo no código não comprovam disponibilidade ou franquia. O caminho de importar PSD/ZIP, executar renderer e usar MediaPipe local aceita partes existentes. A estação de autoria proposta pode receber PNG RGBA ou PSD do usuário, do editor ou de agente com geração local/autorizada. Testar com as mesmas partes manuais primeiro. A geração deixa de ser uma pré-condição do render e do rig. [Servidor][server] · [Conector Gemini][gemini] · [Cliente][apiclient] · [Worker][worker] · [Arquivo de rig][archive]

1. Gerar ou desenhar referências próprias e escolher uma vista neutra com canvas, perspectiva, escala e paleta fixos. O Flow pela interface oficial pode fornecer referências quando a conta e a região tiverem disponibilidade dentro da franquia já existente, sem compra de créditos ou fallback pago. Conferir termos e permissões do material de entrada e da saída caso o resultado seja usado. [Créditos do Flow][flow] · [Termos de IA generativa][flowterms]
2. Separar partes em camadas no editor existente ou por agente autorizado. Produzir oclusão amodal atrás de franja, olhos, queixo, gola, braços e acessórios. Registrar origem, autoria ou ferramenta/modelo e versão quando disponível, permissões, hash da fonte, transformações e hash de cada parte.
3. Validar canvas e alinhamento de landmarks, part IDs, bounds, alfa e áreas ocultas. Reprovar mudanças involuntárias de identidade, escala ou orientação. Só comparar vistas como candidatos de referência e reconstruir partes inconsistentes. Importar pelo PSD ou pelo contrato de camadas existente do Forge. O ensaio pode ser integralmente offline, com PNGs próprios e poses sintéticas. [LR-FORGE-025](../still2rig-psd/REPORT.md)

A página pública do Threads descreve uma grade de referência 5×5 com ângulos até ±60° e Nano Banana 3 auxiliado por agente. É relato de método e pode motivar a seleção de vistas. A amplitude útil do rig analisado e a consistência multivista ainda requerem teste. As três referências de X retornaram HTTP 403 na consulta pública, e seu conteúdo segue sem verificação. [Threads][thread] · [X Return7][x1] · [X CheersElflin][x2] · [X MarkBaii][x3]

## 5. Comparação com as referências

| Projeto e base | Diferença de interesse para Lia | Licença e proveniência |
|---|---|---|
| Layer2D · `c9938ee` | Studio local com edição de warp/lattice em keyforms e runtime WebGL2. `layer2d/v1` em ZIP tem contrato, hashes e ferramentas de autoria/QA para agente. É a referência mais direta para contratos de rig editável e validação visual automatizada | MIT em raiz e player e grant explícito do README para Test Signal e FX incluídos. Um aviso próprio cobre Keshin2D. Considerar a galeria do site em separado. [Código e formato][l2d] · [Licença][l2dlicense] |
| Mixel Toolbox · `f520842` | Avaliar como referência de player/tracker, troca de pacotes, estágio e CLI/MCP. O importador tem conversores explícitos de pacote. O decompositor local por silhueta pode montar até cinco partes grosseiras sem chave. É um controle útil para recorte inicial, com a face em uma peça única. O README anuncia integração com .mixelpet e as métricas das cartas de vitrine seguem como alegações do mantenedor | MIT na raiz. Os avisos nomeiam material de LangCore e KomaRig, com versão LangCore por confirmar. A autoria declarada de certas artes demo não esclarece o grant de toda a galeria, presets ou serviços. [Fonte][mixel] · [Decompositor local][mixellocal] · [Avisos][mixelnotice] |
| LangCore · `83af89d` e histórico `b36f71f` | Compara mais diretamente as regras de boca, física pendular, stage e tracking. Oferece Agent Driver, clipes e exportação orientada a PSD/VTS. A ancoragem de lábio citada pelo Nano existe também no renderer histórico MIT | Código auditado de v1.1.0 sob AGPL-3.0-only e arte, rigs e mídia conforme regras CC BY-NC-ND 4.0 descritas na ficha. O pin histórico v1.0.0 traz MIT. Uma compatibilidade funcional ou semelhança com o histórico não resolve a origem de cada módulo. [LR-FORGE-053](../langcore-live2d-studio/REPORT.md) · [Histórico MIT][langold] |
| Still2Rig-PSD · `b5c1bed` | Separa preparação, importação e finalização com recibo. O Research ensaiou o pipeline de camadas e a troca PSD. Usar o padrão de presença e hash do bundle e os testes de oclusão. O renderer vendorizado e o pipeline exigem avaliação própria | MIT e `NOTICE.md` de quatro terceiros. O rigger derivado de Anime2.5DRig tem aviso MIT próprio. Imagens e saídas seguem sua proveniência. [LR-FORGE-025](../still2rig-psd/REPORT.md) |
| Zipzi 2D · `9e43cd3` | Editor nativo, contrato de autoria e SDK dão referência para divisão entre ferramenta e consumidor. Desempenho de Zipzi e paridade de semântica com Nano ficam para ensaios separados | Os avisos separam editor e seus assets sob GPL-3.0-only e SDK MIT no escopo indicado, com exceções de terceiros. Manter escopo por caminho antes de qualquer uso. [Licenciamento][zipzi] · [Avisos][zipzinotice] |
| KomaRig · `cd6d39b` | O README documenta renderer Canvas2D, ZIP `komarig/v1` com PNGs e rig JSON e histórico `komarig-history/v1` separado. A semelhança do arquivo é motivo para ensaio por campo. O leitor Nano só busca manifestos de rig na raiz | MIT na raiz. Cada arte importada ou de exemplo precisa de evidência de origem e direitos que cubram a utilização. [Fonte e formato][koma] · [Licença][komalicense] |

## 6. Direitos e identidade de módulos e assets

| Item | Evidência observada no pin | Tratamento na Lia |
|---|---|---|
| Código autoral | MIT com copyright 2026 NanoLive2D Studio Contributors. O pin não inclui arquivo de atribuições específico para o renderer | Referência. Se houver revisão posterior de reaproveitamento, mapear autoria por módulo, preservar o aviso MIT e comprovar a revisão de origem de qualquer trecho compartilhado. [LICENSE][license] · [Árvore][nano] |
| Semelhanças com LangCore | O Nano cita “matching LangCore” no cálculo da borda superior da boca. Lado a lado com o pin MIT v1.0.0, coincidem o coeficiente 0,24, os papéis da abertura, o decaimento em v e a chamada de deformação com pesos 0,76/0,70/0,05. As versões também mostram diferenças no cálculo da curva e nas escalas. A amostra incluiu renderer, física e rastreador em dois pins LangCore. Os arquivos comparados divergem, e o rastreador compartilha trechos e estrutura com ambos | Evidência de relação técnica com uma revisão histórica. Identificar hash, licença e avisos de origem de cada trecho antes de propor cópia. Comparação textual é parcial e não demonstra linhagem completa. [Nano, âncora][mouth] · [LangCore, v1.0.0][langmouth] · [LangCore, v1.1.0][langcurrent] |
| MediaPipe SDK | O lock registra `@mediapipe/tasks-vision@0.10.35` Apache-2.0. A amostra dos três pares JS/WASM em `public/mediapipe/wasm` coincide byte a byte com os arquivos do tarball npm. A integridade SHA-512 do tarball coincide com o lock. A licença declarada também consta no `package.json` do tarball, que não contém LICENSE separado | Os notices devem acompanhar eventual redistribuição. Registrar plataforma, fallback e origem de artefato. [Lock][lock] · [Pacote fixado][npmp] |
| Modelo facial | O `.task` de 3.758.596 bytes coincide com o artefato oficial `float16/1` e tem SHA-256 `64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff`. O contêiner contém três TFLites e metadados de geometria | A igualdade comprova origem dos bytes. A política de redistribuição do modelo deve vir dos termos ou cartão aplicável ao artefato, separadamente da licença do SDK e do texto da documentação. [Artefato oficial][model] · [Guia do modelo][modeldocs] |
| Bibliotecas | O lock declara `ag-psd@28.5.1` MIT, `jszip@3.10.2` MIT ou GPL-3.0-or-later, `electron@45.6.2` MIT e `@google/genai@3.8.0` Apache-2.0. Chromium e demais transitivas têm suas próprias obrigações | Registros de licença do lock são triagem. Caso haja seleção futura, conferir textos e notices nos artefatos exatos e o modo de uso do JSZip. Licença do SDK GenAI não concede direitos sobre as entradas, saídas ou serviço. [Lock][lock] · [Termos de IA generativa][flowterms] |
| Presets e mídias | `public/presets/re7-pro` e `re7-girl` têm PNGs e rigs. Os marcadores de fonte descrevem o método, sem cadeia de titularidade por parte. A árvore tem um LICENSE raiz, e a vitrine tem imagens próprias em `docs/images` | Direitos e atribuições por personagem, parte, mídia e marcas pendentes. Usar fixtures próprias para ensaios e manter os assets demonstrativos como referência de leitura. [Presets][presettree] · [Mídias][media] |

A checagem de binários foi leitura e comparação de um modelo e de um pacote oficial, sem instalação, execução nem publicação de arquivos de terceiros. Para reproduzir, extraia do tarball `package/wasm/` e compare por SHA-256 os nomes homólogos em `public/mediapipe/wasm/`. Compare separadamente o `face_landmarker.task` do pin com o URL oficial versionado. [Artefato oficial][model] · [Tarball oficial][npmp]

| Arquivo no par do SDK | SHA-256 do JS | SHA-256 do WASM |
|---|---|---|
| `vision_wasm_internal.*` | `e7fd9858e8e8f221d9b96eddc11f8e077f263e0b7bbd79d3cbe882b134274f8c` | `6a5c64584c2ab61c763b6e204afbdbc7ce1caf7f5216187322bca8df94f646bc` |
| `vision_wasm_module_internal.*` | `1f1d6215324a1fe62f6742d49a3db911170987ca18ad8c1b75f1a1c82acf2b44` | `617b8e0248dbd27e9d7ece4218004eae4cefb499196d1bb4fa0e3fef21708756` |
| `vision_wasm_nosimd_internal.*` | `438d1fe8ff7f4d946025bc211c291543c037d8a3785ed4eee60f1f521b236296` | `8a3092d34c79d3f57e6ba8592105e8a90f6b07c27891ffecd14cca428bfd3e31` |

## 7. Reaproveitamento no Forge Engine

No pin Forge observado, `shared/rig2d/core.mjs` já estima esqueleto, amostra pose, compõe transformações por osso e renderiza camadas. Usar essa rota para ensaiar uma camada parametrizada com malha, influência e pivô explícitos. Começar com um braço, uma costura e uma máscara em arte própria. Explicitar topologia, parâmetros e chave de saída antes de importar uma face completa. Comparar deformação de grade e transformação afim nas mesmas poses. [Rig2D existente][forge] · [DR-0024][dr24] · [DR-0025][dr25]

Para autoria, manter operações no editor Forge com undo e preview. Descrever canvas e convenções de coordenadas, IDs por camada, hashes e direitos, pivôs, ordem base e condicional, topologia, shape keyed, máscaras e encaixes em sidecar versionado. Separar controles opcionais de anatomia de rosto e incluir regras para papel ausente, referências quebradas e parâmetros fora de domínio. Conduzir o primeiro ensaio a partir de PNGs autorizados e do PSD para controlar a variável de importação. [Rig2D existente][forge] · [LR-FORGE-025](../still2rig-psd/REPORT.md)

## 8. Runtime opcional para Lia Desktop

O Stage existente carrega VRM via three-vrm, com suas animações, expressões, piscar e lip sync. O catálogo interno tem fallback `live2d-unavailable`. Uma futura entrada 2D poderia ativar um renderer por tipo de avatar e mostrar esse fallback se falharem o schema, o contexto WebGL2 ou os recursos. Manter o seletor atual, carregamento VRM e seus ciclos de update e descarte. Compartilhar somente o contrato de pose, expressão e voz onde a semântica for equivalente. Repetir carregamento, expressões, animações, transição entre avatares e recuperação de dispositivo. [Vista VRM][vrm] · [Carregador e fallback][desktopavatar]

A distribuição desktop do Nano sobe seu próprio Electron e um servidor estático em loopback. O serviço Express de desenvolvimento usa CORS permissivo e o listen padrão sem bind explícito ao loopback. O piloto futuro deve rodar no processo e ciclo de vida atuais do Stage. Testar consentimento separado para câmera e microfone, privacidade local, pausa quando oculto, liberação de tracks e concorrência para a mesma fonte. Os canais e serviços do upstream são informação de arquitetura. O repasse de parâmetros, persistência de chaves e serviço do Nano não fazem parte da proposta. [Electron upstream][electron] · [Servidor upstream][server] · [Stage upstream][stage]

## 9. Matriz qualitativa e de desempenho proposta para Windows/RX 580

Preparar três fixtures próprias de 1.024 e 2.048 px com mesmos IDs entre versões. A é um retrato frontal simétrico com 12 camadas e silhuetas de controle. B é um rosto assimétrico, com franja, brinco, boca em partes, gola e oclusões. C é um semiperfil ou personagem não humano, com papéis ausentes e 32–48 camadas na variante de carga. Desenhar faces ocultas e guardar máscaras de referência. Travar licença, pixels, rig e sequência de entrada por hash. Fotografias ou áudio de teste devem ter uso autorizado.

| Caso | Procedimento e controle | Critério proposto |
|---|---|---|
| Q1 · ArtMesh e warp | Testar malha rígida e grade deformada em A/B/C. Automatizar yaw e pitch em −30°, −15°, 0°, 15° e 30°, com todos os cruzamentos e roll. Sobrepor grade e alfa em fundo claro, escuro e quadriculado | Neutro alinhado, triângulos úteis sem inversão, recorte fino sem perda visível. Medir área assinada e desvio da silhueta em pixels normalizados a 1.024. Guardar imagens dos extremos e dos pontos médios. |
| Q2 · Rotação, keyforms e Glue | Criar quatro estados de canto deliberadamente assimétricos com pivô conhecido. Testar centro, arestas e cantos em ordem direta e inversa. Comparar Glue ligado/desligado em queixo, orelha, gola e ombro | Recuperar exatamente os quatro estados no candidato Forge e percursos contínuos nas bordas. Reportar erro de pivô e abertura de costura p95, alvo inicial ≤2 px na referência 1.024 px. |
| Q3 · Máscaras e ordem | Usar máscara regular/invertida, alvos trocados, papéis repetidos e limiares percorridos em ambos os sentidos com jitter | Clipping esperado no interior das máscaras, vazamento limitado à tolerância de antialiasing registrada, ordem estável e sem alternância em pose constante. |
| Q4 · Física | Aplicar degrau e seno de yaw, arranque/parada de câmera, pausa e retomada em 30/60/120 Hz | Sem divergência ou saltos na retomada, retorno ao repouso no intervalo documentado do rig. Reportar overshoot, tempo de acomodação e defasagem entre elos. |
| Q5 · Expressão e face | Reproduzir entradas sintéticas de expressão e wink, vídeo autorizado com pose conhecida e falha de captura, luz baixa e oclusão parcial. Alternar mocap, manual e retorno ao neutro | Apenas um controlador efetivo por canal a cada instante segundo prioridade do rig. Reportar erro de ângulo, perdas, tempo de recuperação, simetria, espelhamento e fechamento das pálpebras. |
| Q6 · Boca | Reproduzir WAV autorizado com vogais abertas e fechadas, consoantes, voz corrente em português, silêncio, música e ruído. Comparar timeline anotada com microfone e arquivo | Medir atraso p95, taxa de boca aberta em silêncio e matriz de troca de vogais. Alvo inicial de resposta à fala ≤100 ms. Testar boca com e sem seis formas disponíveis. |
| Q7 · Autoria e troca | Alterar parte, pivô e máscara no editor e por patch proposto por agente. Guardar, fechar e reabrir. Exportar PSD, abrir em editor independente e reimportar com sidecar. Mutar hashes, referências, nomes e ZIP truncado | Composição raster e pivôs conferidos contra o original com sidecar. Capturar diferenças esperadas do PSD isolado. Um erro deve ser informado antes de persistir a revisão e o undo deve restaurar o estado anterior. |
| P1 · Carga WebGL2 | A/B/C em preview e overlay, idle, animação e combinações webcam + áudio. Exercitar MediaPipe GPU e CPU e confirmar adaptador ativo. Repetir 3 sessões frias e 3 aquecidas, 120 s úteis por cenário, registrando VSync e DPR | Registrar frame time p50/p95/p99, frames perdidos, calls, passes de stencil, uploads por frame, CPU, RAM e VRAM. Alvo p95 de 16,67 ms para modo 60 Hz e opção 33,33 ms a 30 Hz. Identificar driver de fallback por software. |
| P2 · Desktop e VRM | Rodar a referência VRM do Stage no mesmo aparelho e build, depois o candidato 2D e VRM novamente. Medir uma sequência longa de 15 min e alternar avatar, oclusão e suspensão | VRM carrega, reproduz clipe e mantém expressões, tracking e persistência. Teto sugerido de regressão de frame time p95 do VRM ≤5% em medições estáveis. Sem crescimento sustentado de memória ou tracks retidas após troca. |

Registrar Windows x64, build e driver AMD, RX 580 8 GB 2048SP, Ryzen 5 5500, 16 GB, resolução, frequência, potência e renderer ANGLE exposto. Usar trace do Chromium e métricas do sistema, com carga de comparação e uma entrada reproduzível. Para latência de entrada, registrar timestamp de captura/recebimento e frame apresentado quando disponível, e medir entrada até exibição com referência externa se a métrica for decisiva. Guardar medições brutas e imagens por fixture. Os limites são propostas iniciais e dependem do baseline. O hardware e o renderer Nano ainda não foram executados nesta investigação.

## 10. Evidências e lacunas

| Evidência | Rótulo | Alcance e reprodução |
|---|---|---|
| E1 · ArtMesh, composição e keyforms | CONFIRMED | Conferir a criação da malha, a função bicúbica, o desenho stencil e o consumo de `keyformOffsets` no código, no tipo e no inspetor do pin. [Renderer][renderer] · [Inspetor][inspector] |
| E2 · Continuidade e entradas | CONFIRMED | Examinar as 12 cadeias e sua atribuição, a arbitragem no loop e o mapeamento de sinais locais. Só a implementação está confirmada. [Física][physics] · [Stage][stage] · [Rastreador][tracker] |
| E3 · Troca e persistência | CONFIRMED | Conferir a lista de campos gravados no PSD/ZIP e consumidos na importação. O round-trip e a qualidade do raster são UNVALIDATED. [Arquivo de rig][archive] · [Histórico][history] |
| E4 · Origem, direitos e semelhança | CONFIRMED para textos de licença, hashes e ancoragem amostrada | Reproduzir com `sha256sum` e as fontes da §6. Titularidade dos presets e linhagem integral dos módulos são UNVALIDATED. [LICENSE][license] · [LangCore, v1.0.0][langmouth] · [MediaPipe][npmp] |
| E5 · Capacidade anunciada e método social | REPORTED | As demonstrações, os números de FPS e a grade 5×5 são descrições das fontes. Os três links X tiveram acesso público bloqueado por HTTP 403. [README][upreadme] · [Threads][thread] · [X Return7][x1] · [X CheersElflin][x2] · [X MarkBaii][x3] |
| E6 · Forge e Desktop | CONFIRMED para os pontos de integração existentes | O rig afim do Forge e o caminho VRM do Stage foram lidos no pin. Generalização, resultado visual, custo em RX 580 e regressão são UNVALIDATED. [Rig2D][forge] · [Vista VRM][vrm] |

A análise inspecionou código e arquivos, incluindo hashes. Nenhum cenário da §9 foi executado. O Cloud não oferece a máquina Windows com a RX 580 indicada. PSD em aplicativos externos, consentimento de captura, negociação com serviços generativos, compatibilidade de pacotes entre ferramentas e qualidade artística permanecem por validar nos ambientes respectivos.

## 11. Sequência de decisão

1. Publicar a análise P0, hashes e matriz no Research. Manter presets, código e serviços upstream fora do piloto. Prosseguir com C2/C3 pela rota vigente.
2. Após os gates do piloto, começar por Q1–Q4 e Q7 em arte própria no **Lia Forge**. Exigir curvas, costuras e reabertura aceitáveis nos três controles antes de ampliar para rosto inteiro.
3. Somente após um pacote próprio validado, ensaiar Q5–Q6 e P1–P2 no **Stage do Lia Desktop**, com rollback para o avatar ativo e controles VRM.
4. Qualquer adoção de código ou asset volta à matriz de licenças por módulo e à decisão do produto, com autoria e notices conferidos. Conclusões de licença que afetem distribuição ao usuário final exigem revisão humana. [Protocolo de revisão](../../agents/REVIEW-PROTOCOL.md) · [Decisões][dr24] · [Motor próprio][dr25] · [Matriz de licenças](../../data/inventory/license-matrix.tsv)

[nano]: https://github.com/Return7-T/nano-live2d-studio/tree/ca352758f5fc292deae8e3564612df1d5452d144
[dr24]: ../../decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md
[dr25]: ../../decisions/ACCEPTED/DR-0025-MOTOR-PROPRIO-DO-FORGE.md
[license]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/LICENSE
[renderer]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/engine/webgl2Renderer.ts
[mouth]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/engine/webgl2Renderer.ts#L1804-L1814
[inspector]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/components/RightInspector.tsx
[types]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/types/rig.ts
[physics]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/engine/physics.ts
[presets]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/engine/presets.ts
[stage]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/components/Live2DStage.tsx
[audio]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/mocap/audioLipSync.ts
[tracker]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/mocap/faceTracker.ts
[app]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/App.tsx
[server]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/server/index.ts
[apiclient]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/services/api.ts
[worker]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/worker/index.ts
[archive]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/utils/rigArchive.ts
[history]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/src/services/historyStorage.ts
[flow]: https://support.google.com/flow/answer/16526234?hl=pt-BR
[flowterms]: https://policies.google.com/terms/generative-ai
[thread]: https://www.threads.com/@tokami1919/post/DgyywUWE4sO
[x1]: https://x.com/re7_ai/status/2131301825240572195
[x2]: https://x.com/cheerselflin/status/2131081006669336630
[x3]: https://x.com/MarkBaii/status/2131321164769452403
[l2d]: https://github.com/JagTheHero/layer2d/tree/c9938ee40f944d82839b37778bde7260a7e53087
[l2dlicense]: https://github.com/JagTheHero/layer2d/blob/c9938ee40f944d82839b37778bde7260a7e53087/LICENSE
[l2dagent]: https://github.com/JagTheHero/layer2d/blob/c9938ee40f944d82839b37778bde7260a7e53087/docs/AGENT_GUIDE.md
[mixel]: https://github.com/mixel-games/mixel-toolbox/tree/f520842713da03ab47e57925819ffacd07cada8d
[mixelnotice]: https://github.com/mixel-games/mixel-toolbox/blob/f520842713da03ab47e57925819ffacd07cada8d/THIRD_PARTY_NOTICES.md
[langold]: https://github.com/Misakago/langcore-live2d-studio/blob/b36f71fe19f37d86ff9bd2e2c776b18bbf5d8c85/LICENSE
[langmouth]: https://github.com/Misakago/langcore-live2d-studio/blob/b36f71fe19f37d86ff9bd2e2c776b18bbf5d8c85/src/engine/webglRenderer.ts#L937-L946
[langcurrent]: https://github.com/Misakago/langcore-live2d-studio/tree/83af89d079a2b1f08771fe458785e4b198aa297b/src/engine
[zipzi]: https://github.com/getzipzi/zipzi-2d/blob/9e43cd3d7f37fd3fe5106278005a1e9c279eb55a/LICENSING.md
[zipzinotice]: https://github.com/getzipzi/zipzi-2d/blob/9e43cd3d7f37fd3fe5106278005a1e9c279eb55a/THIRD_PARTY_NOTICES.md
[koma]: https://github.com/haskaomni/koma-rig/tree/cd6d39b5752b920eca7e4b2f710b85f10151d118
[komalicense]: https://github.com/haskaomni/koma-rig/blob/cd6d39b5752b920eca7e4b2f710b85f10151d118/LICENSE
[lock]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/package-lock.json
[npmp]: https://registry.npmjs.org/@mediapipe/tasks-vision/-/tasks-vision-0.10.35.tgz
[model]: https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
[modeldocs]: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
[presettree]: https://github.com/Return7-T/nano-live2d-studio/tree/ca352758f5fc292deae8e3564612df1d5452d144/public/presets
[media]: https://github.com/Return7-T/nano-live2d-studio/tree/ca352758f5fc292deae8e3564612df1d5452d144/docs/images
[forge]: https://github.com/BloomRX/Lia-Forge/blob/4fabdaf8e74adb2973a187058e56deb27e12cd8e/shared/rig2d/core.mjs
[vrm]: https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/lia/stage/src/renderer/avatar-view.js
[desktopavatar]: https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/lia/stage/src/renderer/avatar.js
[electron]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/desktop/main.cjs
[package]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/package.json
[issues]: https://github.com/Return7-T/nano-live2d-studio/issues
[releases]: https://github.com/Return7-T/nano-live2d-studio/releases
[upreadme]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/README.en.md
[gemini]: https://github.com/Return7-T/nano-live2d-studio/blob/ca352758f5fc292deae8e3564612df1d5452d144/server/nanoBanana.ts
[mixellocal]: https://github.com/mixel-games/mixel-toolbox/blob/f520842713da03ab47e57925819ffacd07cada8d/packages/live2d-creator/src/localDecomposer.ts#L437-L536
