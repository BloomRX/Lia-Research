# Prova integrada de produção independente

A fixture autoral farol cinético compartilha IDs, parâmetros, câmeras, relógio de 24 fps, seed, materiais e evento entre geometria, GLB, ilustração raster, atlas, VFX e SFX. A entrada numérica editável tem silhueta assimétrica. O resultado preserva revisão e hashes em recibo, usa estágio seguido de publicação de revisão e falha com código de saída sem publicar uma timeline inválida.

## Reprodução

A partir deste diretório, usar Python 3.11 ou posterior. O core e o verificador usam apenas a biblioteca padrão e foram executados com `PATH` sem aplicativos externos.

```bash
python3 -B engine_lab.py project.json build/single
python3 -B verify_lab.py build/verification --trials 7
```

```powershell
py -3 -B engine_lab.py project.json build\single
py -3 -B verify_lab.py build\verification --trials 7
```

Para provar classe de consumidores separada, instalar apenas as dependências do teste em diretório temporário, com npm disponível. Registrar o lock gerado ou conferir manifesto e versões. O runner nativo dispensa essas dependências.

```
npm install --prefix build/consumer --ignore-scripts --no-audit --no-fund three@0.187.0 gltf-validator@2.0.0-dev.3.10
node check_consumer.mjs build/consumer build/verification
```

## Resultados

| Entrada | Triângulos | CPU p50 / p95, ms | GLB |
|---|---:|---:|---|
| Procedural | 104 | 160,11 / 167,81 | 3 partes |
| Contorno editado numericamente | 72 | 140,24 / 144,03 | 3 partes |
| Variante de cor e áudio | 104 | 155,15 / 174,56 | Geometria igual à procedural |
| Geometria densa | 392 | 284,87 / 310,62 | 3 partes |

Sete processos sem aquecimento por entrada, CPU Linux x86-64. Pico RSS de aproximadamente 18 MiB. O verificador encontrou 20 células distintas com pixels visíveis e fundo transparente, evento no quadro 6 e amostra 12.000 a 48 kHz, diferença isolada de cor/áudio, arestas orientadas e tempos de animação esperados. O validador Khronos relatou zero erros e avisos em 4/4 GLBs. Three r187 leu os modelos e reproduziu rotação de 0,35049 rad após o evento. A entrada inválida foi rejeitada. A primeira tentativa do consumidor falhou ao resolver o construtor de animação por CJS e a referência ESM explícita resolveu a falha. [Comparação](results/comparison.json) · [Consumidor](results/consumer.json)

## Limites

A edição autoral foi numérica, sem sessão de desenho manual. As variantes cobrem o renderer raster próprio, material PBR constante no GLB e movimento de componente rígido por quaternion. Pintura texturizada, multiview de personagem, skinning, exportação VRM, geometria booleana nesta fixture, GPU, revisão artística e importação no Studio ainda exigem ensaio. [Prova de geometria e UV](../geometry/README.md) · [Prova de física e áudio](../motion/README.md)

[Exemplo GLB](results/sample/beacon.glb) · [Atlas](results/sample/atlas.png) · [SFX](results/sample/signal.wav) · [Recibo e hashes](results/sample/receipt.json) · [Timeline](results/sample/timeline.json)
