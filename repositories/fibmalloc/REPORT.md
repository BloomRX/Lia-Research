# fibmalloc

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-072` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P2 |
| Categoria | creative |
| Projetos beneficiados | Forge, Studio, Research |
| Fontes | [Árvore no pino](https://github.com/rfgplk/fibmalloc/tree/469e8522e92e5886df754ce68990c67d3e2c1fb8) · [Releases oficiais](https://github.com/rfgplk/fibmalloc/releases) |
| SHA completo | `469e8522e92e5886df754ce68990c67d3e2c1fb8` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** — GitHub API e árvore no pino |
| HEAD atual | `469e8522e92e5886df754ce68990c67d3e2c1fb8` |
| Versão/commit analisado | `469e8522e92e` da branch `release` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `469e8522e92e` · estável `—` · pré-release `—` |
| Recomendação | **REFERENCE_ONLY** |
| Licença | MIT |
| Confiança | Alta para evidência estática citada. Desempenho e ambiente-alvo pendentes. |

## 1. Identificação e escopo

A ficha descreve alocador, classes e concorrência, com base na árvore e documentação fixadas no cabeçalho.

## 2. Evidência e estrutura observada

No pino `469e8522e92e5886df754ce68990c67d3e2c1fb8`, o alocador C++23 mantém a API `abc` e exports fracos de `malloc`/equivalentes. Há classes por trabalhador para objetos pequenos, árvore buddy de Fibonacci por janelas para blocos paginados, mapeamento dedicado para blocos grandes e fila de liberação remota. O orçamento de prefault e a retenção podem reduzir picos de latência às custas de memória; a configuração documentada de amd64 pode manter 24 MiB adicionais por trabalhador.

## 3. Dependências e fronteiras

**Toolchain e direitos.** O procedimento Linux usa C++23/GCC, GNU binutils e Python ≥3.12, com Ninja para testes. Há bateria ABI/multithread e QEMU para ARM. O MIT cobre o projeto. O README registra Boost Software License para os headers de micron, fixando a instalação em micron 1.10.2, ABI 9. Os resultados de benchmark usam outro pino de micron e devem ser reproduzidos com a configuração realmente avaliada. [README, API, setup e resultados](https://github.com/rfgplk/fibmalloc/blob/469e8522e92e5886df754ce68990c67d3e2c1fb8/README.md) · [Região Fibonacci](https://github.com/rfgplk/fibmalloc/blob/469e8522e92e5886df754ce68990c67d3e2c1fb8/src/fib_region.hpp) · [Fila remota](https://github.com/rfgplk/fibmalloc/blob/469e8522e92e5886df754ce68990c67d3e2c1fb8/src/mpsc_free.hpp) · [MIT](https://github.com/rfgplk/fibmalloc/blob/469e8522e92e5886df754ce68990c67d3e2c1fb8/LICENSE) · [micron 1.10.2](https://github.com/rfgplk/micron.cpp/tree/b0a8e79867e2974f406c44ce04318a7e9d2af65b)

## 4. Adequação ao Lia

Benchmark dos autores em Linux é misto e TCMalloc ficou à frente do default em 13 dos 18 casos; o baseline padrão do Forge, o ABI Windows/MSVC e o impacto no Unreal permanecem sem evidência. Acionar a bancada apenas se perfis do componente nativo expuserem contenção ou latência de alocações.

## 5. Build, testes e CI

Comparar alocador real já usado e fibmalloc com alocação/liberação explícitas em módulo isolado, cobrindo cargas em rajada, alinhamento, liberação entre threads, falha e encerramento de workers. Medir p50/p99/p99,9, custo de aquecimento, reservado/comprometido/RSS e retorno pós-ociosidade; exigir ausência de cruzamento de ponteiros entre alocadores e regressões de corretude. Para Unreal, primeiro compilar para a toolchain alvo e usar o mecanismo existente como baseline; uma troca global seria outra decisão arquitetural. Para Electron/V8/Chromium, diagnosticar por processo, heap e memória nativa, pois o alocador isolado só afeta o módulo que o chama. Não houve build nesta rodada. [Resultados pareados](https://github.com/rfgplk/fibmalloc/blob/469e8522e92e5886df754ce68990c67d3e2c1fb8/benches/results/allocation-profile/paired.csv) · [Configuração de retenção](https://github.com/rfgplk/fibmalloc/blob/469e8522e92e5886df754ce68990c67d3e2c1fb8/README.md#L214-L232)

## 6. Riscos e caso negativo

Na prova isolada, incluir cargas com quantidade variável de threads e registrar memória comprometida separadamente da reservada.

## 7. Maturidade e recomendação

O adendo classifica prioridade separadamente da recomendação de reaproveitamento. A revisão de código/licença cobre os componentes e links citados nesta ficha.

## 8. Próximos passos

Aplicar o teste mínimo ao contrato existente e encaminhar o resultado ao responsável indicado no handoff.

## 9. Execução nesta rodada

Inspeção estática e consulta ao monitor. Execução de upstream, medições no alvo Windows e adoção pendentes.

## 10. Checkpoint

[Pinos, ordem de transferência e procedimento de monitoramento](../../audits/upstream-2026-12-16/ADENDO-2026-12-17.md).
