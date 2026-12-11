# Provas de relógio de render e sinais de movimento

Dois ensaios próprios e locais. As cenas são sintéticas, sem código, modelo ou dataset dos projetos pesquisados.

## BVH, GLB, FBX e índice

Na raiz do Research, com Blender 4.3.2, Python 3.12.16 e SQLite com FTS5, execute em pasta temporária. A primeira sonda gera BVH sintético, amostra a 30 Hz, exporta a própria cena como GLB com skin e FBX binário 7400 e reabre cada um. A segunda classifica intervalos com base em altura relativa do punho, velocidade de raiz e deslocamento do pé perto do piso. O piso vem da fixture.

```sh
cd cross-project/forge-engine/experiments/motion-signals
blender --background --factory-startup --python-exit-code 1 --python interchange.py -- /tmp/lia-motion-fixture
python3 index_motion.py /tmp/lia-motion-fixture
```

O recibo retém um controle negativo útil. O importador FBX padrão do Blender colocou quatro eventos um quadro depois. Reimportar o mesmo arquivo com `anim_offset=0.0` alinhou os intervalos e a trajetória amostrada à referência BVH nesta fixture. Exigir declaração de origem do frame, frequência, offsets e janela, em vez de corrigir todos os FBX por heurística. O Blender acusou biblioteca Draco ausente no log de exportação e escreveu GLB sem compressão. Compressão e interoperabilidade Blender–Forge não foram testadas.

| Gate | Resultado |
|---|---|
| BVH, GLB e FBX reabertos | 120 amostras por caminho. GLB e FBX alinhado tiveram distância máxima zero à precisão de 6 casas, com sete juntas. FBX padrão apresentou até 0,539942 m de diferença no mesmo timestamp |
| Intervalos | Mão direita [15,39), esquerda [51,75), deslocamento e alerta [85,109). O teste sintético de escala e translação conservou os quatro intervalos |
| Busca local | Quatro consultas positivas e uma negativa retornaram o esperado em SQLite FTS5. Vocabulário pequeno com normalização explícita, sem embedding. Sem generalização a língua livre |
| Edição | Proposta de corte de 0,8 s com hash da fonte e limite final exclusivo. Arquivo original permaneceu com o mesmo hash |
| Contexto | 20.290 B de amostras → 211 B com dois intervalos e hash numa consulta que preserva o alerta. Projeção seletiva com perda intencional de detalhe, sem medida de tokens |

[Recibo de movimentos](interchange-results.json). O alerta é heurístico. Retargeting complexo, mistura de ações, conferência de pesos, bind, expressões, IK, VRMA, Unreal e desempenho no Windows exigem oráculos próprios.

## Composição, quadro de revisão e carimbo temporal

A entrada é RGB sintético em três estágios de uma barra de progresso, 320×180, 30 Hz, 90 frames. Um frame de revisão é gravado em PPM sem codificar o vídeo. FFmpeg 7.1.6 com `libx264` codifica cinco repetições por modo. O ffprobe verifica duração e cada timestamp decodificado. VFR seleciona quatro quadros com o último no mesmo timestamp que CFR, mantendo três segundos. Esses quadros foram escolhidos pelo harness. A política do mos pode selecionar outros.

```sh
python3 render_clock.py /tmp/lia-motion-clock
```

[Recibo de render](render-results.json). Tempo é parede do processo de codificação no Linux, incluindo inicialização. A prova não mede shaders, GPU, consumo de VRAM ou velocidade de mos e Remotion. O fixture define tempo e forma para um teste Windows posterior.
