# OpenSky

| Campo | Valor |
|---|---|
| ID | `LR-UI-015` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P0 |
| Categoria | ui |
| Projetos beneficiados | Lia Desktop, Agent Hub, Alethe |
| Fontes | [Árvore no pino](https://github.com/saadkamal/opensky/tree/555e01187c0e506b66cf186341f3ff167648475c) · [Releases oficiais](https://github.com/saadkamal/opensky/releases) |
| SHA completo | `555e01187c0e506b66cf186341f3ff167648475c` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** — GitHub API e árvore no pino |
| HEAD atual | `6f30a269d2c456c131eec6325176f73a02a6762c` |
| Versão/commit analisado | `555e01187c0e` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `6f30a269d2c4` · estável `v0.8.0` · pré-release `—` · **mudou desde a análise** |
| Recomendação | **ADAPT** |
| Licença | MIT |
| Confiança | Alta para evidência estática citada. Desempenho e ambiente-alvo pendentes. |

## 1. Identificação e escopo

A ficha descreve percepção e executor por SO, com base na árvore e documentação fixadas no cabeçalho.

## 2. Evidência e estrutura observada

O código Windows usa UI Automation via adaptador Node e C# para enumerar controles sem depender da interpretação de pixels. A busca filtra campos de senha e controles fora da tela ou desabilitados. O guard pode pedir confirmação para ações sensíveis ou de risco desconhecido. Revalida o controle UIA identificado, ou a aparência da região para um alvo sem identidade conhecida. No modo headless, o terminal confirma o lote e o runner revalida alvo e geometria antes dos efeitos. No Desktop, os modos de confirmação podem dispensar prompts para classes de ações. A seleção numerada e os passos sensíveis de workflow preservam revisão. A documentação explicita uma janela de corrida de foco no Windows. O README anuncia instalador Windows x64. Até o pino analisado, as demonstrações públicas consultadas eram de macOS. Nenhum executável foi baixado ou aberto. [README](https://github.com/saadkamal/opensky/blob/555e01187c0e506b66cf186341f3ff167648475c/README.md) · [Adaptador Windows](https://github.com/saadkamal/opensky/blob/555e01187c0e506b66cf186341f3ff167648475c/app/controls/windows.js) · [Guard](https://github.com/saadkamal/opensky/blob/555e01187c0e506b66cf186341f3ff167648475c/app/controls/guard.js) · [Aprovação headless](https://github.com/saadkamal/opensky/blob/555e01187c0e506b66cf186341f3ff167648475c/app/headless/approve.js) · [Revalidação do lote](https://github.com/saadkamal/opensky/blob/555e01187c0e506b66cf186341f3ff167648475c/app/headless/runner.js)

## 3. Dependências e fronteiras

**Consentimento e destinos de dados.** O cliente combina Electron/Node, permissões do SO e componentes por plataforma. A seleção de controles via UIA pode funcionar sem modelo. Há serviços locais opcionais, incluindo transcrição e visão. O modo Codex pode enviar capturas e prompts selecionados. Gemini Live pode transmitir microfone e tela, a depender do modo. A política de retenção reporta escrita temporária de mídia em modos locais e workflows persistidos em claro. A licença do código raiz é MIT. Pesos, SDKs e termos dos provedores devem ser avaliados separadamente. A observação do monitor já avançou 14 commits sobre o pino inspecionado, com mudanças também em guard e serviços locais. [Política de segurança](https://github.com/saadkamal/opensky/blob/555e01187c0e506b66cf186341f3ff167648475c/SECURITY.md) · [Serviços locais](https://github.com/saadkamal/opensky/blob/555e01187c0e506b66cf186341f3ff167648475c/app/local-services.js) · [Diferenças posteriores](https://github.com/saadkamal/opensky/compare/555e01187c0e506b66cf186341f3ff167648475c...6f30a269d2c456c131eec6325176f73a02a6762c)

## 4. Adequação ao Lia

Desktop/Stage controla percepção e consentimento, Hub descreve capacidades e o executor existente produz recibos.

## 5. Build, testes e CI

Experimentar percepção → proposta → confirmação → revalidação → efeito registrado, usando aplicativo próprio de teste e entradas sintéticas. Cobrir mudança de foco e de alvo, cancelamento, tentativa de agir após expiração, campo de senha, sessão sem rede e janela inacessível ao executor comum. Aceite inicial exige zero efeitos fora do alvo aprovado, recibo por resultado e métricas separadas de CPU, RAM e latência com/sem voz. Manter Kokoro como referência de síntese. O baseline UIA pode ser testado independentemente da RX 580. Os modos de visão/voz local e a experiência Windows seguem sem medições.

## 6. Riscos e caso negativo

Em sessão local, medir também arquivos temporários residuais após encerramento abrupto.

## 7. Maturidade e recomendação

O adendo classifica prioridade separadamente da recomendação de reaproveitamento. A revisão de código/licença cobre os componentes e links citados nesta ficha.

## 8. Próximos passos

Aplicar o teste mínimo ao contrato existente e encaminhar o resultado ao responsável indicado no handoff.

## 9. Execução nesta rodada

Inspeção estática e consulta ao monitor. Execução de upstream, medições no alvo Windows e adoção pendentes.

## 10. Checkpoint

[Pinos, ordem de transferência e procedimento de monitoramento](../../audits/upstream-2026-12-16/ADENDO-2026-12-17.md).
