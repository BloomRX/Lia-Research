# PStack · origem, distribuições, Skills e radar de criadores

**Parecer** · Adaptar técnicas e manter os pacotes como referências. Inspeção estática de manifests, históricos, Skills e trechos de scripts. Comparação determinística de árvores Git executada em Python autoral. Adoção em aberto. Nenhuma Skill, hook, instalação, consulta a transcrição privada, chamada a modelo externo ou teste no Windows alvo foi executado.

## 1. Origem, licença e atividade

| Distribuição | Autoria, origem e atividade no pin | Direitos |
|---|---|---|
| **Cursor oficial** | O catálogo oficial é `cursor/plugins`. O manifesto PStack identifica Lauren Tan. `poteto` introduziu o pacote em 23/05/2026 (`24bd6eb8`). O pin lido é `f99500fad55ea7f3fd1e54fc392364c0762321bc` (15/12). O commit mais recente do caminho até a coleta é `aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb` (04/12, no-prose, eval e reframe). Manifesto, licença, README e árvore de Skills têm os mesmos blobs nos dois pinos. Versão **0.15.51**. [Manifesto][manifest] · [Introdução][debut] · [Última alteração][latest] | MIT em `pstack/LICENSE`, © 2026 Lauren Tan. [Licença][license] |
| **Espelho Backnotprop** | `backnotprop/pstack` foi criado em 27/05/2026. Michael Ramos descreve o repo como espelho de upstream em branch própria, com adaptações no `main`. A API indica `fork:false` e a origem comum é demonstrada pelos blobs. Pin `58ed5ba6de650f1388de151375a9ba0b98ffba94`, 15/12 às 05h39 UTC, registro de sync sem mudança upstream. Mesma versão **0.15.51**. As APIs de tags e releases responderam listas vazias. [README][mirror] · [Processo de sync][sync] · [Log][synclog] | `LICENSE` byte a byte igual à licença de Lauren. Marcas, artes de patrocínio, dependências e runtime contratado têm escopos próprios. [Licença espelho][mirrorlicense] |

O README registra a experiência de Lauren em Meta, Netflix e Cursor e a contribuição no React Compiler. Na data da coleta seu perfil público indica engenharia em xAI e o React Compiler core. O GitHub também retorna as organizações públicas React, Anysphere e xAI. A distribuição PStack oficial observada é a do Cursor, com autoria atribuída a Lauren. O perfil de Michael Ramos e o README do espelho identificam a manutenção independente e o patrocínio Plannotator. O artigo de Lauren no X, indicado no espelho, retornou HTTP 403. [Perfil Lauren][lauren] · [Perfil Michael][ramos] · [README original][readme] · [Artigo indicado][article]

## 2. Comparação determinística executada

| Recorte | Cursor | Espelho | Resultado |
|---|---:|---:|---|
| Blobs das distribuições | 643 | 713 | 616 comuns idênticos, 27 comuns alterados, 70 exclusivos do espelho |
| `skills/<nome>/SKILL.md` | 60 | 60 | 44 iguais, 16 adaptadas, mesmos nomes |
| `SKILL.md` adicionais dentro de Benny | 3 | 3 | pertencem a automações fora do diretório principal |
| Princípios entre as 60 folhas | 24 | 24 | 24 idênticas |
| Marcadores `disable-model-invocation: true` nas folhas lidas | 59 | 59 | espelho com 59 YAML de política equivalentes |
| Bytes dos 60 arquivos `SKILL.md` | 185.645 | 196.617 | +10.972 B de armazenamento de texto |

As 16 folhas alteradas são `arena`, `automate-me`, `create-verification-skill`, `how`, `interrogate`, `ketchup`, `maintain-verification-skill`, `no-comments`, `no-prose`, `poteto-help`, `poteto-mode`, `recall`, `reflect`, `setup-pstack`, `show-me-your-work` e `swarm`. Predominam adaptação de ferramentas, paths e runtime. O espelho também carrega correções em `no-comments` e `watch-pr`. A primeira preserva para revisão comentário sobre regra externa indisponível e prossegue após reprovação de uma tentativa. O watcher exclui forks do conjunto observado e sanitiza caracteres de controle na renderização. Comentários e saídas externas continuam sendo dados não confiáveis. [Sync][sync] · [Comentários][comments] · [Watcher][watchpatch]

| Skill | Cursor B | Espelho B |
|---|---:|---:|
| poteto-mode | 11.238 | 15.194 |
| arena | 4.601 | 5.029 |
| swarm | 2.718 | 3.448 |
| interrogate | 2.314 | 2.353 |
| recall | 5.176 | 6.060 |
| no-prose | 4.332 | 4.498 |

Os bytes contam arquivos, sem suas referências, prompts de worker, regras ou logs. Aberturas efetivas, bytes de contexto runtime, chamadas, tokens de entrada/saída/cache, qualidade, RAM e latência são `not_reported`. O mantenedor do espelho relata em 23/11 que no Codex 0.165 o YAML evitou carregar a descrição no startup. Essa verificação é relatada pelo upstream. [Política Codex][policygen] · [Log][synclog]

**Reprodução.** Salvar as árvores por `gh api 'repos/cursor/plugins/git/trees/f99500fad55ea7f3fd1e54fc392364c0762321bc?recursive=1'` e `gh api 'repos/backnotprop/pstack/git/trees/58ed5ba6de650f1388de151375a9ba0b98ffba94?recursive=1'`. Rodar `python3 experiments/pstack-tree-receipt.py cursor-tree.json port-tree.json > resultado.json` a partir desta pasta. O [script](experiments/pstack-tree-receipt.py) e o [recibo](experiments/pstack-tree-receipt.json) estão preservados. O script rejeita árvore truncada e compara blobs, nomes e bytes. SHA-256 do script `77321d405efc20252edb1b7e6046c8eef563dec27093b95febfa13f49f568c3d`. SHA-256 do recibo `6a81a6eba02c7fa90dc427417c50d016f84fffb54b880229675df37a68ccbeb7`.

## 3. Skills, evidência e recomendação

O `poteto-mode` roteia a tarefa para um dos 22 playbooks, comunica paths aos workers e abre uma folha de princípio conforme a aplicação. `orchestrate` aparece no histórico, inclusive com scripts removidos em `c742dd61`. O pin atual distribui seus fluxos entre plano, autonomia, QA, babysit, ship e retomada, sem Skill independente com aquele nome. [Router][mode] · [Playbooks][playbooks] · [Histórico][orchhistory]

| Skills | Capacidade observada | Delta Lia e recomendação |
|---|---|---|
| `arena`, `architect`, `blast-radius` | Brief/rubrica compartilhados, isolamento de candidatos, juiz separado, síntese e revalidação. Arquitetura aciona comparação de desenhos em fronteiras relevantes. | **Consolidar** na Research Arena. Rubrica congelada, julgamento por versão e escolha de variante só quando existe disputa real de desenho. Cada variante e arbitragem adicionam chamadas. [Arena][arena] |
| `swarm`, `interrogate` | Fan-out por partição, agregação e revisão crítica que exige falha reproduzível no código. | **Consolidar** na orquestração. Cada achado tem escopo, origem, repro e estado. Um revisor por delta de baixo risco e medição do custo do fan-out. [Swarm][swarm] · [Interrogate][interrogate] |
| `poteto-mode`, `setup-pstack`, `poteto-help` | Folhas por trigger, esforço por papel e rotas configuradas. Defaults anunciados usam modelos frontier em vários papéis e três seats no painel. | **Consolidar** seleção em Alethe e notas de gatilho nas Skills existentes. Guardar modelo solicitado e efetivo, esforço e recibo para avaliar custo. [Modo][mode] · [Configuração][setup] |
| Playbooks `autopilot-full`, `autopilot-stack`, `shipping` | Revisor independente verifica head e risco do delta, prova ao vivo antes do merge, sondagem por efeitos e variante que para em verificado. | **Adaptar** gate por SHA/artefato, independente de autor e proporcional às mudanças. Merge continua com responsável. [Autopilot][full] · [Stop at verified][stack] |
| `correct`, `tdd` e `principle-test-behavior-not-implementation` | Corrige classe de erro por arquitetura, tipos, lint, teste e documentação residual. Prova da regressão falha antes. TDD admite exceção para prova impraticável. | **Adaptar** às regressões de rascunho, paths pessoais e divergência entre dev e empacotado, com fixtures próprias. [Correct][correct] · [TDD][tdd] |
| `create-verification-skill`, `maintain-verification-skill` | Feature map com caminhos reais, `doctor`, acionamento, prova, limpeza e manutenção em conjunto com a feature. | **Adaptar** para Studio V2 e Forge usando QA atual. Índice de comportamentos e negativos por superfície e hash do binário. [Criação][createverify] · [Manutenção][maintverify] |
| `create-formal-verification-skill`, `maintain-formal-verification-skill`, `statechart` | TS coleta resultados TLC/TLA+, provas Lean 4 e projeta grafos Mermaid. Distingue falha, lacuna e axioma. | **Manter como referência**. Primeiro modelar replay/reserva em fixture barata. Escalar para verificador formal conforme a propriedade em aberto. [Statechart][statechart] |
| `no-prose`, `benchmark-checklist` | Troca instruções por mecanismos verificáveis e pede ablação cega, check de arquivos realmente abertos, fiscalização de contaminação e esforço. Benchmark alterna baseline/intervenção e reporta dispersão. | **Adaptar** às Skills de eficiência. Vincular cláusula a check e medir antes de remover texto. [No-prose][noprose] · [Eval][eval] · [Checklist][bench] |
| `recall`, `reflect`, `automate-me`, `session-pickup`, `pause-safely` | Restringe workspace e período, cruza checkpoint e estado ao vivo, roteia aprendizado durável para Skill existente. Pode exigir fan-out e leitura de logs. | **Consolidar** em Studio, Alethe e Hub. Começar por índice/recibos e abrir trechos somente se relevantes. Mudança persistente de instrução passa por revisão. [Recall][recall] · [Reflect][reflect] · [Automate-me][autome] · [Retomada][pickup] |
| `show-me-your-work`, `ketchup`, `ketchup-video`, `make-bot-ui` | Trilha de decisões, comunicação ao operador e prosa/HTML/vídeo conforme superfície. | **Manter como referência**. Adaptar só a trilha mínima que falte no handoff atual. Vídeo é complementar à prova. [Trilha][trail] · [Ketchup][ketchup] |
| `no-comments`, `unslop`, `technical-writing`, `bro`, `in-your-own-words`, `how`, `why`, `teach` | Crítica de prosa/comentários, reformulação, explicação arquitetural e didática. Correção do espelho preserva regra externa indisponível para inspeção. | **Consolidar** onde as orientações já vivem. Lint limitado a regra objetiva, com preservação de comentários de contrato, interoperabilidade e licença. [Skills][allskills] · [Correção][comments] |
| `sharpen`, `reframe`, `figure-it-out`, `typescript-best-practices` | Refinamento, vocabulário de domínio, investigação orientada a evidência e padrões TS. | **Manter como referência**. Preflight leve no refinamento e padrões TS no compilador e nos lints atuais. [Skills][allskills] |
| 24 `principle-*` e Benny | Princípios explicitados por gatilho. Benny acrescenta três Skills de setup, triagem, reprodução/correção e configuração de automação externa. | **Consolidar** princípios selecionados em contratos existentes. **Descartar** importação de Benny na configuração atual, que já tem canais e supervisão próprios. [Princípios][mode] · [Benny][benny] |

As 24 folhas com prefixo `principle-` são `attack-the-premise`, `boundary-discipline`, `build-the-lever`, `encode-lessons-in-structure`, `exhaust-the-design-space`, `experience-first`, `explain-the-number`, `fix-root-causes`, `foundational-thinking`, `guard-the-context-window`, `laziness-protocol`, `make-operations-idempotent`, `migrate-callers-then-delete-legacy-apis`, `minimize-reader-load`, `model-the-domain`, `never-block-on-the-human`, `outcome-oriented-execution`, `prove-it-works`, `redesign-from-first-principles`, `separate-before-serializing-shared-state`, `sequence-verifiable-units`, `subtract-before-you-add`, `test-behavior-not-implementation` e `type-system-discipline`. [Árvore oficial][allskills]

## 4. Runtime e superfícies de execução

| Runtime | Evidência | Limite |
|---|---|---|
| **Cursor** | Manifesto oficial registra Skills e os agentes `poteto-agent` e `comment-sicko`. Playbooks referem-se a Task, /loop, Cursor Automations, cloud agents e PR/CI. | Ferramentas, modos, cota e permissões variam. Há playbooks que fazem mutações Git e ações externas. [Manifesto][manifest] · [Playbooks][playbooks] |
| **Claude Code** | Upstream publica árvore gerada em `harness/pstack`, registrada no marketplace. Adapter mapeia Task para Agent, cloud para worktree e paths/modelos. | Bugbot, Automations e status de cloud dashboard ficam de fora. Instalar folhas do espelho é uma distribuição diferente do plugin gerado. [Marketplace][market] · [Gerador][generated] · [Adapter][claude] |
| **Codex** | Espelho gera 59 YAML com `policy.allow_implicit_invocation: false`. README e log indicam ativação explícita por `$skill`. | Evidência cobre descoberta e política em uma versão relatada pelo mantenedor. Paridade de execução, watcher e painel multivendor não testada. [Política][policygen] · [Log][synclog] |
| **Antigravity** | Espelho mapeia invoke_subagent, define_subagent, schedule, browser, paths e modelos em adapter. | Loader descrito ignora poteto-agent devido ao slug Cursor. Tiers flexíveis não garantem vendors distintos. Plugin prefixado evita colisão com /swarm nativo. [Adapter][agy] |
| **GitHub Copilot** | Documentação oficial reconhece Skills no formato SKILL.md. Folha portátil pode ser ensaiada com manifesto simples e escopo local. | Nenhum adapter PStack nativo no pin. Confirmar carregamento/opt-in na versão usada e funcionamento dos comandos. O Copilot no Orchestrator é suporte de outro projeto. [Docs oficiais][copilot] |
| **Pi e OpenCode** | README do espelho anuncia distribuição por CLI de Skills. | Capacidade de executar cada operação depende do runtime. [Espelho][mirror] |

O manifesto lido não registra bloco de hooks automáticos. Instruções de Skills ainda podem executar comandos e ações externas. O bootstrap de `watch-pr` pode instalar Bun dependencies pelo lockfile e usar GitHub CLI autenticado. `worktree-audit.sh` pode fazer fetch e consultar PR. O playbook de limpeza prevê remoção. Benny pode envolver eventos de GitHub/Slack e segredos configurados. `statechart` inclui wrappers Node/Bun/Deno, TLA+ via Java/TLC e instalações via mise. Existem rotas explícitas para Windows no encerramento de processos. O download Lean automatizado no script abrange Linux/macOS, com resolução por toolchain instalada para outros sistemas. Compatibilidade no Windows alvo precisa de teste à parte. [Bootstrap][bootstrap] · [Auditoria de worktree][wtaudit] · [Limpeza][wtclean] · [Benny][benny] · [Statechart][statechart] · [Toolchain Lean][leantools]

## 5. Radar dos criadores

Consulta de perfis, organizações, pins, forks de autoria relevante e Gists públicos em 15/12. Lauren fixa Cursor/plugins, React, React.dev, React Native e Hiring Without Whiteboards. Michael fixa PStack, Plannotator, Effective HTML, Herdr Annotate, Fast Style Transfer CoreML e Victory. O recorte abaixo seleciona deltas úteis à engenharia Lia. [Lauren][lauren] · [Michael][ramos]

| Projeto e pin | Evidência, licença e utilidade |
|---|---|
| **Noodle**, Lauren, `82d2921c52370f23f29086de81ccfb600939c037` (19/03/2026) | MIT raiz. Orquestrador Go com contrato de runtime, checkpoints canônicos, auditoria de ordens e código de grupos de processo Windows/Unix. Comparar checkpoint e reconciliação no Alethe. [Runtime][noodleruntime] · [Checkpoint][noodlecheckpoint] · [Windows][noodlewin] |
| **Brainmaxxing**, Lauren, `ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc` (27/02/2026) | MIT raiz. Vault Markdown/Obsidian com brain, reflect, ruminate, meditate, plan e review. Hooks de início e pós-edição para injeção e indexação. No Lia aproveitar distinção entre fato, memória e proposta, com leitura seletiva e edição revisada. [README][brain] · [Hooks][brainhooks] |
| **Verification Skill Example**, Lauren, `d5abe70d0d8c671672b6cef4069363f26c488feb` (30/07/2026) | Feature map de desktop ficcional, sem driver real e sem licença encontrada na árvore. Referência de estrutura para QA em Studio/Forge. [Exemplo][verifyexample] |
| **How**, Lauren, `b1ef42969ea7a2bb50aa26c2480274828a0385e7` (14/04/2026) | MIT raiz. Explicação de módulos por fluxo, arquivos e fronteiras. Relacionado à folha `how`; registrar no radar sem duplicar tecnologia. [How][how] · [Gist histórico de documentação orientando desenvolvimento][ddd] |
| **Machine**, Michael, `369bb017edd1eed06cb4a25c09ebf247740f8ba5` (26/10/2026) | Engine TS e SQLite com máquina declarada, transições limitadas por ator, histórico e MCP. **FSL-1.1-MIT** restringe uso concorrente e tem mudança futura por versão. Referência de estados e aprovação humana Alethe. [Engine][machine] · [Store][machinestore] · [Licença][machinelicense] |
| **Orchestrator**, Michael, `583acf4b469b91131f96ae2136797749c788b4c7` (10/07/2026) | CLI separado do PStack, com registro de runtimes e plano tipado. ADRs de contabilização no adaptador e de Copilot ajudam a especificar o modelo e método efetivos. **BSL 1.1** com uso interno permitido nos termos do arquivo e restrição a serviço de orquestração comercial hospedado. Transição para Apache-2.0 conforme cláusula e data nominal 09/07/2029. [Launch plan][orchestrator] · [ADR uso][orchtokens] · [ADR Copilot][orchcopilot] · [Licença][orchlicense] |
| **Plannotator**, Michael, `8ac66a8ec646de7e66f5c09a38e750c93ad45242` (15/12/2026) | Reutilizar **LR-UI-002**. Delta candidato é estudo do watcher Pi por arquivo exato, com teste e recibos upstream de lsof/SSE para comparar com ociosidade Lia. Árvore tem Apache/MIT por componente e licenças distintas para assets de terceiros. [Teste][plannertest] · [Evidência #1089][plannergist] · [Licença core][plannercore] |
| **Prompt Tower**, Michael, `fa4c34303ad255953485e08f8edaa3e880496c25` (23/12/2025) | AGPL-3.0. Extensão seleciona contexto e estima tokens por biblioteca gpt-tokenizer. Estimativa não equivale ao uso real do provedor. Referência de UX seletiva para Hub. [Contador][prompttokens] · [Licença][promptlicense] |
| **rg_history** e **pi-move**, Michael | rg_history `dd78a934da03fdc177ab66d54d18484fcca651a9`, 20/12/2025, propõe ripgrep nos históricos Claude. pi-move `54128610718bd1033c8dbdc6d2f4834b13ee55a4`, 05/06/2026, propõe mover sessão Pi e opcionalmente mudanças para worktree. Licença não encontrada nas árvores. Referências à pesquisa JCode e retomada por checkpoint. [rg_history][rghistory] · [pi-move][pimove] |
| **bro**, Michael, `08f40b4ba959d11ce7dcddd13aa2a6ab720be3a5` (23/11/2026) | Reformulação, status e storyboard. Sem licença de raiz localizada. A licença de `skills/sharpen` não se estende ao pacote separado. No PStack, ler a folha daquele pin no escopo MIT. [Bro][bro] · [Atribuição][mirror] |
| **ScrapMCP**, Michael, `ab4fac5ecf01890f4813ad657eccbd30b5e95ff9` (12/12/2026) | MIT raiz. Ingestão, busca e MCP de acervo visual com caminhos de serviços externos. Referência para curadoria de UI/jogos com fixtures próprias, com direitos de imagens e credenciais tratados à parte. [MCP][scrap] · [Ingestão][scrapingest] |
| **Product Engineering**, Michael e colaboradores, `0642a58496d4dfa1de9688a82c29dfa34d24370a` (30/08/2026) | Apache-2.0 raiz e NOTICE. Manifesto foundry lista a proveniência e os direitos de cada componente incorporado. Seis trilhas de design/QA e router. Modelo de recibo por arquivo e prova de UI em Forge/Studio. [Manifesto][pe] · [NOTICE][penotice] |

## 6. Sequência proposta

1. **P0 Studio/Forge**. Converter as reprovações conhecidas em fixtures sintéticas e checks do executável empacotado. Manifesto restrito à feature com hash, build, entradas, negativos, tela/log e estado. A prova deve falhar no candidato defeituoso.
2. **P0 Alethe/Hub**. Identidade efetiva e SHA da tentativa/artefato no recibo. Watcher evidencia progresso por efeitos com limite proporcional à memória. Reusar conclusões JCode sobre idempotência e contexto seletivo.
3. **P1 Research**. Testar ablação primeiro para instruções que repetem um check. Se sobrar hipótese comportamental, fixar modelo/esforço/tarefa, randomizar ordem cega, registrar abertura de contexto e medir tokens informados quando disponíveis.
4. **P1 Copilot externo**. Ensaiar folhas portáteis de requisitos, TDD e handoff. Comparar com instruções existentes e manter integração de conta ou painel fora do primeiro ensaio.
5. **P2 Formal**. Se a fixture não cobrir exclusão entre reservas e perda de confirmação, avaliar modelo reduzido e verificar separadamente o replay do produto. Gate de toolchain permanece isolado.

[manifest]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/.cursor-plugin/plugin.json
[debut]: https://github.com/cursor/plugins/commit/24bd6eb895d63a6e76fabfea2cb344384d177d79
[latest]: https://github.com/cursor/plugins/commit/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb
[license]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/LICENSE
[mirror]: https://github.com/backnotprop/pstack/blob/58ed5ba6de650f1388de151375a9ba0b98ffba94/README.md
[sync]: https://github.com/backnotprop/pstack/blob/58ed5ba6de650f1388de151375a9ba0b98ffba94/MIRROR.md
[synclog]: https://github.com/backnotprop/pstack/blob/58ed5ba6de650f1388de151375a9ba0b98ffba94/SYNC-LOG.md
[mirrorlicense]: https://github.com/backnotprop/pstack/blob/58ed5ba6de650f1388de151375a9ba0b98ffba94/LICENSE
[lauren]: https://github.com/poteto
[ramos]: https://github.com/backnotprop
[readme]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/README.md
[article]: https://x.com/poteto/article/2094457600259842065
[comments]: https://github.com/backnotprop/pstack/pull/14
[watchpatch]: https://github.com/cursor/plugins/pull/1194
[policygen]: https://github.com/backnotprop/pstack/blob/58ed5ba6de650f1388de151375a9ba0b98ffba94/mirror-assets/codex-policy.py
[mode]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/SKILL.md
[playbooks]: https://github.com/cursor/plugins/tree/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/playbooks
[orchhistory]: https://github.com/cursor/plugins/commit/c742dd61706fbacc1b95f1a20b7b988cf096ce6c
[allskills]: https://github.com/cursor/plugins/tree/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills
[benny]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/automations/benny/README.md
[market]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/.claude-plugin/marketplace.json
[generated]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/scripts/generate-pstack-harness-trees.mjs
[claude]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/docs/harness/claude-code.md
[agy]: https://github.com/backnotprop/pstack/blob/58ed5ba6de650f1388de151375a9ba0b98ffba94/docs/harness/antigravity.md
[copilot]: https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
[bootstrap]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/scripts/bootstrap.ts
[wtaudit]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/scripts/worktree-audit.sh
[leantools]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/statechart/scripts/lean/toolchain.ts
[ddd]: https://gist.github.com/poteto/47b2e58c6e82dc70e93f33b1a1b1514a
[plannergist]: https://gist.github.com/backnotprop/1b16f1e8304544009db811cce546b869
[arena]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/arena/SKILL.md
[swarm]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/swarm/SKILL.md
[interrogate]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/interrogate/SKILL.md
[setup]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/setup-pstack/SKILL.md
[correct]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/correct/SKILL.md
[tdd]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/tdd/SKILL.md
[createverify]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/create-verification-skill/SKILL.md
[maintverify]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/maintain-verification-skill/SKILL.md
[statechart]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/statechart/SKILL.md
[noprose]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/no-prose/SKILL.md
[bench]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/benchmark-checklist/SKILL.md
[recall]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/recall/SKILL.md
[reflect]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/reflect/SKILL.md
[autome]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/automate-me/SKILL.md
[trail]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/show-me-your-work/SKILL.md
[ketchup]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/ketchup/SKILL.md
[full]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/playbooks/autopilot-full.md
[stack]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/playbooks/autopilot-stack.md
[eval]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/playbooks/eval.md
[pickup]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/playbooks/session-pickup.md
[wtclean]: https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md
[noodleruntime]: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/dispatcher/runtime.go
[noodlecheckpoint]: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/canonical_checkpoint.go
[noodlewin]: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/dispatcher/process_group_windows.go
[brain]: https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/README.md
[brainhooks]: https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/settings.json
[verifyexample]: https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/README.md
[how]: https://github.com/poteto/how/tree/b1ef42969ea7a2bb50aa26c2480274828a0385e7
[machine]: https://github.com/backnotprop/machine/blob/369bb017edd1eed06cb4a25c09ebf247740f8ba5/src/engine/engine.ts
[machinestore]: https://github.com/backnotprop/machine/blob/369bb017edd1eed06cb4a25c09ebf247740f8ba5/src/engine/sqlite-store.ts
[machinelicense]: https://github.com/backnotprop/machine/blob/369bb017edd1eed06cb4a25c09ebf247740f8ba5/LICENSE
[orchestrator]: https://github.com/backnotprop/orchestrator/blob/583acf4b469b91131f96ae2136797749c788b4c7/packages/core/src/runtime/launch-plan.ts
[orchtokens]: https://github.com/backnotprop/orchestrator/blob/583acf4b469b91131f96ae2136797749c788b4c7/adr/decisions/0025-normalize-token-usage-at-runtime-adapter-boundaries-20260619-154303.md
[orchcopilot]: https://github.com/backnotprop/orchestrator/blob/583acf4b469b91131f96ae2136797749c788b4c7/adr/decisions/0059-add-github-copilot-cli-process-runtime-20260707-175401.md
[orchlicense]: https://github.com/backnotprop/orchestrator/blob/583acf4b469b91131f96ae2136797749c788b4c7/LICENSE
[plannertest]: https://github.com/backnotprop/plannotator/blob/8ac66a8ec646de7e66f5c09a38e750c93ad45242/apps/pi-extension/server/file-browser-watch.test.ts
[plannercore]: https://github.com/backnotprop/plannotator/blob/8ac66a8ec646de7e66f5c09a38e750c93ad45242/packages/core/LICENSE
[prompttokens]: https://github.com/backnotprop/prompt-tower/blob/fa4c34303ad255953485e08f8edaa3e880496c25/src/services/TokenCountingService.ts
[promptlicense]: https://github.com/backnotprop/prompt-tower/blob/fa4c34303ad255953485e08f8edaa3e880496c25/LICENSE
[rghistory]: https://github.com/backnotprop/rg_history/tree/dd78a934da03fdc177ab66d54d18484fcca651a9
[pimove]: https://github.com/backnotprop/pi-move/tree/54128610718bd1033c8dbdc6d2f4834b13ee55a4
[bro]: https://github.com/backnotprop/bro/tree/08f40b4ba959d11ce7dcddd13aa2a6ab720be3a5
[scrap]: https://github.com/backnotprop/scrapmcp/blob/ab4fac5ecf01890f4813ad657eccbd30b5e95ff9/src/mcp.ts
[scrapingest]: https://github.com/backnotprop/scrapmcp/blob/ab4fac5ecf01890f4813ad657eccbd30b5e95ff9/src/ingest.ts
[pe]: https://github.com/backnotprop/product-engineering/blob/0642a58496d4dfa1de9688a82c29dfa34d24370a/foundry/MANIFEST.json
[penotice]: https://github.com/backnotprop/product-engineering/blob/0642a58496d4dfa1de9688a82c29dfa34d24370a/NOTICE
