# Mochi2D · leitor Cubism e WebGL como referência de interoperabilidade

| Campo | Valor |
|---|---|
| ID | `LR-UI-017` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P1 |
| Categoria | ui |
| Projetos beneficiados | Lia Avatar, Forge |
| Fontes | [Árvore no pino](https://github.com/waifucave/Mochi2D/tree/c9076b1e1454332750061774a80dccf999231264) |
| SHA completo | `c9076b1e1454332750061774a80dccf999231264` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · API e árvore no pino |
| HEAD atual | `c9076b1e1454332750061774a80dccf999231264` |
| Versão/commit analisado | `c9076b1e1454` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `c9076b1e1454` · estável GitHub `—` |
| Recomendação | **REFERENCE_ONLY** |
| Licença | MIT para código; modelos e terceiros por componente |
| Confiança | Alta para evidência estática; execução no alvo pendente. |

## 1. Identificação e papel

Runtime TypeScript e WebGL para importar e avaliar Cubism direto. A referência echan é a documentação do schema Mochi2D, no projeto waifucave/Mochi2D. Nenhum código executável ou modelo Mochi2D é carregado pelo echan. [README][readme] · [Atribuição echan](../echan/REPORT.md#6-licencas-por-componente)

## 2. Evidência no código

Há leitor .moc3 v1–v6, inventário de campos, avaliação do mesh e infraestrutura de comparação. O catálogo de conformance documenta testes de saída numérica e pixels. Resultados bit/pixel idênticos são do corpus e cenários declarados pelo mantenedor. [Schema][schema] · [Conformance][conformance]

## 3. Contrato e dependências

Mochi2D lê .moc3 e sidecars de mídia, expressão, física, pose e movimento. O runtime publicado separa APIs estáveis e experimentais e usa WebGL no viewer. Serve como braço independente de comparação com a conversão P2LRT. [README][readme]

## 4. Proveniência

O mantenedor descreve processo clean-room com código em grande parte produzido por agentes Claude. É uma declaração documentada no pino. Auditoria legal independente e comparação de cada componente ficam pendentes. [Processo clean-room][cleanroom]

## 5. Licenças

Código de autoria declarado MIT. Avisos de terceiros têm seção própria. README indica que a amostra Mochi é MIT e alerta que o MIT não concede direitos de patentes, citando glue e blend shapes como áreas a verificar. Modelos de outros fornecedores têm seus termos. Nenhum asset entrou no Asset Bank. [Licença][license] · [Terceiros][third] · [Amostra e aviso de patentes][readme]

## 6. Maturidade e limites

Há API, viewer e suite de conformidade no pino. A janela de releases GitHub retornou sem estável para este checkpoint. A compatibilidade com os modelos e dados usados no Forge/Avatar é pendente. [Checkpoint](../../data/inventory/upstream-checkpoint-2026-12-17-echan.json)

## 7. Adequação ao Avatar

Usar como referência para controles de fidelidade ou comparador independente, incluindo máscaras comuns como controle positivo e composição offscreen v6 e glue de blend shapes como controles de perda. O Core nativo preserva o contrato e recebe resultados por adaptador somente se houver necessidade de interoperar. Compatibilidade Cubism para publicação permanece sujeita à análise dos componentes e modelos da via escolhida.

## 8. Prova mínima proposta

Comparar um rig autoral em referenciais fixos por OpenGL/WebGL e rota P2LRT. Usar keyforms no intervalo e nas bordas, clipping aninhado e ordem dinâmica. Registrar drivers, hashes, perdas, diferenças de pixels e tempo CPU/GPU. Reportar separadamente o braço com SDK oficial caso direitos e ambiente já permitam.

## 9. Windows e execução

A arquitetura WebGL é plausível para Electron/Windows. Medir backend e desempenho na RX 580 antes de homologar. Nenhum código do runtime ou suite foi executado nesta missão.

## 10. Disposição

**REFERENCE_ONLY** como documentação de formato e candidato de comparação das rotas. [Handoff](../../audits/upstream-2026-12-16/ADENDO-ECHAN-2026-12-17.md)

[readme]: https://github.com/waifucave/Mochi2D/blob/c9076b1e1454332750061774a80dccf999231264/README.md
[schema]: https://github.com/waifucave/Mochi2D/blob/c9076b1e1454332750061774a80dccf999231264/src/core/moc/schema.ts
[conformance]: https://github.com/waifucave/Mochi2D/blob/c9076b1e1454332750061774a80dccf999231264/docs/conformance.md
[cleanroom]: https://github.com/waifucave/Mochi2D/blob/c9076b1e1454332750061774a80dccf999231264/CLEANROOM.md
[license]: https://github.com/waifucave/Mochi2D/blob/c9076b1e1454332750061774a80dccf999231264/LICENSE
[third]: https://github.com/waifucave/Mochi2D/blob/c9076b1e1454332750061774a80dccf999231264/THIRD_PARTY_NOTICES.md
