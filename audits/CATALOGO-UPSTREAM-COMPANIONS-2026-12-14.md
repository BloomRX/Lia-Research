# Reauditoria do catálogo e referências de companions · 2026-12-14

| Campo | Valor |
| --- | --- |
| Base | Lia Research `89758bc587255679249c78eb2e37644987984fb3` + inventário da PR #16 `5e635eacf69ee585c51ae1aa8dbccae5fd955fc7` |
| Escopo | Todos os 94 itens registrados no catálogo estendido. Leitura focal de releases, diferenças e cinco famílias de companions |
| Estado | DOCUMENTED · STATIC_REVIEW_ONLY |
| Evidência | [Inventário por objeto](../data/inventory/upstream-reaudit-2026-12-14.tsv) · [Reauditoria anterior](TECH-TRANSFER-2026-11-28.md#reauditoria-seletiva-dos-upstreams--2026-12-10) |

## O que mudou no catálogo existente

| Sinal bruto da varredura | Itens |
| --- | ---: |
| HEAD diverge do pin analisado | 30 |
| Sem pin, HEAD tem data posterior à última verificação | 18 |
| HEAD coincide com o pin | 19 |
| Sem pin, sem sinal posterior aparente pela data do HEAD | 4 |
| Fonte oficial fora do GitHub com referência histórica na Lia | 12 |
| Sem um upstream GitHub único resolvido | 8 |
| Upstream sem confirmação pública | 2 |
| Repositório sem HEAD acessível | 1 |

Há **24 releases estáveis cuja data é posterior à última verificação do item**. Releases e divergências podem referir-se ao mesmo objeto. Entre as divergências, pelo menos CharMorph, MMD Tools e Wiggle 2 coincidem com o HEAD já registrado no catálogo anterior. Animama também coincide com o [HEAD registrado em 10/12](TECH-TRANSFER-2026-11-28.md#reauditoria-seletiva-dos-upstreams--2026-12-10). Os 18 sinais por data não quantificam commits. As oito entradas sem upstream único incluem serviços, coleções ou pesquisas com várias fontes. As doze fichas de add-ons e produtos comerciais cuja origem está fora do GitHub aparecem separadamente. A referência histórica ao repositório Lia 3d-create foi excluída como indicador de atualização desses fornecedores. Datas, licenças declaradas pela API e branch padrão são observações. A ficha do objeto preserva a revisão estudada.

| Prioridade | Delta verificado | Transferência |
| --- | --- | --- |
| **P0 · LangCore Live2D Studio** | Em 14/12, o repositório público existe, o GraphQL devolve `defaultBranchRef=null`, o REST de commits devolve 409 “Git Repository is empty” e `git ls-remote --symref` devolve saída vazia com status zero. O kit externo `langcore-vts-kit` manteve o pin. | Preservar o histórico v1.1.0. Pausar a obtenção do upstream direto até haver referência pública verificável. Não há evidência da causa. [Ficha atualizada](../repositories/langcore-live2d-studio/REPORT.md) |
| **P1 · Still2Rig PSD** | `v0.1.0` publica `still2rig-psd-runtime`. O wrapper fixado expõe `loadAvatar`, expressão, enquadramento, mouth input e ações sobre PSD em Canvas. | Forge e Avatar 2D podem comparar round-trip e render do mesmo PSD próprio, com caso negativo para expressão ausente. O npm e o navegador seguem sem execução. [Ficha atualizada](../repositories/still2rig-psd/REPORT.md) · [Release](https://github.com/shinshin86/still2rig-psd/releases/tag/v0.1.0) |
| **P1 · ai-memory** | `v3.7.5` sucede a v3.7.4 registrada. Entre os commits do release há correções para separar manifestos de vault de páginas-fonte e lidar com broken pipe em handoff/checkpoint. | Oferece casos negativos pontuais para as rotinas de retenção e retomada do Alethe. Artefato Windows anunciado, sem instalação. [Comparação oficial](https://github.com/akitaonrails/ai-memory/compare/v3.7.4...v3.7.5) |
| **P2 · Plannotator** | `v0.29.30` sucede a v0.29.28 registrada e documenta melhorias para diffs extensos e suporte do Inbox a PRs Forgejo/Gitea. A intermediária v0.29.29 registra preservação de marcas de arquivos vistos. | Studio pode usar marcas por revisão e paginação como referência para o painel de revisão existente. Latência é alegação da release. [v0.29.30](https://github.com/backnotprop/plannotator/releases/tag/v0.29.30) |
| **Conferência de baseline** | Pipecat continua em v1.18.0, Three.js em r187 e Animama em v0.1.7, com o mesmo HEAD Animama observado em 10/12. NanoLive2D Studio coincide com o pin `ca35275`. | Manter os ensaios e pinos existentes. O inventário registra movimentos de HEAD em Pipecat e Three.js. [Reauditoria de 10/12](TECH-TRANSFER-2026-11-28.md#reauditoria-seletiva-dos-upstreams--2026-12-10) |

## Abertura de fichas no catálogo

AIRI já constava da reauditoria de upstream e da auditoria das 28 Skills vendorizadas `LR-LIC-003`. O catálogo ganhou uma ficha de runtime. Animama e OpenJarvis já tinham fichas. Esta amostra acrescenta quatro famílias próximas com interfaces diferentes.

| Ficha | Recorte relevante para transferência |
| --- | --- |
| [LR-UI-007 · AIRI](../repositories/airi/REPORT.md) | Aprovação de memória e receitas na v0.16.1. Mesmos sinais de voz sobre runtimes 2D/3D e regressões de idle e enquadramento |
| [LR-UI-008 · Open-LLM-VTuber](../repositories/open-llm-vtuber/REPORT.md) | Interrupção coordenada de áudio, boca, legenda e tarefa. Licença do backend e licença comercial condicionada do frontend tratadas por pin |
| [LR-UI-009 · Amica](../repositories/amica/REPORT.md) | Transições de VRMA no Web, retorno a idle e passagem de presets da demo a metadados de clipe |
| [LR-UI-010 · ChatdollKit](../repositories/chatdollkit/REPORT.md) | Consumidor Unity de fala cancelável e diálogo prioritário para validar as fronteiras do Avatar SDK |
| [LR-UI-011 · AITuber OnAir](../repositories/aituber-onair/REPORT.md) | Consumidor de streaming com APIs TypeScript e eventos externos para a bancada de avatar e voz |

## Checkpoint

Resolver o upstream pelos cabeçalhos com `tools/check_upstream.py` (`objects()` e `last_check()`), usando `sha_analisado` do TSV como fallback e registrando a origem desse pin. Consultar o GitHub por repositório com `nameWithOwner`, `defaultBranchRef { name target { oid ... on Commit { committedDate } } }`, `latestRelease { tagName publishedAt }`, `licenseInfo { spdxId }` e estado de arquivamento. A varredura usou seis consultas GraphQL agrupadas para 81 upstreams distintos, incluindo a amostra e seu frontend. Após a coleta, validei os nomes dos doze add-ons contra a fonte oficial de cada ficha e descartei a associação ao Git da Lia. Comparar com SHA/prefixo e data UTC. A coluna `head_previamente_registrado` ajuda a separar divergências já conhecidas. Fallback REST e Git aplicados ao caso sem HEAD.

Os cinco relatórios usam árvores, licenças, manifests e trechos de código fixados. A revisão independente focal confirmou a distinção AIRI/Skills, o caso sem HEAD e os direitos do Open-LLM-VTuber. As checagens do Research validam a entrega documental. Instalações, chamadas a provedores, downloads de modelos e execução dos produtos foram zero. Tokens, modelo efetivo, esforço e duração por agente `not_reported`. O primeiro comando de varredura com `--help` iniciou o verificador serial e foi interrompido em favor da coleta em lote.
