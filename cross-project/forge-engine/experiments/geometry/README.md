# Prova independente de sólidos e UV

A fixture é criada inteiramente pelo script. Compara Manifold contra volumes analíticos de caixas usando uma medida independente pelos triângulos de saída e verificando degeneraçāo, incidência e orientação de arestas. A saída da subtração é a entrada do xatlas. O teste do atlas compara os triângulos de origem depois do remapeamento, checa coordenadas finitas e mede interseção por recorte convexo. A interpretação de malhas abertas segue por outra capacidade, com erro explícito de sólido inválido.

## Reprodução

```powershell
py -3.12 -m venv .venv-geometry
.\.venv-geometry\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv-geometry\Scripts\python.exe benchmark.py --out result-windows --repeats 31
```

```bash
python3.12 -m venv .venv-geometry
.venv-geometry/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements-linux-cp312.txt
.venv-geometry/bin/python benchmark.py --out result-linux --repeats 31
```

Execute no diretório `experiments/geometry`. A lista com hash cobre os wheels cp312 Linux x86-64 utilizados. A lista Windows guarda versões. Registre nome e SHA-256 dos wheels Windows antes de comparar. As fontes dos pacotes são [Manifold v3.5.5](https://github.com/elalish/manifold/tree/32271a1a999ce721ffaf5ab10e9746ceeb696547), [xatlas-python](https://github.com/mworchel/xatlas-python) e [NumPy v2.3.5](https://github.com/numpy/numpy/tree/v2.3.5). A publicação contém código, dados e imagem gerados pelo ensaio. A distribuição de binários do Forge precisa verificar as licenças de dependências de cada build.

## Resultado observado em Linux CPU

Python 3.12.14, AMD EPYC 9V74 virtualizado com nove processadores lógicos visíveis. A referência Windows Ryzen 5 5500/RX 580 ainda precisa de ensaio. O cronômetro inclui criação da booleana, conversão e oráculo topológico da fixture. Para UV mede criação, geração e leitura do atlas. Houve uma execução de aquecimento por caso e 31 repetições locais. [Resultados brutos](result-linux/result.json) · [Visualização do atlas](result-linux/atlas.svg).

| Checagem | Resultado |
|---|---|
| 7 operações booleanas com oráculo | Volumes analíticos dentro de 2 × 10⁻⁶ unidades cúbicas da malha e do resultado da biblioteca. 13,75 união, 2,25 interseção e 5,75 diferença das caixas sobrepostas. Cavidade interna 7, união tangente 16, lâmina esperada 0,0004 e interseção tangente vazia. |
| Entradas inválidas | Aresta aberta por triângulo ausente devolveu `NotManifold`. Posição `NaN` devolveu `NonFiniteVertex`. |
| UV da subtração | 14 → 42 vértices de atributo, 24 triângulos mantidos após remap, 9 ilhas, 69,66% da área UV coberta e sobreposição máxima medida 0. O hash de índices e UV coincidiu na segunda execução do mesmo ambiente. |
| Orçamento do atlas | Pedido nominal de 512 com padding solicitado de 4 texels retornou 537 × 543 nesta configuração de packing. Validar o tamanho real e a margem efetiva antes do bake. |
| Medições locais | Medianas de 0,145–0,387 ms no ensaio por operação com oráculo e 11,47 ms para geração e leitura do atlas. |

A propriedade de manifold é verificada aqui por incidência e orientação de arestas e volume, com fixtures conhecidas. Self-intersections arbitrárias, topologia de vértices pinchados, limpeza da malha, gerenciadores de materiais, transferência de pesos/morphs, margem em mips, estabilidade entre plataforma e carga de produção exigem casos próprios. O teste de hash caracteriza esta revisão e este ambiente. Uma saída alternativa no Forge pode ser correta se satisfizer o contrato geométrico, UV e material, mesmo com ordenação diferente.
