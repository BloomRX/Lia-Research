# Matt Pocock · Skills de engenharia e Sandcastle

## Escopo, autoria e pinos

Coleta de 15/12/2026. Matt Pocock se apresenta no GitHub como ligado à AI Hero e ex-Vercel e Stately. O perfil fixa Skills, Sandcastle, Dictionary of AI Coding e ts-reset. Os manifestos de Skills e Sandcastle apontam para o mantenedor ou a publicação AI Hero. Isso documenta projetos pessoais e educacionais de seu ecossistema, sem evidência de manutenção pela Vercel, Stately, Anthropic, OpenAI ou GitHub. O marketplace de um runtime é um canal de distribuição. As APIs de contribuições põem `mattpocock` primeiro em ambas as árvores e incluem bots e contribuidores independentes. [Perfil][profile] · [Manifesto Skills][plugin] · [Manifesto Sandcastle][sand-pkg] · [Publicações AI Hero][aihero]

| Objeto | Pin lido e atividade | Maturidade e direitos |
|---|---|---|
| Skills | `4cf254eb8ad1036500595515332f8b3030c25cce` · 15/12 às 12:10 UTC. Manifesto 1.3.2, tag v1.3.2 de 29/10 em `d1478fcb140db0b93c0c8df17bcfd311844749d0`. | **Inspeção estática**. O CI externo do pin passou o check de frontmatter. Maturidade de distribuição e pouca evidência comparativa dos fluxos. Código/documentação da raiz MIT. Há atribuição explícita de texto de `show-me` (Dex Horthy) em `pr`. A referência `show-me` está sob MIT na raiz de `humanlayer/skills@4d69d20f`, conferida no arquivo. Uma eventual cópia substancial deve preservar a atribuição e os avisos aplicáveis. [Árvore][skills-tree] · [Licença][skills-license] · [Release][skills-release] · [CI][skills-ci] · [Créditos][credits] · [Licença HumanLayer][humanlayer-license] |
| Sandcastle | `181c1fd559cff132c501a3ff469c83a374c998d1` · 15/12 às 12:35 UTC. Manifesto 0.19.0, tag v0.19.0 de 05/12 em `37c2e1a3696ba11b16db1b25caed29b8974803b5`. | **Inspeção estática**. Biblioteca TS/CLI em 0.x, contratos exportados, testes e CI externo Windows/macOS/Linux. MIT na raiz. CLIs de agentes e SDKs/serviços têm dependências, direitos e termos próprios. [Árvore][sand-tree] · [Licença][sand-license] · [Release][sand-release] · [CI][sand-ci] |

## Skills · do problema à verificação

A proposta verificável é separar etapas com artefatos pequenos. `grilling` explora o repositório antes de perguntar, entrevista e fecha decisões uma a uma. `domain-modeling` preserva vocabulário e ADRs. `to-spec` sintetiza a conversa já feita e pode publicar no tracker. `to-tickets` produz fatias verticais demonstráveis e dependências explícitas. `implement-spec` usa a fronteira do grafo para distribuir worktrees e integrar. Para Lia, o grafo e os ponteiros são reaproveitáveis. Execução, publicação, fusão e limpeza continuam decisões da fila e de seus operadores. [Grilling][grilling] · [Domínio][domain] · [Especificação][spec] · [Tickets][tickets] · [Implementação][implementation]

Há dois deltas específicos de qualidade. `diagnosing-bugs` começa com repro rápida, negativa e reproduzível pelo mesmo caminho em que o usuário observou o defeito. `tdd` usa interfaces públicas, dados independentes da implementação e uma fatia red→green por vez. Aplicar ao caso Studio V2 de perda de rascunho e diferenças do executável empacotado, com aquela versão, persistência local de teste e um oracle que falha antes da correção. `code-review` separa aderência a requisitos de aderência a normas/código e usa contextos limpos. O benefício incremental sobre a revisão Lia deve ser medido, com custo de duas chamadas a mais quando cada eixo recebe um agente. Candidata econômica: validador estrutural para regras objetivas, revisão limpa dos dois eixos numa chamada em risco comum e revisão independente dedicada para risco alto. [Diagnóstico][diagnose] · [TDD][tdd] · [Revisão][review]

`codebase-design` propõe módulos de interface pequena e implementação suficiente para o chamador, com refatoração guiada por reúso e testabilidade. `improve-codebase-architecture` procura pontos de alto custo e propõe relatório HTML antes da decisão. No Studio/Alethe, a aplicação concreta é testar o limite do adaptador de execução e o do recibo, sem extrair novos servidores ou abstrações genéricas. A ADR de distribuição distingue dependências fortes (tracker, labels, publicação) de dependências leves (glossário), preservando o caminho mínimo para carregar a Skill. [Design][design] · [Relatório arquitetural][architecture] · [ADR dependências][skills-adr]

### Inventário completo das Skills

O pin contém 39 arquivos `SKILL.md`: 20 engenharia, 7 produtividade, 9 em progresso e 3 misc. `deprecated` só tem README. O plugin 1.3.2 inclui 27 (engenharia e produtividade). Corpos individuais medidos em bytes UTF-8 incluindo frontmatter, classificados P até 2 KB, M acima de 2 até 6 KB, G acima de 6 KB. Totais do disco 103.010 B, 27.179 B, 41.516 B e 8.697 B respectivamente. Descrições e arquivos requeridos pelo agente têm custo próprio. A unidade observada é **bytes**, sem conversão para tokens. `T` indica instrução textual que dá para transpor após checar ferramentas. `A` indica dependência de adaptador, script, tracker ou runtime para paridade. A licença padrão lida é MIT e a exceção `pr` tem atribuição externa sob verificação. [Manifesto e lista distribuída][plugin] · [Árvore do pin][skills-tree]

| Skill | Capacidade e dependência | Sobreposição e delta Lia | Corpo | Decisão proposta |
|---|---|---|---|---|
| `ask-matt` | A · roteador de Skills e limites de fase | Orquestração/contexto seletivo já roteiam. Útil instrução de transição por ponteiro, mas o roteador sozinho tem 12.623 B | G | Consolidar |
| `code-review` | A · revisão independente de requisitos e convenções, com ponto base Git | Revisões existentes. Acrescentar os dois critérios explícitos e identificar quando cada um exige contexto limpo | G | Adaptar |
| `codebase-design` | T · fronteiras, interfaces, adaptadores e módulos testáveis | Aplicar ao desenho já em curso, especialmente expor o menor contrato executável | G | Adaptar |
| `diagnosing-bugs` | A · repro antes de hipótese, minimização, regressão, limpeza | Transformar incidente Studio em fixture que falha, com pacote e caminho exatos | G | Adaptar |
| `domain-modeling` | T · glossário e ADRs longe da narrativa temporária | ADRs/glossários já existem. Validar uso seletivo dos termos no contrato | M | Consolidar |
| `grill-with-docs` | T · entrevista curta com gravação de ADR/glossário | Gate de alinhamento antes de implementação. Carregar por incerteza real | P | Adaptar |
| `implement-spec` | A · grafo de fatias, worktrees, integrador e revisão | Alethe/Studio já executam e retomam. Usar bloqueios e ligação entre artefatos. Fusão/limpeza ficam no fluxo Lia | M | Adaptar |
| `implement` | A · simples entrada de implementação | Mesmo papel dos despachos e Skills atuais. Preservar uma só entrada | P | Consolidar |
| `improve-codebase-architecture` | T · relatório de módulos e hipóteses de refatoração | Research/revisão técnica. Reusar critérios, HTML opcional por dificuldade real | M | Adaptar |
| `pr` | T · descrição de blast radius e visual sob demanda | Template Research/Studio. Preservar a atribuição do trecho creditado se houver cópia | M | Manter como referência |
| `prototype` | T · prova descartável de lógica ou UI | Arena/Forge e fixtures de Research. Fixar pergunta, artefato e condição de parada | M | Consolidar |
| `research` | T · fontes primárias e ficha curta | Processo canônico Research é mais específico | P | Consolidar |
| `retro` | T · pós-morte com regra ou proposta concreta | Incidentes operacionais e DRs. Exigir evidência antes de mudar instrução global | M | Adaptar |
| `setup-matt-pocock-skills` | A · configuração de tracker, labels e docs | Hub já dispõe de configuração. Reaproveitar apenas a ideia de declarar dependência forte | G | Manter como referência |
| `tdd` | T · passos negativos antes da implementação, contrato verificável | Conservar testes existentes. Acrescentar teste de regressão no executável e contexto mínimo por fatia | M | Adaptar |
| `to-spec` | A · conversa para spec e tracker | Handoff e planejamento. Adicionar ID de versão e aceite antes de implementação | M | Adaptar |
| `to-tickets` | A · fatias verticais e bloqueios, suporta tracker local | Alethe/Studio. Reaproveitar o grafo e evitar duplicação entre issue e fila | M | Adaptar |
| `triage` | A · estados de classificação e briefs | Integrar campos no fluxo de triagem existente quando houver lacuna | G | Consolidar |
| `wayfinder` | A · mapa de decisões longas com tickets AFK/HITL | Alethe/Research já vinculam pendências. Extrair estado de decisão e fronteira | G | Manter como referência |
| `wizard` | A · wizard Bash para passos humanos | Studio já tem guias. Validar PowerShell/UX em vez de carregar wizard Bash global | M | Manter como referência |
| `grill-me` | T · atalho de grilling | Mesmo gatilho do fluxo de alinhamento existente | P | Consolidar |
| `grilling` | T · entrevista progressiva, uma decisão por vez | Aplicar só quando o aceite depende de ambiguidade genuína | P | Adaptar |
| `handoff` | T · checkpoint compacto por referências | Checkpoint Alethe e Studio. Manter artefato canônico e ausência de duplicação | P | Consolidar |
| `teach` | T · trilha de aprendizado e registro | Referência de formação da coordenação. Fora da fila funcional | G | Manter como referência |
| `to-questionnaire` | T · questionário para terceiro com opções | Útil só em decisão bloqueada por outro responsável | M | Manter como referência |
| `wait-what` | T · reexplicar uma resposta | Iteração conversacional normal | P | Descartar |
| `writing-for-agents` | T · gatilhos, limites verificáveis e fases | Docs e retenção canônicas. Medir bytes por descrição e remover redundâncias | G | Adaptar |
| `claude-handoff` | A · invoca `claude --bg` com resumo | Duplicaria isolamento, perfis e despacho Lia | P | Descartar |
| `ea` | A · delegação contínua + wiki escrita por agente | Research/Hub/Alethe. Extrair atualização por dependência e ponteiro, com aprovação | M | Manter como referência |
| `loop-me` | T · entrevista específica de workflows | Mesmo mecanismo de grilling | M | Consolidar |
| `perfect-docs` | T · uma fonte por fato e ordem dos conceitos | Aplicável à documentação existente com lint de links e exemplos | M | Adaptar |
| `setup-ts-deep-modules` | A · dependency-cruiser e fronteira TS | Aplicável como gate condicional em código TypeScript, com falso positivo medido | G | Substituir após validação, somente se regra estática cobrir a mesma inspeção |
| `software-factory` | T · vocabulário para serviços, filas e execução | Arquitetura Lia cobre os papéis. Referência de comparação de contracts | G | Manter como referência |
| `writing-beats` | T · organizar jornada de texto | Fora da operação da fila. Aplicável à produção autoral caso solicitado | M | Manter como referência |
| `writing-fragments` | T · minerar fragmentos sem estrutura | Redundante para Research indexado por fontes | M | Descartar |
| `writing-shape` | T · estruturar texto por parágrafo | Fora do runtime e dos controles operacionais | M | Descartar |
| `git-guardrails-claude-code` | A · hook contesta Git destrutivo no Claude | Política no broker e tool wrappers. Regex e Bash são defesa complementar dependente do runtime | M | Manter como referência |
| `migrate-to-shoehorn` | A · migração de testes TS para biblioteca específica | Sem requisito no Lia. Técnica de dados de fixture dirigida por contrato basta | M | Descartar |
| `scaffold-exercises` | T · scaffold de curso Total TypeScript | Fora do escopo | M | Descartar |

### Portabilidade e GitHub Copilot

O README documenta marketplace Claude Code, Codex, Copilot CLI/VS Code, instalação Gemini manual e agregador para outros clientes (Cursor citado ali). Na árvore pinada a distribuição usa `.claude-plugin` e vai por reconhecimento desse formato nos clientes que o suportam. Há 38 metadados `agents/openai.yaml`, separados das 27 Skills registradas no plugin. Nenhum runtime foi executado. O CI de Skills neste pin verifica frontmatter, sem teste de ativação Copilot/Codex/Claude. Antigravity não foi verificado. Compatibilidade de Markdown com os clientes não transfere automaticamente ferramentas de subagente, nome e granularidade de permissões, suporte a `disable-model-invocation`, comandos slash, gestão de branches ou hooks. [Instalação do autor][skills-setup] · [Plugin][plugin] · [Docs de Skills GitHub][copilot-skills] · [Docs VS Code][vscode-skills]

Para o Copilot usado fora do Lia, a adaptação mais econômica é um piloto num repo descartável com **uma** Skill local pequena de repro→teste→fix, marcada para a superfície suportada e com SHA e aviso MIT quando houver cópia. Usar configuração do repositório em `.github/skills` ou `.agents/skills` conforme superfície, desabilitar duplicatas de marketplace e diretório e fazer uma carga por objetivo. Confirmar descoberta por descrição, leitura tardia do corpo, permissão de teste e ausência de side effects externos num ambiente sem contas extras. A regra comprovável é detectar a regressão na fixture e preservar o mesmo aceite. Ganho de tokens e latência requer medição separada e uso autorizado de quotas. [Localizações por cliente][copilot-skills] · [CI do pacote][skills-ci]

## Sandcastle · biblioteca de execução

| Área | O que está implementado no pin | Aplicação e limite Lia |
|---|---|---|
| Composição | `run()` combina `AgentProvider`, `SandboxProvider`, prompt, estratégia de branch e hooks. `createWorktree()` e `createSandbox()` permitem controlar o ciclo à parte. Os 7 adaptadores documentados incluem Claude Code, Codex, Copilot, Cursor, OpenCode, Pi e Mistral Vibe. | Preservar adaptadores e fila atuais. Aproveitar um contrato de capacidades por backend que declare `can_resume`, `can_fork`, isolamento e origem da sessão, com valorização de `unknown`. [Código de execução][run] · [Adaptadores][agent-providers] |
| Isolamento | Quatro famílias, nativo (Bubblewrap Linux, Seatbelt macOS), bind mount (Docker/Podman), isolado remoto (E2B, Modal, Sprites, Vercel, Daytona, Cloudflare) e execução direta. Montagens de repo/worktree, escrita por estratégia, sincronização por Git e opções de env. | Separar isolamento Git de isolamento de processo. Windows `noSandbox` usa processo no host. Docker/Podman dependem de virtualização/engine e ensaio próprio. Os provedores remotos exigem termos e podem exigir serviços pagos. [Tipos][sand-kinds] · [Worktree][sand-worktree] · [Ciclo de Git][sand-lifecycle] |
| Processo e falhas | Loop observa saída. Antes do sinal de conclusão, timeout ocioso falha (600 s padrão). Depois, timeout de graça (60 s) pode concluir a iteração com sucesso apesar de processo pendurado. `AbortSignal` cancela. Worktree pode permanecer e commits podem ser sincronizados em falha conforme estratégia. | Conservar sinal de conclusão como observação. No recibo Lia, separar saída do processo, schema, aprovados e término por timeout/cancelamento. Cuidar de ACK, efeitos de arquivo, filho pendurado e aprovação de limpeza. [Orchestrator][sand-orch] · [Opções][sand-run-doc] · [Sync em falha][sand-sync] |
| Retenção | `checkWorktreeChanges` preserva estados `dirty` ou `unknown`. A limpeza de branch temporária preserva commits exclusivos se a integração falhar. | Usar estado por item, alcance de commits, snapshots, locks, referências e possibilidade de reconstruir cada build como evidência para limpeza no Lia. A inspeção Git sozinha não cobre `dist`, `node_modules` ou evidências ignoradas. [WorktreeManager][sand-cleanup] |
| Sessões | Em bind mount há cópia e tradução de caminhos do formato do agente ao host. No host direto a sessão já existe. Backend remoto isolado não participa da captura/retomada implementada. `resumeSession` exige existência, suporte e execução de uma iteração. Copilot, Cursor e Vibe documentam resume sem fork. O estado capturado pode conter transcrição. | Studio já distingue passo pendente e artefatos. A sessão do provedor é ponteiro opcional e metadado restrito. Manter identidade do perfil e recusar retomada ambígua. Adicionar retenção/escrita parcial como testes, sem copiar dumps de conversas. [Sessões][sand-session-doc] · [Precheck][sand-precheck] · [Armazenamento][sand-session] |
| Hooks e saída | Hooks host `onWorktreeReady` em sequência e `onSandboxReady` com o sandbox. Hooks no sandbox paralelos. Falha/timeouts podem impedir o agente de iniciar. `Output.object` usa último par de tags de stdout, unwrap de fences, JSON e Standard Schema. Repetição de formato opcional volta à mesma sessão, padrão zero. | Adotar limites determinísticos no executor com origem, duração, resultado e permissões do hook. Exigir artefato verificável e recibo emitido pelo executor, pois tag do modelo é candidata à verificação. Proteger retry de formato contra reexecução de efeitos. [Hooks][sand-hooks] · [Parser][sand-output] · [Retries][sand-retries] |
| Contabilização | Declara uso por iteração e janela de contexto. Os parsers distinguem eventos por chamada, total por turno e última mensagem de sessão. Cobertura varia por provider. | Reforçar `usage_scope`, `source_event_id`, `attempt_id`, `actual_profile` e campos de cache. Usar valor observado ou `not_reported`, sem inferir franquia ou custo. Separar semântica de total da idempotência JCode. [Parsers][sand-parser] · [Repro de uso cumulativo][repro] · [JCode PR 20][jcode] |
| Operação Windows | `taskkill /T /F` para árvore cancelável no host, resolução de `cmd.exe`/quoting, paths com drive, CI `windows-latest` Node 22. CI do pin passou quatro jobs (Linux Node 22 e 24, macOS e Windows). E2E usa fontes, testes de CLI lançam o binário construído. | Sinal relevante para Windows, sem homologação na RX 580 ou no Windows Lia. Reaproveitar ideias de teste com argv, drive, espaços, cancelamento e descendente, no supervisor e instalador existentes. [Host process tree][sand-procs] · [Comandos Windows][sand-win] · [Workflow][sand-ci-code] · [Resultado upstream][sand-ci] |
| Fronteiras de segurança | Execução sem sandbox herda ambiente do processo. O executor solicita modo de permissões amplo ao montar a chamada e os adaptadores aplicam as opções próprias. Essa fronteira depende do backend efetivo. Hooks de host executam comandos configurados. O bind mount de repo/credenciais e rede precisam de análise por backend. Sessões, logs de stdout e raw de parsing podem carregar dados sensíveis. | Usar como referência de contratos e testes, sem executar nas contas, hosts ou worktrees Lia. Não equiparar filtragem de contexto a contenção de acesso. Separar credenciais do contexto que o agente vê. [Sem sandbox][sand-host] · [Adaptadores][sand-permissions] · [Tipos e limites][sand-kinds] |

Em dependências, o manifesto declara `@clack/prompts` e `@standard-schema/spec` de runtime e SDKs opcionais para E2B, Daytona, Vercel Sandbox, Modal e Sprites. O código usa Effect, empacotado com dependências no build, e o CI testa Node 22 e 24. A licença MIT da raiz não inventaria as licenças do bundle, imagens de contêiner ou runtimes de agente. [Manifesto][sand-pkg] · [Configuração do bundle][sand-bundle]

**Recomendação Sandcastle.** Manter como referência arquitetural. Adaptar testes pequenos de ciclo de vida e uma declaração de capacidades por backend no Alethe/Studio. Transferir o aceite de schema, aprovação, término do processo e efetividade da conta como campos distintos. Aceite sugerido com CLI falso em que a última mensagem imprime conclusão, deixa filho pendurado e perde recibo. O supervisor precisa envolver e terminar o filho quando aplicável, preservar a versão de artefato aprovada e nunca reportar `passed` sem um estado de encerramento compatível. Isolamento real e consumo de RAM/disco ainda exigem teste no Windows alvo. [Implementação][sand-orch] · [Teste Windows externo][sand-ci-code]

## Radar seletivo do perfil e contribuições

| Referência e revisão | Evidência, licença e transferência |
|---|---|
| [harness-claude-code-usage-repro][repro] · `96c8ee7f` · 19/08 | Fixture publicada do autor injeta stream sintético no bridge `@ai-sdk/harness-claude-code@1.0.78` e relata último passo recebendo uso acumulado do turno (esperado 1.800/70, relatado 2.800/120). Árvore do pequeno repro sem licença explícita. **P0 Alethe**, elaborar fixture autoral com números diferentes. Testa a unidade de uso, distinta da repetição do mesmo recibo. Estado do defeito em versões atuais não verificado. |
| [agent-proxy Gist][proxy] · `e142f08f` · 26/11 | Sem deps externas além do Node, ordena bytes por schema e compara aproximação de tokens com uso reportado. Grava corpo bruto de requests, Markdown com headers parcialmente redigidos e resposta. Gist sem licença explícita. **P1 Hub**, medir bytes por envelope anônimo e registrar uso agregado autorizado pelo fornecedor. Não reproduzir captura integral, rede/proxy ou transcrições. |
| [cookout][cookout] · `7677c303` · 15/12 | Board auto-hospedado de conversas e agentes. Código de inbox, acks e testes; licença não identificada na raiz. **P1 referência** para fila de decisões humanas, item aguardando, responsável e ack, dentro de Studio/Alethe/Hub. Instalar um segundo sistema de chat não resolve identidade/recibo do fluxo atual. |
| [slopwatch][slopwatch] · `24984a55` · 20/04 | Experimento TypeScript/Bun de eventos, janela histórica. Sem licença identificada na raiz. **P2 referência**, apenas se precisar comparar tipos de eventos/observabilidade. |
| [evalite][evalite] · `4129d73f` · 09/11 | Harness de avaliações TS, raiz MIT, arquivado pelo autor com recomendação explícita de Langfuse. **P2 histórico** de fixtures/scorers, sem adoção de pacote arquivado ou serviço. |
| [dictionary-of-ai-coding][dictionary] · `8a56b8ae` · 12/11 | README gerado de entradas e currículo. Sem licença identificada na raiz. **P2 referência**, taxonomia curta para Skills/Research e gerador determinístico de índice. |
| [course-video-manager][cvm] · `d22fb0d9` · 15/12 | App real do autor para mapa de objetivos e revisão de material, perfis separados para planejamento e produção. Sem licença identificada na raiz. **P2 Forge/Studio**, referência seletiva de fluxo e separação por perfil. A documentação menciona banco de produção e WSL2 no perfil de planejamento. Nenhuma instância, asset ou credencial usada. |
| [ai-hero-cli][aihero-cli] · `2978c525` · 12/11 | CLI MIT de exercícios. **P2 referência** de fixtures guiadas por contexto. A validação existente do Studio/Forge tem prioridade. |
| [ts-reset][tsreset], [fork agent-browser][browser-fork], [fork skills-zh][skill-fork] | Projetos e forks do grafo público conferidos em metadados. O fork do navegador copia uma origem alheia. A tradução preserva a família Skills. Sem ficha independente ou alegação de paridade. |

Os links de currículo, guias e pacote acima são fontes complementares. Contagem de estrelas e listas de forks auxiliam descoberta, sem provar adoção ou ganho de eficiência. Relatórios e medições de runtime deste recorte são externos ou propostas. Nenhum teste do upstream, instalação, execução de hook ou autenticação ocorreu neste estudo. Tokens, chamadas de modelo, modelo/esforço e retrabalho `not_reported`. Janela de coleta e redação desta frente de 12:57 a 13:02 UTC, aproximadamente, sem contabilização de tempo ativo.

[profile]: https://github.com/mattpocock
[aihero]: https://www.aihero.dev/skills
[skills-tree]: https://github.com/mattpocock/skills/tree/4cf254eb8ad1036500595515332f8b3030c25cce
[skills-license]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/LICENSE
[skills-release]: https://github.com/mattpocock/skills/releases/tag/v1.3.2
[skills-ci]: https://github.com/mattpocock/skills/actions/runs/49536878917
[plugin]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/.claude-plugin/plugin.json#L20-L49
[humanlayer-license]: https://github.com/humanlayer/skills/blob/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/LICENSE
[credits]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/pr/CREDITS.md
[skills-adr]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/.agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies.md
[skills-setup]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/README.md#installation-30-second-setup
[grilling]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/grilling/SKILL.md
[domain]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/domain-modeling/SKILL.md
[spec]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-spec/SKILL.md
[tickets]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/to-tickets/SKILL.md
[implementation]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/implement-spec/SKILL.md
[diagnose]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/diagnosing-bugs/SKILL.md
[tdd]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/tdd/SKILL.md
[review]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/code-review/SKILL.md
[design]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/codebase-design/SKILL.md
[architecture]: https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/improve-codebase-architecture/SKILL.md
[copilot-skills]: https://docs.github.com/en/copilot/concepts/customizations/agent-skills
[vscode-skills]: https://code.visualstudio.com/docs/agent-customization/agent-skills
[sand-tree]: https://github.com/mattpocock/sandcastle/tree/181c1fd559cff132c501a3ff469c83a374c998d1
[sand-license]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/LICENSE
[sand-release]: https://github.com/mattpocock/sandcastle/releases/tag/v0.19.0
[sand-pkg]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/package.json
[sand-ci]: https://github.com/mattpocock/sandcastle/actions/runs/49541214808
[sand-ci-code]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/.github/workflows/ci.yml#L93-L118
[agent-providers]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/docs/guide/agent-providers.md
[sand-kinds]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/docs/guide/kinds-of-sandbox.md
[sand-worktree]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/WorktreeManager.ts
[sand-cleanup]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/WorktreeManager.ts#L565-L646
[sand-permissions]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/AgentProvider.ts#L2205-L2224
[sand-bundle]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/tsup.config.ts
[sand-lifecycle]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/SandboxLifecycle.ts
[run]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/run.ts
[sand-run-doc]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/docs/guide/run.md
[sand-orch]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/Orchestrator.ts#L127-L322
[sand-sync]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/lifecycleSync.ts
[sand-session-doc]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/docs/guide/sessions-and-structured-output.md
[sand-precheck]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/resumePrecheck.ts
[sand-session]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/SessionStore.ts
[sand-hooks]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/docs/guide/hooks.md
[sand-output]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/extractStructuredOutput.ts#L16-L77
[sand-retries]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/run.ts#L849-L935
[sand-parser]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/AgentProvider.ts
[sand-procs]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/sandboxes/hostProcessTree.ts
[sand-win]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/src/sandboxes/windowsCommand.ts
[sand-host]: https://github.com/mattpocock/sandcastle/blob/181c1fd559cff132c501a3ff469c83a374c998d1/docs/guide/guide-no-sandbox.md
[jcode]: https://github.com/BloomRX/Lia-Research/pull/20
[repro]: https://github.com/mattpocock/harness-claude-code-usage-repro/tree/96c8ee7f042beacccdd5ff096cd28726cf6db984
[proxy]: https://gist.github.com/mattpocock/5b3d76ea21f5f698aefded47a9cea3b1/e142f08fd2d1de0adc914355112d6f2b56386959
[cookout]: https://github.com/mattpocock/cookout/tree/7677c30307a125cefb1f839f94c6070cdcf475c9
[slopwatch]: https://github.com/mattpocock/slopwatch/tree/24984a55078aa2141206e9c2fd7b4061aba31217
[evalite]: https://github.com/mattpocock/evalite/tree/4129d73fe5cbba256fe8db91ef3f475ea4a04389
[dictionary]: https://github.com/mattpocock/dictionary-of-ai-coding/tree/8a56b8ae80dd184f83a958e898516bff52653633
[cvm]: https://github.com/mattpocock/course-video-manager/tree/d22fb0d96089827553313246acb37843d9bd106f
[aihero-cli]: https://github.com/mattpocock/ai-hero-cli/tree/2978c525c8ee17e26f45304e64e656af15f36dd4
[tsreset]: https://github.com/mattpocock/ts-reset
[browser-fork]: https://github.com/mattpocock/agent-browser
[skill-fork]: https://github.com/Karasukaigan/skills-zh
