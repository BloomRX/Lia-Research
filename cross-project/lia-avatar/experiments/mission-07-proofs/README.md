# LR-FORGE-062 · Cinco provas isoladas da missão 07

| Campo | Valor |
| --- | --- |
| ID | `LR-FORGE-062` |
| Estado da pesquisa | PARTIALLY_TESTED |
| Resultado de execução | PARTIAL, restrito aos cinco recortes em Linux |
| Recomendação | Reaproveitar os oráculos e fixtures nas bancadas existentes |
| Decisão de adoção | — nenhuma registrada |

O pacote preserva os dois scripts autorais recuperados, o log original das quatro suítes de Live2D Forge e duas fixtures reconstruídas a partir da coleta. Os resultados observados nesta conferência estão em [results.json](results.json), as revisões e os hashes dos arquivos upstream usados estão em [pins.json](pins.json) e a integridade do pacote pode ser conferida com [SHA256SUMS](SHA256SUMS). O escopo e os resultados históricos estão registrados no adendo 07A. [Conferência A–G](../../../../audits/MISSAO-07-FECHAMENTO-2026-12-13.md)

| Prova | Resultado observado | Artefato e limite |
| --- | --- | --- |
| F08 · Recast/Detour | Ponte de 0,90 m transitável com raio de 0,20 m e malha de 9 polígonos. Porta fechada e agente de 0,55 m em porta aberta deram `DT_PARTIAL_RESULT` com 2 e 6 polígonos na malha. As três consultas retornaram sucesso de API. | [C++ original](fixtures/nav_fixture.cpp) e [saída](logs/recast-smoke.txt). A compilação repetiu a saída do binário existente. Geometria importada, reconstrução dinâmica e hardware-alvo seguem sem medição. |
| AV3b/AV4 · Keshin2D | Duas senoides de 780/1250 Hz produziram formantes brutos de 770/1250 Hz a 44,1 e 48 kHz. O silêncio inicial teve volume zero. Desligar o sinal fez o volume cair abaixo de 0,01 em 21 passos, equivalentes a 350 ms no relógio lógico. | [Fixture reconstruída](fixtures/keshin_lip_fixture.mjs) e [saída](logs/keshin-lip-smoke.json). O script, o áudio e o comando originais não estavam no material encontrado. Amplitude e montagem das janelas foram definidas na reprodução. O teste abrange somente `createLipCore` com PCM sintético em memória. |
| AV3a/AV3b · i-See-through | Canvas transparente de 24×24 com quatro partes. A cabeça grosseira ficou oculta, a sobrancelha de 1 pixel foi considerada vazia e a mediana de profundidade da face foi 0,3765. O ZIP completo passou com 9 entradas. Remover `layers/face_dz.png` produziu a falta esperada com 8 entradas. | [Fixture reconstruída](fixtures/isee_zip_fixture.py), [saída](logs/isee-zip-smoke.json), [ZIP completo](artifacts/isee-layers.zip) e [ZIP incompleto](artifacts/isee-missing-smoothed-depth.zip). Os arquivos originais e as coordenadas exatas não estavam no material encontrado. Os bounds aqui pertencem à reprodução. A verificação upstream cobre presença das entradas. Inferência e PSD ficaram fora da execução. |
| AV3b · Live2D Forge | `breath_follow`, `idle_response`, `mesh_strain` e `pose_qa` passaram quatro casos cada, total de 16/16. | [Log original](logs/live2d-forge-original.txt) e [repetição em TAP](logs/live2d-forge-smoke.tap). O Node contou 16 testes avulsos e `suites 0`, pois os quatro arquivos não declaram grupos `describe`. A execução cobre o JS unitário. Pion, PSD, GPU e as mutações do verificador continuam fora desta prova. |
| AV4 · Máquina reativa | Eventos em 1,1125 s e 3,516667 s a 15/30/60/120 fps e com apresentação irregular. A aquisição independente a 15/30/60 Hz atrasou 8,333 ms no caso fora da grade. | [Python original](fixtures/reactive_fixture.py) e [saída](logs/reactive-smoke.txt). Inclui impulso de 50 ms, ruído, dropout, NaN, hold, cooldown, travamento longo, reset e isolamento de instâncias. O teste usa sinal sintético e relógio lógico de 240 Hz. |

Linux x86-64, G++ 14.2.0, Node.js 24.22.3, Python 3.12.14, NumPy 2.3.5 e Pillow 13.0.0 já estavam disponíveis. Os comandos abaixo usam cópias upstream existentes. Os testes de áudio e ZIP foram executados duas vezes e produziram saídas idênticas byte a byte. Os ZIPs guardados contêm os membros gerados pelo exportador com metadados de arquivo fixos para facilitar essa conferência.

## Reproduzir a partir desta pasta

Use `sha256sum -c SHA256SUMS` para conferir os arquivos preservados. O bloco usa os caminhos locais da coleta. Para outra bancada, aponte as variáveis para cópias já disponíveis dos pinos registrados. Para o i-See-through em checkout completo, use `src/i_seethrough/layers.py` no lugar do snapshot local `r3/isee-layers.py`.

```bash
delta=/workspace/work/mov2rig-delta
scratch=/workspace/work/mission-07-proofs-scratch
mkdir -p "$scratch"

recast="$delta/recast"
g++ -std=c++17 -O2 -I"$recast/Recast/Include" -I"$recast/Detour/Include" \
  fixtures/nav_fixture.cpp "$recast"/Recast/Source/*.cpp "$recast"/Detour/Source/*.cpp \
  -o "$scratch/nav_fixture"
"$scratch/nav_fixture"

node fixtures/keshin_lip_fixture.mjs "$delta/r2/keshin/js/lipsync.js"
python3 -B fixtures/isee_zip_fixture.py "$delta/r3/isee-layers.py" "$scratch/isee"

forge="$delta/r4/l2forge-inspect"
node --test --test-reporter=tap "$forge/scripts/breath_follow.test.mjs" \
  "$forge/scripts/idle_response.test.mjs" "$forge/scripts/mesh_strain.test.mjs" \
  "$forge/scripts/pose_qa.test.mjs"

python3 -B fixtures/reactive_fixture.py
```

O erro esperado do ZIP incompleto está no retorno estruturado `ok: false`. A fixture encerra com código zero quando o arquivo completo é aceito e o negativo é rejeitado com a falta específica. A fixture de navegação encerra com código zero quando a chegada ocorre apenas no caso positivo. Os tempos de Node no TAP registram a execução local e variam entre rodadas.
