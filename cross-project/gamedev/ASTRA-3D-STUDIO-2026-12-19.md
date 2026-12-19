# Astra 3D Studio · avaliação dos bustos no F01

| Campo | Registro |
|---|---|
| ID | `LR-CMP-011` |
| Pino | `5bcce5b57e8434bf8b8678474783c2036f58b2b3`, também HEAD observado em 19/12/2026 UTC |
| Estado e execução | DOCUMENTED · NOT_RUN para upstream, renders e bustos |
| Parecer | **REFERENCE_ONLY** para o repositório. **INDEPENDENT_REIMPLEMENTATION** para os critérios de captura e QA que faltarem no F01 |
| Adoção | — nenhuma |
| Origem | [Árvore fixa][tree] · [50 referências e cobertura](../../data/inventory/astra-3d-studio-referencias-2026-12-19.tsv) · [Checkpoint](../../data/inventory/upstream-checkpoint-2026-12-19-astra-3d-studio.json) |

O ganho mais imediato é revisar o **mesmo arquivo entregue** em Final, Clay e Wireframe, com câmera e estado travados. Isso ajuda separar volume, topologia e acabamento nos bustos já produzidos. Os estudos do Astra mostram acabamento procedural de objetos, tecido e ambientes. O código inspecionado não apresenta um pipeline de busto orgânico ou prova de qualidade equivalente para personagens.

## 1. Geometria, materiais e tecido

| Estudo | Implementação observada | Limite e transferência para o F01 |
|---|---|---|
| Vesper / Three.js | Perfis de revolução com cavidades e superfícies separadas, detalhes geométricos onde afetam silhueta. No material, ruído altera rugosidade/normal local, BRDF ajustada, reflexão planar e resposta variável à iluminação. | Em cabelo, gola e olhos, marcar no recibo o que altera silhueta, volume ou sombra e o que pertence a normal/roughness/shader. O Clay confirma qual detalhe sobrevive sem acabamento. [Geometria][lamp] · [Materiais][surfaces] · [Estúdio][studio] |
| Meridian / Blender | Perfis anelares em mm, malhas por peça, quads e fechamento de polos, sulcos e relevos. Cycles CPU, denoise OIDN CPU e acabamentos procedurais no arquivo de trabalho. GLB exporta proxies Principled, incluindo transmissão do vidro, e valida container, triângulos, extensão, bounds e pivô. | Reabrir o GLB realmente entregue. O estudo registra que UV/texturas procedurais, câmera/luz e animação ficam fora do export. Auditar diferenças fonte/entrega região a região. O autor relata 73 meshes, 16 materiais e 219.444 triângulos, com 442 s em Blender 5.3.1/Apple Silicon usando três threads. [Perfis][turn] · [Acabamentos][finishes] · [Exportação][bstudy] · [Relato][bdoc] |
| Flags / Three.js | Grade UV e acessórios modelados; vertex shader desloca a superfície por harmônicos de fase inteira, ciclo de 12 s e ancoragem na parte superior, com flecha de até 8 mm entre fitas segundo o guia. Derivadas centrais recompõem a base de iluminação; fragment shader dá relevo aparente ao bordado, com redução da frequência em pixels pequenos. Cordão de borda e ferragens têm geometria. | Método de deformação artística temporizável, sem colisão, conservação de área ou solver de tecido demonstrados. Para bustos estáticos, usar os passes para verificar se costuras e dobras têm volume ou apenas relevo aparente. Uma fixture própria separada pode medir fixação e emenda do ciclo; eventual roupa no Avatar passa pelos contratos de rig/física. [Malha][loom] · [Shader][silk] · [Guia e medições][flags] |
| Gallery / Unreal 5.9 | Plano Python com conversão de metros Y-up para cm Z-up, criação em projeto descartável, commandlet NullRHI, gravação e reabertura. Export e ponte recuperam seis materiais constantes por rótulo e preservam câmera na rota documentada. | A ponte é unidirecional, sem entrada de GLB externo. Texturas/luzes e grafos completos ficam fora do intercâmbio. Três hashes idênticos e 12,61–19,06 s são medições do autor em macOS arm64, com import em Three.js e Blender. Adotar como referência de relatório de perdas e aceitação por reabertura no fluxo Studio/UE existente. [Bridge][bridge] · [Interchange][interchange] · [Escala e verificação][uedoc] |

## 2. Captura reproduzível e papéis

A CLI gera PNG Final, Clay e Wireframe de **um instante**, cada qual com contexto Chromium novo, DPR 1, recursos externos bloqueados no navegador e uma URL de pose/passe. Espera o canvas WebGL2 ficar pronto, registra câmera, medições de pixels, backend, SHA-256 e escreve um JSON final. Verifica consistência de câmera, estado e backend entre passes, rejeita passes duplicados e usa os checks da cena quando presentes. O Wire de algumas cenas é um guia simplificado, por exemplo, a cada quarta linha da grade em Flags. Contagem real de vértices/índices e validação de topologia vêm da malha. Luma mede RGB codificado. O contador de draw reportado representa o último draw observado. A comparação entre execuções é uma etapa posterior, com driver/browser fixos. O autor relata igualdade byte a byte em SwiftShader para seis combinações e uma diferença mínima no primeiro render da lente via Metal. Vídeo, mux de áudio e repetibilidade entre máquinas ficam fora da evidência apresentada. [Captura][capture] · [Verificador][verify] · [Contrato de captura][cdoc] · [Repetibilidade relatada][inspect]

A CLI cria o brief, arquivos de geometria, materiais, luz e movimento e um controle de calibração. A divisão Astra para produção, Fable para direção/revisão e Opus para especialidade é descrita como handoff manual. O código oferece gerador de brief e cópia das instruções. Distribuição de tarefas, fila, cobrança e métricas por agente continuam com o Studio/Hub/Alethe. Para F01, o papel útil é separar autoria, render/export e revisão visual cega por recibos de arquivos e âncoras, com um coordenador que valida conflitos. A metodologia cabe em um único agente de execução se houver só leitura e captura. [CLI][cli] · [Papéis][brief]

## 3. Aplicação sem refazer os bustos

Usar a extensão F01 de câmera fixa, inspeção multivista, regressão por região e reabertura. A auditoria dos pilotos 03–07 já pede a linha **piloto → sessão → fonte → export → prancha → decisão**. Os arquivos privados dos bustos ficam com a coordenação. Nesta rodada não foram recuperados, renderizados, remontados ou aprovados. [F01 existente](https://github.com/BloomRX/Lia-Research/blob/bc61b7c35cbd882d90107e1e3db30d5f28228ae2/cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md#extensão-f01--autoria-direta-e-regressão-por-região) · [Checklist dos pilotos](https://github.com/BloomRX/Lia-Research/blob/664c08c922d9de4f8318c508771b78a5d2a38dfb/cross-project/lia-avatar/experiments/codex-blender/AUDITORIA-PILOTOS-03-07.md)

1. **Congelar insumos.** Registrar SHA-256 da fonte e do GLB/VRM efetivamente entregue, caminhos sob escopo privado, resolução de mapas, eixos/unidade, versão de exp./renderer, pose e referências autorizadas. Se houver só o export, executar o braço de reabertura e marcar o comparativo de autoria como indisponível. Câmera/luzes auxiliares entram em uma cena de inspeção separada. Confirmar os hashes dos insumos novamente ao finalizar.
2. **Parear os passes.** Usar os ângulos fixos de F01, incluindo frontal, perfis, três-quartos e yaw/pitch adversos. Primeiro passe de custo limitado com quatro vistas, resolução 720 × 480 e um busto. Fixar pose, FOV, exposição, espaço de cor, fundo, escala, câmera e tempo. Final usa o aspecto entregue, Clay neutraliza material e conserva normais/volumes, Wire audita a malha real e problemas de triangulação/UV a partir do inventário. Para cabelo de cards, separar opacidade da inspeção topológica.
3. **Diagnosticar e atribuir.** Testar IoU de silhueta, erro de landmarks visíveis normalizado pela distância interocular, clipping, normais, triângulos degenerados e discrepância de material fonte↔consumer. Inspecionar olho/íris, perfil e base do nariz, franja, mechas, pescoço e vestuário em painéis cegos S/A/B/C. Defeito recorrente no Clay e na silhueta motiva investigar geometria. Diferença restrita ao Final motiva investigar materiais, iluminação, exposição e importação. Artefato que surge só no consumer exige rastrear a exportação antes de atribuir à autoria.
4. **Aceitar a evidência.** Repetir o controle D0 duas vezes na mesma máquina e backend, comparar câmera e máscaras e calibrar tolerância antes de abrir os outros bustos. Exigir pelo menos uma atribuição verificável a uma etapa ou registrar a causa como indeterminada. Forge produz a prancha e o manifesto, Studio supervisiona e arquiva recibos, Avatar reabre o pacote existente para checar perdas. Retomar pela última captura íntegra. Em caso de falha/limite, descartar somente derivados da bancada. A decisão sobre os bustos permanece com a direção.

## 4. Hardware, direitos e dependências

- **Web.** Node `^22.12.0 || >=24`, Three.js 0.187.0, Vite 8.4.3 e Playwright 1.66.0 no manifesto do pino. Chrome/Chromium WebGL2 separado. `ASTRA_CPU=1` solicita SwiftShader, cujo desempenho precisa ser observado. Flags reporta 17,0 ms em Metal e 177,5 ms em SwiftShader no M4/Chrome 159. Ambos são dados do autor, sem extrapolação para Windows/RX 580. A rede bloqueada na aba limita recursos remotos em captura. A cena executa JavaScript e requer origem confiável. [Manifesto][pkg] · [Captura][cdoc] · [Benchmark relatado][flags]
- **Blender.** A rota CPU é plausível no Ryzen 5 5500 e independe de GPU para Cycles do estudo. Usar instalação já autorizada, três threads, até oito amostras e limite de amostragem de 35 s como orçamento de prévia, com watchdog de parede separado. Medir tempo/pico de RAM e IO em vez de assumir equivalência. Fazer a prova sob `heavy.lock` e usar arquivo de inspeção separado. [Orçamento no script][bstudy]
- **Unreal.** O comando NullRHI dispensa viewport e mede materialização/reabertura, com prazo e requisitos de scratch. Windows/RX 580/16 GB permanecem sem medição. Começar pelo plano e manter a rota UE5.9 local já admitida no Studio. RAM de editor, disco, import, driver e render são testes separados. EULA do Unreal, assets Engine e direito de distribuição exigem revisão por rota. [Ponte e limites][uedoc]
- **Licença.** Árvore completa, metadados da API e manifesto no pino não trazem licença própria para código, shaders, GLBs ou galeria. O README atribui as licenças listadas aos projetos da seção de referências. Código, imagens e modelos Astra ficam como documentação externa. Não houve instalação, execução de testes upstream, download de modelos/imagens ou alteração de produto. A revisão independente confirmou limites dos hashes/medidas, licença e deformação de tecidos. [Árvore][tree] · [Escopo das licenças citadas][licenses]

## 5. Cruzamento das 50 referências

A matriz deduplica os 50 links numerados do README por identidade GitHub. **31** têm URL/identidade encontrada no inventário ou em artefatos do Research, inclusive a PR #31. Desses, 29 já estavam no monitor. **Três** outros aparecem indireta/nominalmente, Draco, Playwright e Chatterbox. Restaram **16 sem evidência de cobertura no recorte**. A triagem distingue esse estado de novidade funcional. O artigo Highwater é um estudo adjacente e fica fora dos 50 links numerados. [Lista original][stack] · [Matriz e pinos](../../data/inventory/astra-3d-studio-referencias-2026-12-19.tsv)

| Só vale avançar se | Referência nova de maior retorno |
|---|---|
| O validador atual omitir faces degeneradas, normais invertidas ou cobertura de componentes | **trimesh**, MIT pela licença do pino, CPU/Python para revisão de bounds, topologia e consistência. Comparar com o validador existente numa malha autoral e seus defeitos conhecidos. Watertightness é informativa em hair cards e outras superfícies abertas. [README e pino](https://github.com/mikedh/trimesh/blob/b185452cfbb1059bb17349df0f5f41c30d44d582/README.md) |
| O comparador por PNG do F01 não explicar perdas de canais ou de EXR | **OpenImageIO**, Apache-2.0 para código original com exceções/avisos e CC BY 4.0 na documentação. `iinfo` e `idiff` dão validação por canal/tipo além do hash. Comparar em fixture EXR RGBA, conversão e mapa de diferença com tolerância calibrada. [README, ferramentas e licenças](https://github.com/AcademySoftwareFoundation/OpenImageIO/blob/885a06cc4f057234b70c5e623d6f32a1ebbb5ac5/README.md) |
| Denoise CPU for útil com poucos samples sem esconder defeitos | **Open Image Denoise**, Apache-2.0 no pino. Priorizar o integrado no Blender autorizado. Comparar original, denoised e referência de mais amostras usando pele, cabelo e olhos. Preservar o original e proibir denoise no passe Wire e numa medição de borda. [OIDN e requisitos CPU](https://github.com/RenderKit/oidn/blob/6602ee2ca38a1a2a02135beed8f6e68eed630180/README.md) |

Os demais não abrem uma bancada nesta rodada. CAD auxilia props dimensionados, ferramentas de captura/reconstrução dependem de um caso ambiental concreto e áudio/vídeo já têm contratos no T11 e no radar. Tratar versões, pesos, SDKs e licenças por componente quando uma proposta pertencer ao fluxo real. O watcher registra o Astra e mantém seus checkpoints anteriores. Os metadados dos 50 são inventário documental de contexto, sem promover adoção, teste ou nova fonte de execução.

[tree]: https://github.com/0xCodez/astra-3d-studio/tree/5bcce5b57e8434bf8b8678474783c2036f58b2b3
[lamp]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/examples/light/lamp.js
[surfaces]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/examples/light/materials.js
[studio]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/examples/light/studio.js
[turn]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/adapters/blender/turning.py
[finishes]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/adapters/blender/finishes.py
[bstudy]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/adapters/blender/study.py
[bdoc]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/docs/blender.md
[loom]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/examples/flags/loom.js
[silk]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/examples/flags/silk.js
[flags]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/docs/flags.md
[bridge]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/adapters/unreal/bridge.py
[interchange]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/adapters/unreal/interchange.py
[uedoc]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/docs/unreal.md
[capture]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/tools/capture.mjs
[verify]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/tools/capture-verify.mjs
[cdoc]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/docs/capture.md
[inspect]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/docs/inspection.md#L39-L43
[brief]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/docs/brief.md
[cli]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/tools/studio.mjs
[pkg]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/package.json
[licenses]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/README.md#license--commercial-use
[stack]: https://github.com/0xCodez/astra-3d-studio/blob/5bcce5b57e8434bf8b8678474783c2036f58b2b3/README.md#the-50-tool-stack
