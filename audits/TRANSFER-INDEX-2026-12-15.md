# Índice de transferência · 2026-12-15

Checkpoint para a coordenação. Esta rodada recupera investigações concluídas, verifica a disponibilidade dos artefatos e aponta próximos aceites. A classificação é **Referência** para documentação, análise estática ou relato, **Experimento** para prova executada com escopo delimitado, **Homologação** para aceite já registrado no fluxo e no ambiente alvo e **Recomendação** para trabalho candidato sujeito ao responsável. Acesso ao link, chegada a `main`, recebimento pelo coordenador e adoção são estados distintos.

## 1. Entregas recentes e acessibilidade

PRs 16 a 19 estavam abertas em rascunho, sem merge em `main`, na conferência de 2026-12-15. Sete arquivos de entrada foram verificados sem autenticação pelo conteúdo bruto no pin abaixo. O estado dos rascunhos comprova disponibilidade dos links públicos. O recebimento pela coordenação ficou sem confirmação.

| Entrega | Classe | Artefatos acessíveis e alcance |
|---|---|---|
| Research [#16][pr16] · Missão 07, Stefan e eficiência | Referência, cinco experimentos | [Fechamento][mission07], [Stefan LR-FORGE-061][stefan], [reprodução LR-FORGE-062][proofs] e [resultados JSON][results]. Recast, núcleo de lip sync Keshin2D, estrutura do ZIP i-See-through, testes JS Live2D Forge e reatividade. Os testes distinguem trechos upstream, fixtures próprias e reconstruções. O ZIP do Stefan tem procedência e hashes documentados. |
| Research [#17][pr17] · catálogo upstream e companions | Referência | [Auditoria e inventário][companions]. Conferência de 94 registros pela superfície de metadados e fichas estáticas de AIRI, Open-LLM-VTuber, Amica, ChatdollKit e AITuber OnAir. As fichas preservam a data da observação. |
| Research [#18][pr18] · vídeo para sprites/T11 | Referência, experimento | [Handoff T11][t11]. Transcrição, identificação da família HappyWan com variante em aberto, comparação com o Forge e fixtures sintéticas para PTS/VFR, frames e qualidade temporal. |
| Research [#19][pr19] · Gemini/X de 14 de dezembro | Referência | [Relatório incremental LR-FORGE-064][geminix]. Partes, FACS, animação programática, física e vídeo, com lacunas de identificação e acesso em cada fonte. |
| Research [#14][pr14] e [#15][pr15] · Avatar SDK e autoria Codex/Blender | Referência, protocolo de experimento | [Handoff no main][avatar] e [protocolo Codex/Blender][bench]. Core, 2D e 3D, quatro modalidades de autoria, gates de interoperabilidade e 44 candidatos consolidados. A bancada proposta tem execução própria pendente. |

## 2. Itens concluídos sem referência canônica ou com transferência restrita

| Item | Onde estava | Encaminhamento |
|---|---|---|
| JCode · LR-AGENT-021 | Conclusões na conversa original e evidências no Work. Ficha ausente em `main` e nas quatro PRs inspecionadas. | [Relatório recuperado](../repositories/jcode/REPORT.md), com pin, hashes, achados e prioridades. Publicação documental proposta no catálogo. |
| Radar Avatar · quatro lotes detalhados | `LOTE-01.md` a `LOTE-04.md`, `INDEX.md` e `CHECKPOINT.md` encontrados no Work. O material detalhado não apareceu em `main` ou nas PRs 16 a 19. | O [handoff dos 44 candidatos][avatar] já está publicado. Se a coordenação precisar das fichas integrais, indicar as que faltam e preservar somente o necessário, com revisão dos direitos. |
| Rize2D e detalhes dos quatro lotes Gemini anteriores e de To10la | Adendo 07A da Missão 07, verificado no espaço restrito do Avatar. Rize2D tem análise estática AV3b/AV4 no adendo. | Referenciar o adendo no canal do Avatar. A abertura pela coordenação depende do acesso ao repositório. As cinco provas têm [entrada pública][proofs] na PR 16. |
| Pacote original do Stefan | Artefatos de terceiros referenciados no relatório. | A coordenação já tem [origem, manifesto e hashes][stefan]. O relatório permite consultar as técnicas e limitações sem redistribuir o ZIP. |

Escopo da busca por material órfão ou disperso foi o `main` de Research, as entregas recentes auditadas, o adendo do Avatar e os artefatos de retomada acessíveis no Work. A classificação acima descreve a localização verificada do material.

## 3. Encaminhamento por produto

| Produto | Referência | Experimento existente | Homologação observada | Recomendação e próximo aceite |
|---|---|---|---|---|
| **Alethe** | [Recibos idempotentes](../repositories/jcode/REPORT.md#3-p0--recibos-idempotentes-na-alethe), [KV cache](../repositories/jcode/REPORT.md#4-p1--diagnóstico-de-kv-cache-na-alethe), reservas e fila no [pacote anterior][transfer] | Nenhum teste JCode executado. | Nenhuma nova no recorte. | **P0** no coletor de uso da Alethe. Replay com perda de ack, repetição e reinício registra o uso uma vez por captura e distingue duas chamadas efetivas. **P1** no adaptador. Diagnóstico de cache mantém desconhecido quando faltar telemetria. |
| **Studio** | [Retomada](../repositories/jcode/REPORT.md#5-p1--retomada-no-studio), [rota e termos](../repositories/jcode/REPORT.md#7-oauth-roteamento-credenciais-e-termos), [eficiência e piloto][mission07] | T11 tem fixture local de vídeo/frames. As cinco provas da Missão 07 têm comandos e recibos para eventual execução supervisionada. [T11][t11] · [Provas][proofs] | Nenhuma nova no recorte. | **P1** na persistência. Teste de queda entre gravação e recibo retoma no primeiro passo pendente e preserva aprovações. **P2** com Hub. Medir liberação de derivados e p95 de retorno antes de rever concorrência ou `heavy.lock`. |
| **Forge** | [Stefan][stefan], [T11][t11], [Gemini/X][geminix], [Free Game Assets](../repositories/free-game-assets/REPORT.md) e [Free Game Assets POC](../repositories/free-game-assets/poc/receipt.json) | Recast, contrato de ZIP, testes JS e provas T11. O [pacote anterior][transfer] inclui planta, Blender/Godot e PTS. [Provas 07][proofs] | T11 referencia a prova anterior de Atlas Blender e cinco pacotes Forge V1 em Windows 11. O fluxo experimental vídeo→atlas e a RX 580 continuam pendentes. [Baseline e delta][t11] | **P0** raster/rig2d e receitas T11. Preservar região aprovada, PTS, pivô e alpha até a reabertura do atlas. **P1** no editor de ambiente. Validar porta bloqueada, escada, corredor e reexportação preservando edições. |
| **Avatar** | [Handoff Core/2D/3D][avatar], [FACS, partes e física][geminix], [NanoLive2D](../repositories/nano-live2d-studio/REPORT.md) e adendo restrito 07A | Núcleo de lip sync e máquina reativa, além do ensaio do contrato de entrada 2D. [Provas 07][proofs] | Nenhuma nova no recorte. Gating Windows/RX 580 e regressão VRM continuam no fluxo da missão. | **P0** Core e bindings 2D/3D. Reexecutar fixture em taxas de quadros distintas, com ruído, perda de captura, reset e isolamento entre instâncias. Em AV3b/AV4, validar parâmetros semânticos e ajuste individual em fixture própria antes de avaliar biblioteca de presets. |
| **Agent Hub** | [AgentGrep e Skills](../repositories/jcode/REPORT.md#2-p0--cobertura-de-contexto-no-agent-hub-e-nas-skills), [companions][companions], [governança de execução][mission07] | Nenhum benchmark JCode ou de runtime dos companions no recorte. As técnicas ficam como referências estáticas. | Nenhuma nova no recorte. | **P0** nos envelopes e nas Skills existentes. Replay do recibo de contexto por execução, com cobertura de regiões, invalidação por alteração e evidência preservada. **P2** conectar métricas de memória do supervisor ao piloto de ociosidade do Studio. |

## 4. Checkpoint de retomada

1. Revisar a ficha JCode e o índice no fluxo documental do Research. Levar à coordenação os links da ficha e das quatro PRs, com o adendo no canal restrito.
2. Manter a ficha JCode como fonte das conclusões e os relatórios de cada rodada como fontes das provas. Quando um responsável assumir uma melhoria, vincular o aceite no produto e atualizar a referência no Research.
3. Fechar a rodada após verificar navegação, catálogo, escopo das evidências e acessibilidade. Foram retomados os resultados existentes, sem novos testes de produtos. Tokens, chamadas ao modelo, modelo/esforço, duração e retrabalho ficaram como `not_reported`.

[pr14]: https://github.com/BloomRX/Lia-Research/pull/14
[pr15]: https://github.com/BloomRX/Lia-Research/pull/15
[pr16]: https://github.com/BloomRX/Lia-Research/pull/16
[pr17]: https://github.com/BloomRX/Lia-Research/pull/17
[pr18]: https://github.com/BloomRX/Lia-Research/pull/18
[pr19]: https://github.com/BloomRX/Lia-Research/pull/19
[mission07]: https://github.com/BloomRX/Lia-Research/blob/5e635eacf69ee585c51ae1aa8dbccae5fd955fc7/audits/MISSAO-07-FECHAMENTO-2026-12-13.md
[stefan]: https://github.com/BloomRX/Lia-Research/blob/5e635eacf69ee585c51ae1aa8dbccae5fd955fc7/repositories/stefan-3d-ai/REPORT.md
[proofs]: https://github.com/BloomRX/Lia-Research/blob/5e635eacf69ee585c51ae1aa8dbccae5fd955fc7/cross-project/lia-avatar/experiments/mission-07-proofs/README.md
[results]: https://github.com/BloomRX/Lia-Research/blob/5e635eacf69ee585c51ae1aa8dbccae5fd955fc7/cross-project/lia-avatar/experiments/mission-07-proofs/results.json
[companions]: https://github.com/BloomRX/Lia-Research/blob/cad3bbfff76926b316209a8a2b161c51c2e6a00c/audits/CATALOGO-UPSTREAM-COMPANIONS-2026-12-14.md
[t11]: https://github.com/BloomRX/Lia-Research/blob/f6b672c9669d7e6984cd6cea77adf1ae66403340/cross-project/character-creation/VIDEO-TO-SPRITES-T11-RESEARCH.md
[geminix]: https://github.com/BloomRX/Lia-Research/blob/037e00267e99b46536e80e2ffce62c947c627f24/cross-project/character-creation/GEMINI-X-2026-12-14.md
[avatar]: ../cross-project/lia-avatar/HANDOFF.md
[bench]: ../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md
[transfer]: TRANSFER-PACKAGE-2026-12-11.md
