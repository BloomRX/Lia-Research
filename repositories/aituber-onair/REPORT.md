# AITuber OnAir — um consumidor de streaming com módulos separados

| Campo | Valor |
| --- | --- |
| ID | `LR-UI-011` |
| Nome | `shinshin86/aituber-onair` |
| Tipo | repositorio |
| Licença | MIT para código autoral. Exemplos de voz, avatares, Cubism/Inochi2D e serviços exigem conferência própria. |
| Fonte oficial | https://github.com/shinshin86/aituber-onair |
| Fontes | `shinshin86/aituber-onair@4dfd3b8fcaf3f720bbb35977aed04275d1d13d13` |
| Categoria | Bibliotecas TypeScript de chat, voz e eventos com exemplos Web de streaming |
| Projetos beneficiados | Avatar Core/2D, Desktop/Waifu e Agent Hub |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | REFERENCE_ONLY · avaliar os contratos nas bancadas existentes |
| Decisão de adoção | — nenhuma registrada |
| Versão analisada | `shinshin86/aituber-onair@4dfd3b8fcaf3f720bbb35977aed04275d1d13d13` · HEAD da branch padrão. Release separada: @aituber-onair/core@0.26.39 |
| SHA completo | `4dfd3b8fcaf3f720bbb35977aed04275d1d13d13` |
| Proveniência do SHA | **medido por nós** via GitHub GraphQL, árvore e leituras no pin |
| HEAD atual | `4dfd3b8fcaf3f720bbb35977aed04275d1d13d13` |
| Data | 2026-12-14 |
| Última verificação | 2026-12-14 |
| Upstream conferido | 2026-12-14 · branch padrão e última release estável |
| Confiança | Alta para os arquivos citados. Empacotamento, desempenho e estabilidade seguem sem confirmação própria. |
| Próxima revisão | 2027-02-12 ou no gate da bancada citada |

## Evidências e oportunidades

`core` reexporta contratos de provedores de `chat` e de `voice` e expõe eventos locais. Os exemplos incluem personagem em WebGL e variantes de avatares. O ganho para a Lia é definir um consumidor que aplique eventos de fala/expressão com carimbo de tempo e controle de prioridade pelo host. Um comentário externo chega como dado de espectador e ações com efeito passam pelos mecanismos já existentes, conforme o escopo autorizado. [API pública](https://github.com/shinshin86/aituber-onair/blob/4dfd3b8fcaf3f720bbb35977aed04275d1d13d13/packages/core/src/index.ts) · [Eventos](https://github.com/shinshin86/aituber-onair/blob/4dfd3b8fcaf3f720bbb35977aed04275d1d13d13/packages/core/src/core/EventEmitter.ts) · [Exemplos](https://github.com/shinshin86/aituber-onair/blob/4dfd3b8fcaf3f720bbb35977aed04275d1d13d13/README.md)

## Limites e teste focal

A disponibilidade de provedores anunciados no changelog depende de catálogo remoto, preço e termos. O ensaio pertinente usa comentários sintéticos, voz local e avatar próprio. Medir fila, atraso, descarte de eventos expirados, interrupção e fronteira entre eventos de apresentação e ações autorizadas. Testes do projeto e exemplos ficam registrados como upstream. O custo e a viabilidade do percurso Windows/RX 580 permanecem sem medição. [Manifesto](https://github.com/shinshin86/aituber-onair/blob/4dfd3b8fcaf3f720bbb35977aed04275d1d13d13/packages/core/package.json) · [Licença](https://github.com/shinshin86/aituber-onair/blob/4dfd3b8fcaf3f720bbb35977aed04275d1d13d13/LICENSE) · [Termos da voz de exemplo](https://github.com/shinshin86/aituber-onair/blob/4dfd3b8fcaf3f720bbb35977aed04275d1d13d13/demo/mesh-avatar-chat/licenses/miko-voice-NOTICE.md)
