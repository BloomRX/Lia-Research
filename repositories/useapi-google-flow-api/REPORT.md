# useapi/google-flow-api — exemplos MIT para geração remota de mídia via UseAPI

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-052` |
| Nome | `useapi/google-flow-api` |
| Tipo | repositório de exemplos e integrações de cliente para um serviço externo |
| Fonte oficial | https://github.com/useapi/google-flow-api |
| Responsável | useapi.net |
| Versão analisada | `main@ed5aca48e52c72e5258671f079395b17783e2729` |
| SHA completo | `ed5aca48e52c72e5258671f079395b17783e2729` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · HEAD conferido pelo GitHub e pelo checkout |
| HEAD atual | `ed5aca48e52c72e5258671f079395b17783e2729` |
| Upstream conferido | 2026-12-11 · sem divergência entre HEAD e versão lida |
| Categoria | geração de mídia, workflows e execução assíncrona |
| Projetos beneficiados | Lia Forge e Lia Studio |
| Licença | MIT (CONFIRMED nos exemplos). Serviço UseAPI e Google Flow com termos próprios |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Recomendação | **REFERENCE_ONLY** · estudar os padrões de fila, aprovação de créditos e retomada |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-11 |
| Última verificação | 2026-12-11 |
| Próxima revisão | 2027-03-11 |
| Confiança | Alta para arquivos e documentação consultados. Sem validação de qualidade, latência ou disponibilidade das contas |

## 1. O que o repositório entrega

O código MIT contém clientes de exemplo em Node.js e Python, uma demo web de chat com o agente, fluxos n8n, plugin Dify e uma skill. Os clientes chamam a API hospedada da UseAPI. A documentação anuncia um MCP hospedado pelo mesmo fornecedor. As gerações dependem da conta conectada ao Google Flow. O repositório não fornece o backend do serviço, pesos nem inferência local. [README fixado](https://github.com/useapi/google-flow-api/blob/ed5aca48e52c72e5258671f079395b17783e2729/README.md) · [Licença](https://github.com/useapi/google-flow-api/blob/ed5aca48e52c72e5258671f079395b17783e2729/LICENSE) · [API](https://useapi.net/docs/api-google-flow-v1)

## 2. Evidência no código

| Frente | Evidência no código | Uso como referência |
|---|---|---|
| Lote de imagens | Prompts em JSON, referências, geração e download de resultados. O exemplo atual usa `nano-banana-3` por padrão | Forge pode organizar variações por entrada, revisão e artefato |
| Vídeo e continuidade | Exemplos Veo 3.1 Lite e Omni 1.2 Flash. O roteiro Omni estende clipes com referências por trecho | Comparar composição por clipe e continuidade entre revisões |
| Workflow de produto | O pipeline UGC guarda resultados intermediários em JSON. Submete clipes e consulta o estado dos jobs antes do upscale e da junção | Associar cada etapa ao seu próprio artefato e retomar a partir de evidência |
| Agente | A demo mostra mídia, anexos e aprovações de gastos no chat. O token da UseAPI pode entrar no `sessionStorage` por opção do usuário | Studio pode usar as próprias permissões e manter credenciais no cofre, fora do renderer |

[Imagens](https://github.com/useapi/google-flow-api/tree/ed5aca48e52c72e5258671f079395b17783e2729/images) · [Extensão de vídeo](https://github.com/useapi/google-flow-api/tree/ed5aca48e52c72e5258671f079395b17783e2729/omni-extend) · [Pipeline UGC](https://github.com/useapi/google-flow-api/blob/ed5aca48e52c72e5258671f079395b17783e2729/ugc-product-video/ugc-product-video.mjs#L384) · [Demo](https://github.com/useapi/google-flow-api/tree/ed5aca48e52c72e5258671f079395b17783e2729/demo)

## 3. Custo

A assinatura base da UseAPI estava anunciada a **US$ 15/mês**. Requisitos de plano e uso de créditos Flow variam por modelo e operação. Mensalidade e créditos Flow são custos separados. [Assinatura](https://useapi.net/docs/subscription) · [Créditos Flow](https://support.google.com/flow/answer/16353333)

## 4. Conta e privacidade

A documentação do fornecedor descreve vinculação por sessão do navegador Google, incluindo cookies de sessão utilizados pelo serviço externo. Isso amplia a fronteira de confiança para credenciais, mídia enviada e IDs de arquivos gerados. Os termos descrevem uma automação experimental de terceiro e atribuem ao usuário a verificação das regras do serviço de origem. A autorização do Google para essa rota específica e a retenção de mídia em cada rota ficam sem confirmação nesta auditoria. [Configuração documentada](https://useapi.net/docs/start-here/setup-google-flow) · [Termos e privacidade](https://useapi.net/docs/legal)

## 5. Licença

MIT cobre os exemplos versionados. API e MCP hospedados seguem condições do fornecedor. Insumos, imagem, voz e resultados dependem dos direitos e termos aplicáveis a cada uso. [Licença do código](https://github.com/useapi/google-flow-api/blob/ed5aca48e52c72e5258671f079395b17783e2729/LICENSE)

## 6. Limite do checkpoint

O script UGC só grava o conjunto de clipes após a coleta dos resultados. Uma interrupção entre a submissão e essa escrita pode levar a uma nova submissão na retomada. Esse caso vem da leitura estática, sem observação de cobrança. Um teste local com respostas simuladas pode interromper o processo nesse ponto e conferir o fluxo de retomada. [Código da etapa](https://github.com/useapi/google-flow-api/blob/ed5aca48e52c72e5258671f079395b17783e2729/ugc-product-video/ugc-product-video.mjs#L384)

## 7. Uso no Forge

Associar resultados aos prompts, referências e revisões. No consumidor, persistir os IDs individuais assim que forem aceitos e tratar respostas ambíguas sem reenvio automático.

## 8. Uso no Studio

Vincular a aprovação de gastos à ação e à estimativa exibidas. A sessão de desenvolvimento pode observar o recibo, com credenciais controladas pelo cofre do produto.

## 9. Estado de execução

Revisão estática. Nenhuma assinatura, conta, instalação, geração ou chamada autenticada foi usada.

## 10. Disposição

**REFERENCE_ONLY** no escopo desta pesquisa, com reaproveitamento de padrões de fila, checkpoints e aprovação. A ficha mantém separado o código de exemplo e o serviço de terceiros.
