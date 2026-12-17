# E-chan P0 · handoff de companhia, rig e interoperabilidade

**Decisão proposta.** Absorver padrões de overlay, eventos semânticos e cancelamento de fala nos componentes que já existem. Lia oferece interação e estado de companhia, Avatar avalia e reproduz, Forge produz e prepara assets. Hub mantém capacidades e supervisão. Studio oferece o contexto de projeto e sessão e pode emitir eventos opt-in. A ficha P0 inclui matriz de riscos, releases, dependências e testes mínimos. [LR-UI-016](../../repositories/echan/REPORT.md)

## Prioridade de transferência

1. **P0 · Lia e Avatar.** Reusar a arbitragem e os visemas existentes, separar relógio de áudio/visema da geração de texto e comprovar cancelamento com Kokoro. Implementar comportamento local da State Tree por evento com orçamento, escopo, prioridade e cooldown, após a aprovação da prova.
2. **P0 · Lia e Hub.** Testar overlay Electron, alfa e DPI com um rig próprio. Provar isolamento entre perfis e origem das mensagens antes de ligar eventos do Studio. Registrar somente dados necessários para o recibo.
3. **P0 · Forge e Avatar.** Preservar arte e formatos autorais e testar paridade em uma fixture independente. Tratar o conversor Cubism→P2LRT como ponte potencial com perdas. Tratar redistribuição de runtime, direitos de modelos e contratos Cubism como gates separados.
4. **P1 · Forge.** Reusar como referência os gates de poses/exports de Live2D From Image. Mochi2D fica como comparador de interoperabilidade. [Fila de testes](../../repositories/echan/REPORT.md#9-bancada-e-compatibilidade)

## Catálogo e monitor

Busca por identidades normalizadas no catálogo canônico, refs e índices de pesquisas anteriores. Live2D From Image e Mochi2D estavam ausentes nesse recorte. O NoLang de nome semelhante já tem investigação própria. PSD2Live já foi investigado no contexto LangCore, permanece sem ficha duplicada e agora tem observação direta no watcher. [LR-FORGE-054](../../repositories/langcore-vts-kit/REPORT.md) · [NoLang, PR #23](https://github.com/BloomRX/Lia-Research/pull/23)

| Fonte | Pino inspecionado / observado | Release GitHub observada | Registro |
|---|---|---|---|
| echan | [`9f921936d541`](https://github.com/shino369/echan/commit/9f921936d541e080cbb4aa902a3add72fc9d10b6) | v0.3.1 | [LR-UI-016](../../repositories/echan/REPORT.md) |
| Live2D From Image | [`151370d86e8a`](https://github.com/shino369/live2d-from-image/commit/151370d86e8ae969c827e16e540b6d611adbcd30) | v1.0 | [LR-FORGE-073](../../repositories/live2d-from-image/REPORT.md) |
| Mochi2D | [`c9076b1e1454`](https://github.com/waifucave/Mochi2D/commit/c9076b1e1454332750061774a80dccf999231264) | Sem estável na janela | [LR-UI-017](../../repositories/mochi2d/REPORT.md) |
| PSD2Live | [`52ecd2846ecf`](https://github.com/tsunehimatoi/psd2live/commit/52ecd2846ecfd352c47764ee4d03dfc9a1d77ccb) | v3.15.0 estável, v3.12.0 pré-release histórica | [LR-FORGE-054](../../repositories/langcore-vts-kit/REPORT.md) e [licenças na ficha echan](../../repositories/echan/REPORT.md#6-licenças-por-componente) |

As quatro fontes responderam. O TSV passou de 409 a 413 alvos. O [suplemento focal](../../data/inventory/upstream-checkpoint-2026-12-17-echan.json) preserva o [suplemento anterior](../../data/inventory/upstream-checkpoint-2026-12-17-addendum.json) como predecessor imediato. A próxima leitura semanal deve usar como predecessor o último checkpoint integral. SHA-256 do suplemento focal `e99a362f6ab660ad39cdc9e2f14ce94ee88857b29229c3132a594e4b77d971f7`.

## Reprodução e alcance

```sh
python3 tools/check_upstream.py snapshot \
  --input data/inventory/upstream-watch-targets.tsv \
  --previous data/inventory/upstream-checkpoint-2026-12-17-addendum.json \
  --output work/echan-monitor-next.json \
  --critical shino369/echan --critical shino369/live2d-from-image \
  --critical waifucave/Mochi2D --critical tsunehimatoi/psd2live

python3 tools/validate.py --today 2026-12-17 --quiet
python3 -m unittest discover -s tools
```

Criar o diretório de saída de scratch antes da reprodução. A nova consulta observa a data em que for executada. Tokens, chamadas acumuladas, modelo/esforço efetivo, duração e retrabalho por fonte `not_reported`. Fixture de overlay Windows, síntese, latência e desempenho seguem pendentes. A coleta conferiu tags, caminhos de fonte e hashes dos arquivos de runtime. Nenhum asset de personagem foi baixado ou incorporado.

## Revisão independente

A revisão confirmou as árvores fixadas, o checkpoint 4/4 e os hashes dos dois arquivos de runtime. A ficha registra a divergência do aviso echan sobre a origem dos binários na importação e a ausência do aviso MIT nas pastas geradas. A bancada diferencia máscaras comuns, suportadas pela conversão, dos controles negativos de composição offscreen v6 e glue de blend shapes. Ajustes da revisão aplicados. Nenhum upstream foi executado.
