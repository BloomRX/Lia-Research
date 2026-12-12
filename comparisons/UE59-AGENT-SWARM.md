# Coordenação de agentes na UE 5.9 e no ecossistema Lia

| Campo | Valor |
|---|---|
| ID | `LR-CMP-007` |
| Tema | Qual é o menor reaproveitamento que melhora a coordenação e a entrega verificável entre Studio, Alethe e Hub? |
| Alternativas | Método da Epic no MegaJam Preview × Lia Studio × Alethe no Lia-Project × Lia Agent Hub |
| Data e última verificação | 2026-12-12 |
| Próxima revisão | Após os aceites de Studio/Relatos e da fila M8 no Windows |
| Estado da pesquisa | `DOCUMENTED` |
| Resultado de execução | `STATIC_REVIEW_ONLY` |
| Recomendação | `ADAPT` · reaproveitar os registros e gates existentes em uma rodada supervisionada |
| Decisão de adoção | Pendente dos responsáveis pelos produtos |
| Confiança | Média para a comparação estática. Continuidade conjunta e ganhos no host alvo permanecem sem medição. |

## 1. Critérios

Os nove critérios abaixo têm o mesmo peso nesta comparação qualitativa. Para escolher o primeiro piloto, a prioridade é impedir trabalho repetido e aceite de evidência desatualizada. **Existente** indica capacidade lida em código ou contrato versionado. **Experimental** indica branch de ensaio ou capacidade com aceite operacional pendente. **Ausente no recorte** indica que o mecanismo conjunto não foi encontrado nas fontes inspecionadas.

## 2. Alternativas

- **Epic.** Engenheiros usaram sessões Claude Code como coordenadores e workers, com onboarding, responsáveis por área, decisões e quadro numa wiki compartilhada. Cada worker tinha workspace derivado de uma cópia sincronizada por hardlinks. O fluxo combinava mensagens breves, QA, revisão automática e integrador que reaplicava entregas e rodava checks. O swarm entregava mudanças para aprovação humana. O relato é do MegaJam Preview. As quatro publicações são referências, sem incorporação de código ou assets. [Relato da Epic](https://www.unrealengine.com/news/how-we-shipped-unreal-engine-5-9-for-the-web-with-an-agent-swarm)
- **Studio.** Checkout de trabalho `0703db4f686ab72922e394f4c05769be02b39ead`. A `main` local `ba70d224359b84a8e114f87b545d83f260f2deb1` é documental. A referência local `origin/main` `52ee49cd065d0c0e6d4d26c1f289001846fe66bc` contém o headless, os gates e a reconciliação descritos abaixo. As evidências existentes incluem fixtures, com a rodada M2 via Studio no Relatos ainda pendente no registro conferido. [S1, S2]
- **Alethe.** Skill v19 no checkout `df8aa9596339180aeab40c5d786bea3922a44b6f`, lida na revisão Git. `tools/alethe-queue` está nas branches locais `m8/alethe-fila` `3aa811ff336e0e8cbdae84583eca66ec1cd0efb9` e `m8/fila-gates` `f506acc19c0d28265f6c3b3c71a4b349f276d6d3`. A segunda contém gates locais e recibos por tentativa. [A1, A2]
- **Hub.** Checkout `00613b87452211ee80aa752c7cb002a9f5d567f2` e referência local `origin/main` `c2676a94f06ab91e66135233f892f613389c45a6`. A referência contém o broker supervisionado, distribuição de Skills, envelope M3 e gateway para o Asset Bank do Forge. [H1, H2]

## 3. Matriz dos nove pontos

| Critério | Epic · relato | Lia · estado observado | Oportunidade pequena · proposta |
|---|---|---|---|
| 1. Visibilidade compartilhada | Wiki e quadro com decisões, ownership e aprendizado. Visibilidade de todo o trabalho antes de iniciar ficou como proposta. | **Existente:** Tasks, capacidades e histórico headless no Studio, planos e `status` na Alethe, catálogo de Skills e status por consumidor no Hub. **Experimental:** visão da fila M8 por diretório. **Ausente:** visão conjunta das tarefas. [S1, A1, A2, H1] | Projetar no `status` da M8 somente ID da Task/execução do Studio, estado, responsável e link para o registro de origem. Usar os guias e Skills versionados como contexto consultável. |
| 2. Prevenção de trabalho duplicado | Avisos e ownership ajudaram, com duplicatas reais. A Epic propôs verificar colisões também na integração. | **Existente:** Studio reaproveita a execução inicial pelo `request_id` do pedido e recusa conflitos de edição por escopo. Hub deduplica `requestId` por consumidor. **Experimental:** M8 recusa ID repetido e limita slots por perfil e operação pesada. **Ausente:** identidade comum do trabalho entre os três. [S1, A2, H1] | Propagar o `request_id` do Studio no checkpoint da fila e guardar o vínculo com a Task. Antes da integração, conferir base e caminhos alterados contra o `HEAD` de destino. Verificar em fixture um pedido repetido e dois diffs que colidem. |
| 3. Solicitações com responsáveis e prazos | Pedidos tipados tinham prazo. Respostas na thread errada causavam escalonamentos mesmo com solução. | **Existente:** Studio registra Task, conta e limite operacional. Alethe tem identidade do worker e timeout por execução. Hub identifica consumidor e expiração da concessão. **Experimental:** M8 vincula dependências entre tarefas. **Ausente:** pedido de trabalho compartilhado com dono, prazo de entrega e resposta correlacionada. [S1, A1, A2, H1] | Anotar no checkpoint um ID de pedido, responsável e prazo com fuso. Vincular a resposta pelo ID e manter prazo de entrega separado do timeout do processo. |
| 4. Mensagens compactas de início e conclusão | Avisos curtos com número da mudança e medição. Estados declarados exigiam conferência humana. | **Existente:** Studio registra início, fim e handoff curto. Alethe lê `STATUS`/`SUMMARY`; Hub expõe eventos, auditoria e envelope. **Experimental:** `events.jsonl` da M8 liga despacho e resultado por `attempt_id`. **Ausente:** evento comum derivado das transições verificadas. [S1, A1, A2, H1, H2] | Derivar dois avisos do histórico existente com ID, estado, momento e referência ao recibo. Reservar o estado `integrado` para reconciliação confirmada. |
| 5. Evidência no commit exato | Preflight e revisão automatizada foram usados. Aprovação restrita à revisão exata e status emitido pela ferramenta ficaram como propostas. | **Existente:** Studio valida snapshot com SHA Git, checkpoints limpos, versão da engine e resultado de Automation. O aceite técnico compara o SHA-256 do diff. **Experimental:** M8 fixa o hash do comando aprovado e registra a saída do gate. **Ausente:** vínculo entre gate M8 e o commit do candidato, além de um recibo comum que distinga snapshot validado, commit técnico e commit integrado. [S1, S2, A2] | Reusar o recibo Unreal como referência e exigir checkout limpo no SHA aprovado antes e depois do gate que o consumir. Revalidar no destino se o conteúdo ou a base mudar. Exercitar dois controles negativos, SHA divergente e Automation reprovada com `exit 0`. |
| 6. Integração sem depender do coordenador | Integrador reaplicava mudanças byte a byte e reexecutava checks. Aprovações humanas ainda concentravam decisões. | **Existente:** Studio tem aceite técnico autorizado na branch do worktree e reconciliação de integração Git externa por SHA e conteúdo. Alethe entrega `diff.patch` para revisão. **Ausente:** passagem padronizada a um integrador que consiga concluir com os registros existentes. [S1, S2, A1] | Testar passagem de uma entrega a outro integrador autorizado com referência ao ID, base, hash do diff, commit e veredito. Usar o fluxo Git externo e a reconciliação do Studio, preservando a aprovação do proprietário. |
| 7. Continuidade sem operador | Jobs continuavam durante a noite. Aprovações e indisponibilidade de infraestrutura ainda interrompiam o fluxo. | **Existente:** Studio tem preparação não assistida, fila de admissão em memória, histórico e retomada. Hub recupera validação mediante nova chamada do consumidor. **Experimental:** M8 despacha trabalho previamente autorizado a cada cinco minutos na sessão Windows logada e retoma interrupções com limite. **Ausente:** continuidade conjunta comprovada após perda do executor ou logout. [S1, S2, A2, H1] | Reservar à M8 a recuperação do despacho e consultar o estado do Studio antes de reenviar. Em fixture, interromper o executor com sessão logada e confirmar retomada sem repetir trabalho concluído e bloqueio quando faltar aprovação. |
| 8. Economia de contexto e tokens | Página curta de onboarding, wiki consultável e mensagens breves. Pedidos ruidosos consumiram turnos. | **Existente:** briefs e orçamento headless do Studio, orçamento e relatório da Alethe, leitura seletiva e envelope M3 do Hub. **Experimental:** consumo conjunto no fluxo de trabalho. A M8 registra duração e franquia observada por tentativa, em campos distintos da telemetria de tokens da Skill. [S1, A1, A2, H2] | Enviar ponteiros para trechos fixados e usar o envelope do Hub para consultar logs sob demanda. Comparar bytes, chamadas, avisos retidos e tokens efetivamente reportados, com cache separado. |
| 9. Isolamento com menos cópias | Hardlinks a partir de uma cópia sincronizada aceleravam a preparação local. Runners remotos ainda baixavam workspaces grandes. | **Existente:** Studio e Alethe usam `git worktree`, com objetos Git compartilhados e checkouts separados. Alethe seleciona `seedPaths`. Studio reaproveita snapshots pela árvore durante a execução, verifica espaço antes de criar snapshot e aceita hardlinks em objetos verificados do cache LFS. Áreas graváveis e insumos preparados da engine têm requisitos próprios de isolamento. [S2, A1] | Medir tempo, bytes e espaço livre de dois worktrees e de build/Automation no mesmo snapshot. Reusar somente o snapshot e os insumos verificados já previstos na rota. Preservar as fronteiras de escrita e a reserva de disco. |

## 4. Onde cada abordagem ajuda

O quadro e os pedidos da Epic ajudam na coordenação entre equipes. Alethe já delimita unidades e orçamentos, enquanto o Studio tem a autoridade e a prova de build, Automation e entrega no projeto. O Hub fornece conhecimento versionado, validação de Skills e envelopes compactos. A maior lacuna observada está em transportar a identidade da tarefa e as referências da evidência entre esses registros. [E1, S1, S2, A1, A2, H1, H2]

## 5. Custo de adoção e de saída

O piloto cabe em um projeto descartável, dois pedidos e um integrador autorizado. O custo a medir é o de mais uma consulta de estado, os checks e a manutenção dos vínculos de IDs. Referências aos históricos e recibos existentes permitem retirar a projeção sem perder as evidências. Usar ferramentas locais e as autorizações vigentes, com custo adicional zero e sem APIs pagas. Uma substituição só entra em avaliação com ganho medido e justificativa do responsável.

## 6. Recomendação por projeto

- **Studio:** priorizar um handoff com ID da Task/execução e referências ao snapshot e aos recibos. Começar pela validação e reconciliação já existentes. O aceite M2 segue pela rota normal autorizada do Relatos.
- **Alethe / Lia-Project:** após homologar a M8, experimentar a projeção de estado e os dois avisos por tentativa na fila privada. Aproveitar dependências, checkpoints e a allowlist de gates.
- **Agent Hub:** fornecer contexto fixado sob demanda e o envelope de saída M3. Manter a validação supervisionada no escopo da capacidade que o Hub autoriza.

### Investigação futura, após as homologações em curso

- **Instalação.** Conferir `F:\UE_5.9` (Preview informado) frente à 5.9 final. Comparar `Build.version` e changelist, associação de engine, plugins e SDK. Usar fixture isolada para abrir, compilar e executar Automation. [E2, E3]
- **Unreal Assistant e Agent Client Protocol.** Avaliar Studio como agente personalizado, começando por handshake, permissões, escopo e retomada. A integração externa é experimental e depende da suíte de conformidade da Epic. [E3]
- **MCP nativo e Python.** Partir do MCP restrito que o Studio já documenta para Gameplay Tags e comparar operações autorizadas, entradas, saídas e limites. Em fixtures próprias, avaliar MetaHuman, PCG, materiais, UMG, Niagara, MetaSounds e Sequencer, uma operação verificável por domínio. [E2, E3, S1]
- **Fab Agent API/MCP.** Avaliar como provedor complementar do Asset Bank pela rota Forge/Hub já existente. Começar com busca e metadados. Usar ID e revisão, registrar origem e licença, manter a autorização de aquisição e evitar duplicar cache ou catálogo. [E2, E3, H2] [Resource Catalog](../catalog/RESOURCE-INVENTORY.md)
- **Unreal Canvas.** Avaliar o fluxo experimental de referências, iteração e exportação de artefatos. Limitar o ensaio a um backend de custo adicional zero, se disponível. [E2, E3]
- **UE6.** A Epic anuncia Verse e Scene Graph como base e a retirada de Blueprints e do Actor Gameplay Framework no UE6. Registrar o impacto sobre fronteiras e dependências apenas como consideração arquitetural futura. Relatos permanece em UE5. [E4]

## 7. Evidências

| # | Afirmação | Rótulo | Evidência | Data |
|---|---|---|---|---|
| E1 | Organização do MegaJam Preview, falhas de coordenação e melhorias propostas | `REPORTED` | [Relato do swarm](https://www.unrealengine.com/news/how-we-shipped-unreal-engine-5-9-for-the-web-with-an-agent-swarm), seções de operação, gargalos e próximos passos | 2026-12-12 |
| E2 | Lançamento da final e recursos anunciados | `REPORTED` | [Anúncio da UE 5.9 final](https://www.unrealengine.com/news/unreal-engine-5-9-is-now-available) | 2026-12-12 |
| E3 | Estado experimental e escopo público das ferramentas | `REPORTED` | [Notas da UE 5.9](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes), seções Editor e MetaHuman | 2026-12-12 |
| E4 | Direção anunciada para a arquitetura do UE6 | `REPORTED` | [Blueprints e caminho para o UE6](https://www.unrealengine.com/news/an-update-on-blueprints-and-the-path-to-ue6) | 2026-12-12 |
| E5 | Conteúdo e transcrição do vídeo fornecido | `BLOCKED` | [YouTube](https://www.youtube.com/watch?v=UQTy16C48D0) inacessível nas tentativas de página e oEmbed. Busca pelo ID sem transcrição. Nenhum achado foi atribuído ao vídeo. | 2026-12-12 |
| S1 | Fluxo headless, limites, escopo, autorizações e aceites reportados | `CONFIRMED` para contrato e código · `REPORTED` para execuções anteriores | `Lia-Studio@52ee49c:docs/{USO-HEADLESS,SUPERVISAO-PROCESSOS-WINDOWS,ACEITE-M2-UNREAL-2026-12-11}.md`, `app/lia/{planning,headless,agent_brief}.py` | 2026-12-12 |
| S2 | Histórico, revisão, reconciliação e snapshots Unreal | `CONFIRMED` em código | `Lia-Studio@52ee49c:app/lia/{agent_runtime,handoff,worker_engine,unreal_adapter,unreal_local_lfs,unreal_worker_inputs}.py`, comparados com `app/lia/{agent_runtime,unreal_adapter}.py` em `0703db4` | 2026-12-12 |
| A1 | Planos, orçamento, handoff e worktree da Skill | `CONFIRMED` em código e schema | `Lia-Project@df8aa95:.agents/skills/alethe/{schemas/plan.schema.json,scripts/orchestrate.py,references/operations.md}` | 2026-12-12 |
| A2 | Fila local, agendamento, dependências, gates e recibos | `CONFIRMED` em código de branch experimental | `Lia-Project@3aa811ff` e `@f506acc1:tools/alethe-queue/{README.md,queue.py,test_queue.py}` | 2026-12-12 |
| H1 | Idempotência, concessões, recuperação e eventos | `CONFIRMED` em código e contrato | `Lia-AgentHub@c2676a94:src/lia_agenthub/adapters/supervised_execution.py` e `docs/architecture/SUPERVISED-EXECUTION-V1.md` | 2026-12-12 |
| H2 | Envelope, contexto seletivo e Asset Bank | `CONFIRMED` em código e contrato · `REPORTED` para medições anteriores | `Lia-AgentHub@c2676a94:src/lia_agenthub/{domain/output_envelope.py,adapters/skill_consumer.py,adapters/asset_bank_gateway.py}` e `docs/operations/{M3-OTIMIZACOES-MEDICAO,ASSET-BANK-HUB}.md` | 2026-12-12 |

As lacunas da matriz e as oportunidades são `INFERRED` no recorte desses commits. A instalação local, os produtos e os gates operacionais ficaram fora da execução desta pesquisa.
