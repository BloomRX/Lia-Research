# audits/ — conferência periódica dos objetos já pesquisados

| Campo | Valor |
|---|---|
| Natureza | verificação de existência, versão e licença no upstream |
| Não é | releitura de conteúdo, nem nova pesquisa |
| Saída bruta | `data/inventory/upstream-reaudit-2026-11-20.tsv` (22 objetos) · `data/inventory/upstream-reaudit-2026-11-28.tsv` (61) · `data/inventory/internal-{repos,trees,components,access,files-read}-2026-11-28.tsv` (35 · 35 · 47 · 26 · 43) · `data/inventory/internal-{repoint,recovery-tracking}-2026-11-29.tsv` (35 · 47) · `data/inventory/internal-consolidation-map-2026-11-29.tsv` (47 × 12, releitura por família e classe de origem) |

Aqui ficam os digests das rodadas de conferência: o que ainda existe, qual é o HEAD,
o que mudou desde a versão analisada, se a licença declarada pela API bate com o arquivo
do repositório. Confirmar que o objeto existe **não** promove estado de pesquisa — só
evita publicar link morto e dá gatilho de revisão.

| Rodada | Objetos | Resultado |
|---|---|---|
| `audits/REAUDIT-2026-11-20.md` | 22 | 22 existem; 10 com commits novos desde a análise; 0 links mortos |
| `audits/PROVENANCE-2026-11-20.md` | 23 | SHA analisado de cada objeto; 21 com 40 caracteres, 2 organizações incompletas por desenho |
| `audits/REPORT-2026-11-20-fase7.md` | — | relatório final da rodada: 7 fases, números, testes, bloqueios, pendências |
| `audits/TECHNICAL-REAUDIT-2026-11-20.md` | 22 | reavaliação de conteúdo: 3.576 commits no intervalo, 5 suítes executadas, 8 bloqueios por toolchain |
| `audits/REAUDIT-2026-11-28.md` | **61** | varredura com `commits?since` e release: 54 existem · 2 com 404 · 2 arquivados · 22 com ≥30 commits novos · 0 recomendações alteradas · 5 defeitos de medição achados e consertados na própria ferramenta |
| `audits/RECONCILIACAO-OPERACIONAL-2026-11-26.md` | 5 projetos | conferência de ponteiros dos índices de projeto (não é varredura de upstream) |
| `audits/RECOVERY-FOLLOWUP-2026-11-29.md` | **35 ponteiros · 47 linhas** | **conferência e acompanhamento**, não nova varredura: o que se mexeu depois da rodada 33 (3 dos 35 ponteiros — o Studio **mesclou** o contrato de animação na `main`, o Hub abriu PR do verificador, o Desktop moveu o gate de avatar), a régua de **5 estados** por componente e a **Rodada 04** da issue #1 consolidada em 6 frentes + 6 oportunidades; 0 execuções, 0 decisões tomadas, 0 produtos alterados . O §10 acrescenta a releitura das 47 linhas pela diretriz `DR-0024` (consolidação funcional, não fragmentação): **0** linhas pedem módulo novo |
| `audits/INTERNAL-RECOVERY-2026-11-28.md` | **35 branches · 47 componentes** | **inventário primeiro-party**, não conferência de upstream: o que a casa já escreveu de si mesma e onde está (13/14 repositórios têm branch à frente da `main`; 574 commits fora da `main`); 44 handoffs, 3 linhas vermelhas, 8 retificações; **0** dossiês novos, **0** `estado_pesquisa` alterados, **0** ensaios |
| `audits/TECH-TRANSFER-2026-11-28.md` | 15 sondados · 14 na fila | **síntese de transferência**, não conferência: consolida as Rodadas 01–03 da issue #1 em 5 frentes com requisito, aceite e risco de licença; 0 dossiês novos, 0 `estado_pesquisa` alterados |

- [Auditoria arquitetural do ecossistema Lia, 16/12](AUDITORIA-ARQUITETURAL-LIA-2026-12-16.md) · matriz de responsabilidades, evidências por pino e adendo P0 dos pilotos 03–07.

Voltar: `README.md` · `catalog/README.md`
