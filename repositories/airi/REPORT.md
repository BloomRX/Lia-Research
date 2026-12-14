# AIRI — referência de interação para Desktop/Waifu

| Campo | Valor |
| --- | --- |
| ID | `LR-UI-007` |
| Nome | `moeru-ai/airi` |
| Tipo | repositorio |
| Licença | MIT na raiz para código autoral. Skills, motores, modelos, artes e binários de terceiros mantêm termos próprios. |
| Fonte oficial | https://github.com/moeru-ai/airi |
| Fontes | `moeru-ai/airi@cb3c15907a33f8c04a76184d383c0344227a13a5` |
| Categoria | Companion com stages Web/Vue e desktop Electron, infraestrutura de voz e renderizadores |
| Projetos beneficiados | Desktop/Waifu, Avatar 2D/3D e Agent Hub |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | REFERENCE_ONLY · avaliar os contratos nas bancadas existentes |
| Decisão de adoção | — nenhuma registrada |
| Versão analisada | `moeru-ai/airi@cb3c15907a33f8c04a76184d383c0344227a13a5` · HEAD da branch padrão. Release separada: v0.16.1 |
| SHA completo | `cb3c15907a33f8c04a76184d383c0344227a13a5` |
| Proveniência do SHA | **medido por nós** via GitHub GraphQL, árvore e leituras no pin |
| HEAD atual | `cb3c15907a33f8c04a76184d383c0344227a13a5` |
| Data | 2026-12-14 |
| Última verificação | 2026-12-14 |
| Upstream conferido | 2026-12-14 · branch padrão e última release estável |
| Confiança | Alta para os arquivos citados. Empacotamento, desempenho e estabilidade seguem sem confirmação própria. |
| Próxima revisão | 2027-02-12 ou no gate da bancada citada |

## Evidências e oportunidades

A auditoria [LR-LIC-003](../../projects/lia-agent-hub/skills/AIRI-AND-ALETHE-PROVENANCE.md) já cobre a emenda de Skills vendorizadas. A [reauditoria de 10/12](../../audits/TECH-TRANSFER-2026-11-28.md#reauditoria-seletiva-dos-upstreams--2026-12-10) já examinou v0.16.0 e o HEAD `d7349d28ae13`. Esta ficha cataloga o produto e o delta.

A release [v0.16.1](https://github.com/moeru-ai/airi/releases/tag/v0.16.1), publicada em 12/12, descreve cartões de aprovação para compartilhar ou alterar memória compartilhada e salvar receitas. Também relata ajustes de enquadramento de Live2D fora do centro e restauração de pose ao trocar idle. Suas notas são evidência do release. Os arquivos a seguir são da branch padrão no pin da ficha.

| Evidência | Achado e destino |
| --- | --- |
| [Streaming de voz](https://github.com/moeru-ai/airi/blob/cb3c15907a33f8c04a76184d383c0344227a13a5/packages/stage-ui/src/libs/speech/streaming-session.ts) | Sessão inicia por WebSocket, envia texto e fim, e cancela via `AbortSignal`. Referência de contrato para o Desktop alinhar TTS, legenda e Avatar quando o usuário interrompe. |
| [Expressões Live2D](https://github.com/moeru-ai/airi/blob/cb3c15907a33f8c04a76184d383c0344227a13a5/packages/stage-ui-live2d/src/contexts/expressions.ts) · [Lip sync VRM](https://github.com/moeru-ai/airi/blob/cb3c15907a33f8c04a76184d383c0344227a13a5/packages/stage-ui-three/src/composables/vrm/lip-sync.ts) | Módulos separados de apresentação. O VRM converte pesos vocálicos compartilhados do wLipSync em expressões. Serve de referência para testar o mesmo evento sonoro em 2D e 3D com os adaptadores da Lia. |
| [Manifesto desktop](https://github.com/moeru-ai/airi/blob/cb3c15907a33f8c04a76184d383c0344227a13a5/apps/stage-tamagotchi/package.json) · [Licença](https://github.com/moeru-ai/airi/blob/cb3c15907a33f8c04a76184d383c0344227a13a5/LICENSE) | Build Windows explicitado por Electron Builder. Compatibilidade, consumo e qualidade em Ryzen 5500/RX 580 seguem sem medição. Direitos são por componente. |

## Critério para reabrir

Um ensaio local com TTS e texto próprios deve parar áudio, boca e legenda sem deixar buffers de uma fala antiga reaparecerem. Para memória/receitas, o Desktop pode testar aprovação por escopo, recusa e retomada com fixtures. O Hub preserva a análise de Skills na ficha já existente.
