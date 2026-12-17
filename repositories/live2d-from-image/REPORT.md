# Live2D From Image · Skill de autoria e exportação 2D

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-073` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P1 |
| Categoria | creative |
| Projetos beneficiados | Lia Forge, Avatar |
| Fontes | [Árvore no pino](https://github.com/shino369/live2d-from-image/tree/151370d86e8ae969c827e16e540b6d611adbcd30) |
| SHA completo | `151370d86e8ae969c827e16e540b6d611adbcd30` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · API e árvore no pino |
| HEAD atual | `151370d86e8ae969c827e16e540b6d611adbcd30` |
| Versão/commit analisado | `151370d86e8a` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `151370d86e8a` · estável GitHub `v1.0` |
| Recomendação | **REFERENCE_ONLY** |
| Licença | MIT para código; E-chan e componentes externos separados |
| Confiança | Alta para evidência estática; execução no alvo pendente. |

## 1. Identificação e relação

Skill de autoria de shino369 extraída de kyoten-skills. Opera sobre arte frontal, PNGs separados ou PSD. Produz viewer WebGL standalone e exportações Cubism/VTube Studio via PSD2Live. Este upstream é distinto de mvrks-inc/image-to-live2d, cuja pesquisa P0 permanece na PR #23. [README][readme] · [NoLang, PR #23](https://github.com/BloomRX/Lia-Research/pull/23)

## 2. Evidência no código

`studio.py` encadeia importação, construção e exportação via PSD2Live. `verify_web.mjs` verifica output Web e seu contrato. Há scripts separados para normalizar partes, analisar rigs e tracking. A rota de PNG único admite um ambiente See-through local, e as rotas de PNGs/PSD preparados evitam repetir separação. [Skill][skill] · [Pipeline][studio] · [QA Web][qa]

## 3. Dependências

Scripts Python/Node e PSD2Live externo via MCP headless. O comando E2E do autor no pino informa PSD2Live 3.10.0. Fixar versões por receita. A opção See-through exige revisão independente dos pesos e refiner aplicáveis. [README][readme]

## 4. Contrato de transferência

echan extrai `WEB_UI` e P2LRT de um formato específico de viewer. A portabilidade se apoia em manifesto e bytes de rig. Modelos, clips, lip sync e tracking precisam de fixture específica de exportação e consumo. [Importador echan](../echan/REPORT.md#5-cubism-para-p2lrt-v2-e-rota-do-viewer)

## 5. Direitos

O MIT do código e Skill exclui personagem, arte e modelo E-chan. Guias e scripts apontam para ferramentas e imagens sujeitas aos próprios direitos. O branch da demo declara avisos separados. [Licença][license] · [Direitos da demo][readme]

## 6. Maturidade e lacunas

A demonstração usa arte adicional para roupas alternativas e mãos erguidas, e a versão Web reduzida tem uma animação exclusiva. Nenhuma dessas evidências certifica reconstrução automática geral ou igualdade entre saídas WebGL/Cubism. O comando E2E, leitura de teste e observações do autor têm evidência distinta da execução pelo Research. [Demonstração e E2E][readme]

## 7. Adequação ao Forge

Aproveitar no C2/C3 a entrega com planilha de poses, originais preservados, oclusões verificadas e manifesto de capacidades por formato. A conversão externa referida no LR-FORGE-054 permanece com decisão própria. [LangCore/PSD2Live](../langcore-vts-kit/REPORT.md)

## 8. Prova mínima proposta

Usar PSD autoral com cabelo em duas profundidades e dois olhos/máscara. Exportar nove poses mais piscar durante fala. Comparar alinhamento, oclusão, inventário, vínculo hash→versão e perdas por rota. Suspender a prova de tracking ou geração se o orçamento de hardware ou direitos exceder o escopo.

## 9. Windows e execução

O autor documenta testes unitários Windows/Linux e browser simulado Linux. Desempenho e operação na RX 580 permanecem pendentes. Nenhum upstream instalado ou executado pelo Research. [CI declarada][readme]

## 10. Disposição

**REFERENCE_ONLY** para a Skill externa. Evoluir a receita já existente no Forge usando os checks de saída úteis. [Handoff](../../audits/upstream-2026-12-16/ADENDO-ECHAN-2026-12-17.md)

[readme]: https://github.com/shino369/live2d-from-image/blob/151370d86e8ae969c827e16e540b6d611adbcd30/README.md
[skill]: https://github.com/shino369/live2d-from-image/blob/151370d86e8ae969c827e16e540b6d611adbcd30/SKILL.md
[studio]: https://github.com/shino369/live2d-from-image/blob/151370d86e8ae969c827e16e540b6d611adbcd30/scripts/studio.py
[qa]: https://github.com/shino369/live2d-from-image/blob/151370d86e8ae969c827e16e540b6d611adbcd30/scripts/verify_web.mjs
[license]: https://github.com/shino369/live2d-from-image/blob/151370d86e8ae969c827e16e540b6d611adbcd30/LICENSE
