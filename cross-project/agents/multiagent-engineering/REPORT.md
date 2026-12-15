# Engenharia multiagente, qualidade, conhecimento e eficiência

| Campo | Valor |
|---|---|
| ID | `LR-CMP-008` |
| Data | 2026-12-15 |
| Base Lia Research | `89758bc587255679249c78eb2e37644987984fb3` |
| Estado da pesquisa | PARTIALLY_TESTED · fontes inspecionadas e contratos isolados exercitados |
| Resultado de execução | LOCAL_TESTS_PASS · fixtures autorais e leitor Hub pinado, Linux x86-64, sem modelos |
| Recomendação | **ADAPT** · mudanças estreitas nas ferramentas e Skills canônicas |
| Decisão de adoção | — nenhuma registrada |
| Escopo | Alethe, Studio, Agent Hub, Research, Forge e perfil Copilot externo |
| Hardware de referência | Windows, Ryzen 5 5500, 16 GB RAM e RX 580 |
| Direitos | Registros por componente e por pin nos anexos. Fixtures e scripts de medição autorais. |

## 1. Decisões que a evidência permite preparar

1. **Antecipar regressões com contratos verificáveis.** Preflight para campos de difusão pública e requisitos aceitos. Preservação de estado na transição de rascunho. Gate seguinte exige o recibo da operação no pacote cuja identidade foi aprovada. Testes da fonte, teste do pacote e aceite visual conservam referências próprias. [Bancada de contratos](experiments/README.md) · [Matriz de Skills](SKILLS-MATRIX.md)
2. **Correlacionar uma tentativa de ponta a ponta.** A fila já registra tentativa e perfil encaminhado. A lacuna é ligar essa tentativa à identidade efetiva verificada de forma local, à diferença de uso por evento e ao resultado aprovado. A segurança melhora quando o observador consegue saber se o dado falta ou se veio de uma fonte inadequada. [Estado Lia](LIA-BASELINE.md) · [LR-AGENT-021](https://github.com/BloomRX/Lia-Research/blob/01cf0f0ef4bbfe128e7eabb4378b1e79be995f46/repositories/jcode/REPORT.md)
3. **Revisar uma vez por risco e por versão.** Uma leitura independente focal em regressão, direitos, segurança ou comportamento tem propósito explícito. Várias leituras são candidatas para divergência material ou tarefa cara de reverter, com limite de chamadas e critério de encerramento. Gates determinísticos atendem ao restante. [GStack](GSTACK.md) · [PStack](PSTACK.md)
4. **Tratar conhecimento como material derivado e verificável.** Um recibo de contexto aponta para a revisão exata, inclusive quando o texto se mantém. O Research marca sínteses afetadas pela troca de um pino, inconsistências e falta de transferência com estados diferentes, dentro dos índices existentes. [Wiki e AStack](WIKI-ASTACK.md) · [Bancada de contratos](experiments/README.md)

## 2. Investigações individuais

| Família | Achado material | Uso de maior valor no Lia | Arquivo |
|---|---|---|---|
| GStack | Biblioteca de papéis e gates executáveis, automação de navegador e documentação de avaliações. Evidência de benefício e custo varia por modelo, modo de invocação e tarefa. | No Studio/Forge, validar o artefato liberado e usar revisão adicional por risco. No Research, exigir avaliação ativa com controles antes de expandir uma Skill. | [GStack](GSTACK.md) |
| PStack | Pacote publicado no catálogo do Cursor e adaptações de distribuição por Backnotprop. Parte importante dos corpos das Skills já é idêntica. | No Hub, selecionar instrução por gatilho e versão. Na orquestração, transformar correções recorrentes em teste e consolidar rotinas de diagnóstico. | [PStack](PSTACK.md) |
| Matt Pocock Skills | Catálogo cobre elicitação, projeto de módulos, portões e sequências de implementação e manutenção. A contribuição relevante para o Lia é uma intervenção antes de editar. | Acrescentar ao planejamento existente o caso negativo, o contrato da interface e a primeira fatia vertical observável. Perfil Copilot fora do Lia pode usar a mesma intenção com texto seletivo. | [Skills de Matt](MATT.md) |
| Sandcastle | Separação de runtime, política de isolamento, hooks, autoridade do resultado e sessão. O isolamento por SO e a persistência variam por backend. | Reaproveitar as distinções entre timeout, processo, recibo e resultado no Studio/Alethe. | [Sandcastle](MATT.md) |
| Karpathy LLM Wiki | Proposta de fontes, síntese Markdown mantenível e lint. Um fluxo manual pode aproveitar o layout do Research e a triagem Git já consolidada. | Validar relações, proveniência, contradições e estado de publicação com um lint incremental no Research. | [Karpathy](WIKI-ASTACK.md) |
| AStack | Composição reativa de operações no código, com identificação de fronteiras e questões de propagação de falhas. | Estabelecer contratos de entrada/saída, correlação e commit de versão em operações Forge/Studio. | [AStack](WIKI-ASTACK.md) |

O [inventário dos perfis e radar](RADAR.md) indica o que foi aprofundado, o que ficou em triagem e qual fonte sustenta autoria e relação entre projetos. O [estado Lia](LIA-BASELINE.md) distingue revisões, código, prova anterior e dados da coordenação. A publicação e o aceite dos itens locais têm caminhos próprios.

## 3. Comparação experimental

Os três experimentos usam o mesmo corpus entre os tratamentos de cada experimento. **A modela apenas três etapas identificáveis no fluxo Lia**, sem benchmark contra o código de produção. **B** aplica um controle local de cada vez. **C** combina proveniência, validação de versão e recibo estável. A execução de recuperação criou sete subprocessos próprios e forçou encerramento antes do ack.

| Experimento | A · controle | B · tratamento | C · combinação | Efeito e limite |
|---|---:|---:|---:|---|
| Contexto selecionado em 5 turnos | 2.217 B, 0 erros de referência | 1.252 B, 1 erro | 1.383 B, 0 erros | Digest do texto isolado deixa revisão desatualizada passar. Pino e conteúdo preservam as referências em C. |
| Controles do pacote e da transição | 1/7 falhas | 5/7 falhas | 7/7 falhas | 0 falso positivo nos três controles limpos. Abrangência delimitada pelo corpus. |
| Retomada/completação | 4/7 decisões corretas, 0 registros | 4/7, 10 registros | 7/7, 3 registros | C contou um evento por caso completo, reteve colisão e bloqueou rota ou validação ausente. |

A contraprova usou o leitor real do Hub com os mesmos conteúdos e três políticas de seleção. Retornou 1.684/947/1.047 bytes UTF-8 (A/B/C), com 0/1/0 referências de revisão incorreta. Os valores de bytes JSON da bancada e bytes de membros do leitor têm escopos diferentes. O ensaio diferencia bytes de contexto de custo de tokens e reporta CPU, RSS e duração agregados, além do volume de journal. Qualidade de solução de engenharia, impacto na franquia e hardware Windows permanecem em aberto. [Comandos e resultados](experiments/README.md)

## 4. Proposta de simplificação

| Contrato existente que recebe o delta | Campos ou responsabilidade | O que medir antes de aumentar a superfície |
|---|---|---|
| Alethe · tentativa e evento de uso | `attempt_id`, perfil encaminhado, referência opaca de identidade verificada ou motivo `unknown`, modelo/esforço reportados, `usage_event_id`, método de captura, fontes e separação entre contadores cumulativos e incrementais. | Decompor repetição do mesmo evento, nova chamada e contador cumulativo. Cobrir perda de ack, conflito de ID e mudança de perfil. |
| Studio · sessão, execução e artefato | `run_id`, fase, `artifact_sha`, dependências necessárias, aprovação da versão, gate do pacote e evidência de revisão. Cancelamento e fim de processo são eventos de execução. | Pesquisar regressão só com o build registrado. Reabrir após interrupção, preservar último rascunho e verificar que a evidência de desenvolvimento permanece distinguível. |
| Hub · entrega de contexto e capacidade | `run_id`, região ou arquivo, revisão, digest, método de carregamento, bytes da projeção e descarte da sessão. Aprovação e escopo de uma Skill permanecem no catálogo existente. | Checar mutação na mesma região, renomeação, compactação, atualização de pino e contexto isolado por tarefa e permissão. |
| Research · evidência e síntese | ID estável, fonte fixada, prioridade, `depends_on`, data da evidência, ligação de revisão, estado de publicação e encaminhamento. | Falhar no índice quando houver arquivo órfão, fonte trocada com síntese antiga, resultado sem aceitação ou dependência contraditória sem decisão. |
| Forge · Workflow Engine e gates de produto | Entradas e saídas por operação, `execution_id`, autor da edição, versão do artefato, parâmetros de preview/export e verificação no consumidor. | Reabrir versão empacotada e preservar alteração manual em reexecução. Medir regressão do piloto C2/C3 contra a mesma fixture e configuração de hardware. |

Usar os schemas e camadas de persistência já existentes. Alethe decide admissão e mantém o recibo de execução. Studio representa a sessão, candidato e revisão. Hub fornece escopo de execução e contexto seletivo. Research fornece dados e links estáveis. Forge mantém autoria e QA de assets. Quando houver dois recibos complementares, correlacioná-los pelo ID já usado e manter tipos distintos para admissão, uso, validação e aceite.

## 5. Como consolidar as Skills

- **Orquestração e retomada.** Um único brief com escopo, aceites, evidência precedente, gates, faixa de recurso e destino da prova. O kickoff é seletivo e usa o checkpoint já válido. Um contrato de retorno referencia o resultado. Convenções de um escritor por arquivo e revisão independente por risco permanecem na `lia-agent-orchestration`.
- **Engenharia e aprovação.** Incluir caso negativo e observação de contrato no planejamento existente. Colocar regex de superfície pública, checks de diffs, esquema de recibos e comparação de artefatos em ferramentas determinísticas. Usar as Skills para explicar o gatilho e a resposta a uma falha. Evitar duplicar TDD, revisão, execução, arena e retrospectiva em cada runtime.
- **Memória.** Usar síntese curta com referências ao estado canônico e invalidar projeções por pino. Uma síntese validada é estado derivado do Research. Um journal de execução não vira material de conhecimento sem triagem, escopo e revisão.
- **Perfil de Copilot fora do Lia.** Preferir uma instrução curta com convenções bem verificadas e um pequeno roteiro acionável por tarefa. Separar reprodução de bug, teste comportamental e critérios de integração. Conferir se os mecanismos de Skills e agentes existem no runtime efetivo. Aprovadores, telemetria, credenciais, hooks, automação de publicação e executores permanecem sob a configuração autorizada do perfil. [Matriz detalhada](SKILLS-MATRIX.md) · [Runtimes Matt](MATT.md) · [Distribuições PStack](PSTACK.md)

## 6. Portões de transferência

A [lista por produto](HANDOFF.md) ordena experimentos e mudanças candidatas. Primeiro validar em fixture compacta que cada alteração é compatível com o gate atual e melhora um resultado mensurável. Testar o Windows, pacote e carga real somente quando houver autorização e artefatos acessíveis. Manter revisão humana onde o resultado depende de UI/UX, ativos aprovados ou segurança. No alvo Ryzen 5 5500, 16 GB e RX 580, checks de JSON, hashes, lint, fila e recuperação léxica são candidatos a CPU e devem ser medidos no runner existente. O pico de RAM e o disco tornam relevante limitar fanout, navegar em perfil dedicado e testar o executável sem concorrer com as missões. Contenção do Sandcastle e drivers nos gates visuais exigem testes no alvo. Uma intervenção simples pode ser avaliada sozinha antes da combinação.

## 7. Evidências, esforço e encerramento

- **Estática.** As fichas identificam os commits, evidências de código, evolução de cada upstream e os pontos onde a leitura se limita a texto ou anúncio. A linha do `test-log.tsv` pertence à bancada autoral.
- **Experimento.** Prova N1 local, reexecução com digest canônico idêntico. Os ZIPs de Skills eram sintéticos. A contraprova executou o leitor de contexto do Hub em isolamento. Nenhum provedor, binário de terceiros ou produto completo foi executado.
- **Homologação.** Nenhuma nova. Informações operacionais e o hardware relatados pela coordenação são explicitamente distinguidos da leitura remota.
- **Decisão de adoção.** Pendente com os responsáveis. O pacote é para transferência e avaliação.
- **Orçamento de coleta.** Uma rodada de até 20 minutos por frente upstream, uma leitura de delta Lia, um corpus autoral e uma revisão independente focal. Para cada família, pare após obter pino, licença, mecanismo material e limitação para decidir o encaminhamento. Ampliação do radar restrita a referências tecnicamente vinculadas.
- **Telemetria da pesquisa.** Checagens do Git provider são consultas de metadados e arquivos públicos/autorizados. Tokens de entrada, saída e cache, custo, chamadas do runtime de pesquisa, modelo, esforço, duração total e retrabalho por investigação a partir de telemetria oficial têm valor `not_reported`. Os números de execução da fixture estão no próprio recibo. [Checkpoint](HANDOFF.md) · [Resultados](experiments/results.json)
