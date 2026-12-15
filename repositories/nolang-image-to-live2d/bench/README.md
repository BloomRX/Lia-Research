# Bancada A/B/C · NoLang e Lia 2D

Fixture autoral 160 × 192 RGBA, com cabeça, olhos independentes, boca aberta/fechada, emblema assimétrico e três segmentos de braço. O fundo do tronco tem uma versão visível no repouso e outra com a área coberta reconstruída. As cinco folhas geradas são controles sintéticos de transporte e QA. **As entradas não são fichas de um personagem oficial nem produtos de IA generativa.** [Gerador](make_fixture.py) · [Recibo](results.json)

![Original, recorte, reconstrução e composição estática](oclusao.png)

## Escopo medido

| Caminho | Execução real | Resultado delimitado |
|---|---|---|
| **A · Forge atual, recorte visível** | Módulos pinados `raster-rig.mjs`, `raster-groups.mjs` e `imaging/core.mjs` do candidato C2/C3. PNGs autorais reduzidos para 10 camadas nativas e três membros com hierarquia. 31 amostras a 30 Hz ao longo de 1 segundo. | 0 pixels RGBA diferentes da fonte no repouso e 0 no retorno. Na pose intermediária, o recorte expõe uma lacuna onde o braço cobria o tronco. Pior passo entre frames muda 251 pixels. |
| **B · NoLang, preparação e build parcial** | No pino, `build_avatar.py --partial` compila C++ e produz PSD, atlas, MOC3 e pacote. `model_package.py` valida a estrutura. `check_sheets`, subconjuntos de `guard_pixels`, `produce.preserve` e IK real do `rigpack/target.py` rodam isoladamente. | Composto estático idêntico à fonte, PSD com 15 camadas (179.336 B), 1 atlas 512², 19 parâmetros, 8 expressões, 5 movimentos e `physics3`. Verificador interno PSD relatou 0 diferenças RGBA e no composto. IK alcançou 31/31 alvos exatos dentro dos limites, com residual arredondado de 0 px nesta trajetória e rejeição do alvo inalcançável. Nenhuma cena foi carregada ou animada pelo Cubism. |
| **C · mesmo Forge, técnicas selecionadas** | Mesmo compositor e mesma trajetória de A, com região oculta reconstruída na camada de tronco e patch binário aplicado na camada do emblema. Controles semânticos/medidas e hashes ficam ao lado do documento. | Recuperou **588 pixels do tronco** na pose intermediária onde A ficava transparente. As imagens de repouso e retorno continuaram exatas. Patch mudou 9 pixels no interior, 0 fora e preservou a camada original. Mesmo pior passo de 251 pixels no recorte desta fixture. |

A e C têm as mesmas dez camadas, a mesma hierarquia, cinco instantes de chave e os mesmos pivôs. A diferença foi o material reconstruído sob a região que era visível, fora do repouso, com um teste suplementar de alteração local em C. O recurso `applyMaskedPatch` já é código Forge no candidato. A novidade candidata é o recibo que amarra sua máscara e o hash ao estágio de reconstrução e ao contrato de rig. O B usa os mesmos desenhos aprovados da fixture, mas seu composto é estático e a prova de IK é matemática. O número de falhas visuais ou o custo relativo do playback Cubism permanecem sem medição. O baseline A é o compositor CPU do piloto, sem execução do aplicativo, interface ou runtime Avatar.

## Negativos e repetição

- `check_sheets` validou cinco arquivos, hashes distintos, vínculo à fonte e ficha de adoção. Rejeitou duplicata e fonte divergente. Uma folha magenta de 12 × 19 px passou na checagem estrutural com `visual=pending`. O gate de aprovação precisa avaliar geometria da grade e identidade humana.
- Comparação do canvas aceitou padding transparente simétrico de 4 × 6 px e rejeitou a modificação de um pixel visível da fonte.
- O teste de variante de mão exigiu passagens intermediárias e rejeitou pico de um quadro. O guard encontrou a ilha introduzida de 16 pixels no dedo vizinho. O leitor de cobertura alpha aceitou a sequência completa, rejeitou hash errado e falta de pixels. Não foi chamado o detector integral de têmporas sobre um vídeo de Cubism.
- O contrato `preserve` aceitou a baseline intacta e rejeitou camada removida e intervalo de parâmetro menor. A mesma camada pode mudar pixels sem ser detectada por um gate de presença, por isso é necessário manter teste de máscara e gate visual.
- A versão inicial sem `mouth.source_state=closed` levou à variante aberta no composto estático/PSD. A versão corrigida recompôs a fonte em 0 pixels diferentes. Os 15 nomes/arquivos continuaram intactos. A configuração de variante visível deve fazer parte da revisão de identidade.
- A suíte upstream `self_test.py` executou **16 testes**, 0 falhas, 0 erros. Duas rodadas autorais preservaram métricas determinísticas e SHA-256 de membros do ZIP, PSD e frames amostrados. As medidas de relógio não entram nesse teste de igualdade.
- `run_probe.py` parou no gate de falta de SDK/Core no laboratório. O manifesto, o cabeçalho MOC3 e o resultado do empacotador estabelecem emissão e estrutura. Compatibilidade e comportamento no SDK ficam **bloqueados** enquanto a versão licenciada não estiver disponível para o titular.

## Requisitos e custo observado

Linux x86-64, Python 3.12.14, Pillow 13.0.0, GCC 14.2.0, FFmpeg 7.1.5 e Node 24.22.3. Usados headers libpng 1.6.48 e Cairo 1.18.4 isolados no workspace, com as bibliotecas correspondentes do sistema. A extração de dois pacotes Debian foi local, sem instalar no sistema. [Dependências de reprodução](#reprodução)

- A e C demoraram 135,117 ms e 136,184 ms para 31 frames, respectivamente, numa passada com pico do processo Node de 75.088 KiB, somado ao custo de ambos. A ordem foi fixa. A diferença pequena é descritiva.
- B levou 3.762,849 ms incluindo compilação de dois binários, raster, PSD e pacote. O pico máximo observado entre subprocessos foi 195.628 KiB (RSS máximo do maior filho), sem medir mistura de cargas concorrentes. O laço IK isolado levou 26,709 ms para 31 amostras numa passada. São escopos diferentes da renderização A/C.
- CPU efetiva no Windows, GPU, VRAM, drivers, taxa de frames do Native/Web e desempenho no Ryzen 5500/RX 580 ficam `not_reported`. Geração com IA, inferência paga e telemetria de tokens não ocorreram. Nenhum HTML de viewer, SDK, arte oficial Lia ou MOC foi incluído na publicação.

## Reprodução

1. Faça checkout do [NoLang pinado](https://github.com/mvrks-inc/image-to-live2d/tree/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4) em uma pasta de trabalho. O código foi inspecionado antes do uso. Não use instalador ou setup nesta prova.
2. Um operador autorizado do Forge pode fornecer apenas os três módulos do candidato C2/C3 sob as mesmas pastas do repositório. Os hashes estão no [recibo](results.json) e o script verifica antes de importar. O pino e os caminhos internos foram encaminhados no mapa restrito. Os três módulos fecham a árvore de importação e não exigem npm. Nenhum código ou caminho de usuário privado é redistribuído.
3. Para o braço B, disponibilize C++17, pkg-config de libpng/Cairo, FFmpeg e Pillow no ambiente isolado. Reproduzir a preparação específica Debian 13 com os headers dos pacotes `libpng-dev_1.6.48-1+deb13u6_amd64.deb` (SHA-256 `c340b3a68d3e494290db3952293cbb64f01a8ea1ac75ae0ac6980a3418782415`) e `libcairo2-dev_1.18.4-1+b1_amd64.deb` (SHA-256 `50bb7f5dbe565caf754dc65c5b9de3d63b2458b4388544ea30b328eae5290d8d`) sob pasta própria. Usar `dpkg-deb -x`, sem executar scripts de instalação. Entradas `pkg-config` podem apontar para `usr/include/libpng16` e `usr/include/cairo` no sysroot, linkando `-l:libpng16.so.16` e `-l:libcairo.so.2` das versões já presentes. Nas máquinas com headers de desenvolvimento instalados, a configuração usual de pkg-config basta.
4. Da raiz do Research, informe caminhos absolutos para `NOLANG_SRC` (diretório `skills/image-to-live2d/scripts`), `FORGE_STAGE` (diretório que contém `shared`) e `POC_DIR` (pasta de trabalho existente, sem subdiretórios `fixture` e `partial`). Em Linux, use rede isolada como no ensaio.

```sh
NOLANG_BENCH=repositories/nolang-image-to-live2d/bench
export AGENT_LIVE2D_HOME="$POC_DIR/toolhome"
export PYTHONDONTWRITEBYTECODE=1
python3 "$NOLANG_BENCH/make_fixture.py" "$POC_DIR/fixture"
unshare -Urn python3 -B "$NOLANG_SRC/build_avatar.py" "$POC_DIR/fixture/project.json" --partial --out "$POC_DIR/partial"
unshare -Urn python3 -B "$NOLANG_BENCH/nolang_checks.py" "$NOLANG_SRC" "$POC_DIR/fixture" "$POC_DIR/partial"
unshare -Urn node "$NOLANG_BENCH/forge_fixture.mjs" "$FORGE_STAGE" "$POC_DIR/fixture" "$POC_DIR"
```

```sh
unshare -Urn env PYTHONPATH="$NOLANG_SRC" python3 -B "$NOLANG_SRC/../../../tests/self_test.py"
```

Verifique os objetos `report` do JSON contra o recibo. Os objetos `metrics` variam por execução. Se o leitor não tiver autorização para resolver o código Forge, ainda consegue verificar o braço B sem produto ou SDK.
