# Alethe upstream · auditoria incremental v19 → v24 → bcc53a6

| Campo | Valor |
|---|---|
| ID | `LR-CMP-009` |
| Data | 2026-12-15 |
| A · v19 original | `3268b6d115cb27d58ebf3409de6c49d55f919477`, commit de lançamento em 2026-10-23 |
| Proveniência da cópia Lia | `UPSTREAM.md` registra comparação com `c36c341c34360f970a07fe3e2d2600ca2bba8ed2`, ainda na v19. Entre os dois pinos, o diretório da Skill mudou só no editor. |
| B · v24 e posterior | Lançamento `8b6fd9aceb43e78ee2f43a74f0e637216855caed` em 2026-11-04. `bcc53a604edafdcbf41973e6690af889f85c919a` em 2026-12-13 ainda declara `metadata.version: "24"`. |
| C · Lia atual | Main `0e1a3bf0992f174c2760c33f9c70dcc54dd9a638`, PR #75 aberta no `d3c9753d4e6b0f98eb524801b70e6b72f7c9715e`. Limites de acesso aos builds locais reaproveitados da LR-CMP-008. |
| D · Trabalhos reutilizados | JCode `LR-AGENT-021`, PR #20 em `01cf0f0ef4bbfe128e7eabb4378b1e79be995f46`. `LR-CMP-008`, PR #21 em `1b21131a58a47eb0ce8c7cf0a6fa2b9ad8dacf90`. |
| Licença | MIT · Copyright © 2026 Kauã Miguel no upstream e na cópia Lia. Outros componentes têm direitos próprios. |
| Estado da pesquisa | PARTIALLY_TESTED |
| Resultado de execução | LOCAL_TESTS_PASS · funções contábeis e de retomada isoladas em fixture local |
| Recomendação | **ADAPT** · transferência seletiva para a linhagem incorporada |
| Decisão de adoção | — nenhuma registrada |

[Commit v19][v19] · [Comparação com base da cópia][importdiff] · [Commit v24][v24] · [Pino posterior][post] · [Changelog pinado][changes] · [Proveniência Lia][lia-origin] · [PR #75][queuepr] · [JCode][jcode] · [LR-CMP-008][prior]

## 1. Resposta à coordenação

**O upstream já implementa parte do trabalho proposto.** O pino pós-v24 cobre retomada curta após `NEEDS_CONTEXT`, detecção de sessão substituída em Claude/Agy quando há ID divergente, deltas de custo Claude e tokens Agy, leitura de franquia Agy e ChatGPT Go, adaptadores Copilot/OpenCode e prévia de limpeza. Reaproveitar os mecanismos que correspondem aos contratos Lia. Continuam distintos o recibo idempotente da captura, a identidade efetiva da conta e a recuperação durável da fila. [Changelog][changes] · [Fila Lia][queue]

**Substituir o runner ou editor inteiro perderia proteções locais.** O upstream conserva o pré-check de estimativas no plano. Seu `BudgetTracker.admit` não reserva estimativa de prompt no despacho e `finish` contou valores negativos na fixture. Lia reserva sob lock, valida métricas e registra `exceededLimits`. O trace do editor posterior usa DOM textual, mas ainda atribui `pb.source` diretamente ao link lido. Preservar o filtro HTTP(S) da Lia e seu teste de navegador. [Rastreador posterior][post-budget] · [Rastreador Lia][lia-budget] · [Editor][post-editor] · [Hardening Lia][lia-hardening] · [Prova](probe-results.json)

**Lia Conductor** cabe como possível identidade de distribuição da mesma linhagem. A mudança de nome é uma decisão posterior, independente dos primeiros portes. [Estratégia de migração](MIGRATION.md)

## 2. Matriz A/B/C/D

Depois do commit v24, a sequência de conteúdo é `ab81104` e os merges upstream #21 (adaptadores), #16 (temp Agy Windows), #17 (Haiku read-only), #19 (Go), #18 (modo/BOM) e #15 (retomada e deltas). O commit `bcc53a6` acrescenta citação e documentação. Para portar código, usar o commit implementador e acompanhar a matriz de comportamento, sem inferir paridade pelo inteiro da versão. [Diff v24 → pino posterior][postdiff] · [Commit final][post-commit]

**Reaproveitar** designa mecanismo observado no upstream. **Preservar** designa capacidade Lia que precisa sobreviver ao porte. **Complementar** designa lacuna para componente existente.

| Frente | A · v19 original | B · v24 e posteriores | C · Lia, main/PR #75 | D · JCode e LR-CMP-008, delta |
|---|---|---|---|---|
| Retomada de conversa | CLI com `resume` e estratégia `rescue`. `resume` incompatível com novo `isolate`. | V22 separa ponteiros atuais por sessão. Posterior recomenda resposta breve a `NEEDS_CONTEXT` e detecta sessão substituída em Claude/Agy quando outro ID é observável. | Studio confirma identidade e conserva sessão/etapa; PR #75 reconcilia tentativa, resultado e drenagem de processo. | **Reaproveitar** guard e brief curto. **Complementar** ID ausente, perfil/identidade efetivos, versão da capability e validade da revisão. [Provedores][resume-doc] · [Guard][resume-code] · [Lia][prior] |
| Retomada durável | Artefatos e estado por wave. | Ponteiro por sessão e resultado do CLI. Continuidade da conversa e conclusão de efeito são autoridades distintas. | Fila guarda plano com digest, dependências, tentativas, provas Job/boot, leases e journal reconstruível. Studio restaura primeiro passo pendente. | **Preservar** as autoridades locais. Usar recibos de tentativa, uso e artefato com tipos próprios. Provar perda de ack e preservação de decisões. [Fila][queue] · [JCode][jcode] · [LR-CMP-008][prior] |
| Contabilização | Agrega uso por worker. | V22 `spend` incremental e dedup por mensagem/requisição em transcripts Claude. Posterior desconta custo cumulativo Claude e tokens cumulativos Agy em log da orquestração, orçamento e relatório. Valores brutos ficam registrados e falta de base fica `unconfirmed`. | Reserva antes do start, métricas observadas com cache separado. PR #75 grava perfil encaminhado, tentativa, modelo/esforço e janelas antes/depois. | **Reaproveitar** normalização por fonte, conservar valores brutos. **Complementar** identidade por perfil/sessão/tentativa/evento e dedup de captura/replay. Dedup no cache do transcript cobre outro escopo. [Runner][resume-code] · [Relatório][post-report] · [Spending][post-spend] · [JCode][jcode] |
| Orçamento e franquia | Limites de starts, parede e métricas reportadas. Leitura Codex/Claude. | V20 freestyle, v21 `price-above` e `spent-above`, v22 modo passivo, estimativa de tabela e cenários, v23 consentimento e leitura Agy. O pino posterior traz a janela mensal do ChatGPT Go e busca de leitura nos 20 rollouts recentes. | Fila tem `heavy.lock`, CPU/RAM/disco, deferimento e exclusividade condicional. Parser de janela `WINDOWS` contempla 5h/semana. Studio já verifica identidade autenticada localmente. | **Reaproveitar** parsers e janela mensal, separando leitura vencida, franquia bloqueada e desconhecida. **Preservar** reserva Lia e política de conta. [Changelog][changes] · [Codex][post-codex] · [Fila][queue-code] |
| Antigravity | Worker nativo, sem leitura v23 por família de modelo. | V23 parser e consulta `/usage` para janelas geral, Argon e terceiro. V24 preserva slash expansion em plan mode e reporta negações. Posterior tolera diretório temporário ocupado no Windows e usa worktree verificada quando necessária. | Agy existe no runner, sem a mesma cobertura de leitura por família no código incorporado. | **Reaproveitar** leitura, parser e compatibilidade Windows. Validar versão instalada, família e conta antes de usar para autorizar execução. [Parser][post-agy] · [Probe][post-probe] · [CLI][post-cli] |
| Copilot e adapters | Provedor custom com args, sem contrato nativo atual de Copilot/OpenCode. | Posterior oferece invocação, negações, resultado, tentativa de resume, `premiumRequests` Copilot e tokens/custo OpenCode. Adaptador id, `promptFlag`, `denyArgs` e model/effort com validação. | A camada de fila tem perfil nativo Codex; Studio consolida seus próprios adaptadores. Copilot externo segue configuração própria. | **Reaproveitar** parsers e capacidades. **Complementar** perfil real e termos/limites do CLI. `premiumRequests` é unidade própria e não comprova saldo. [CLI][post-cli] · [Métricas][post-metrics] · [Testes do autor][test-security] |
| Segurança, stop e ambiente | Controles do runner e sandbox por CLI existentes. | V24 separa confiança persistida de plano, restringe cwd/taskFile, valida argumentos depois de expandir, evita escapes em worktree/seed, limita env, valida help e verifica identidade do PID. Pós-v24 preserva configuração Git de sistema por compatibilidade Windows e mantém supressão de hooks/fsmonitor. | Guardas Lia em execução e gates, perfil isolado, Job Objects, patches de orçamento e editor. | **Reaproveitar** guardas defensivas e contratos, **preservar** autoridade do operador e **complementar** allowlist de ambiente por papel. [Trust][post-trust] · [Git/worktree][post-git] · [Git de sistema][gitfix] · [Ambiente][post-env] · [PID][post-pid] |
| Isolamento e revisão | Worktree para escrita isolada; leitura depende do provedor. | V24 recusa Kimi/custom read-only. Posterior permite Agy/Kimi/OpenCode/Copilot/custom explícitos com worktree verificada, e Claude writer pode usar shell sob regras. Guarda checkout/submódulos e atesta escopo observado após a wave. | Fila, Studio e Hub supervisionam processo e workspace. Job, `heavy.lock` e worktree têm funções diferentes. | **Reaproveitar** `readOnlyViolation`, `touchedFiles` e `checkoutGuard`. **Preservar** política de contenção e tratar `changed`/`unverified` como revisão antes do aceite. [Plano][post-plan] · [Guard][post-guard] · [Wave][post-wave] |
| Limpeza | Sem `clean` dessa versão. | V24 preview por idade, 14 dias por padrão, conserva sessão em curso, waves não finalizadas e worktree aberta ou não verificável. Revalida antes de `--yes`. | Retenção Lia exige prova por item, alcançabilidade remota, Git LFS, consumidores e trabalho exclusivo. | **Reaproveitar** classificação, mantendo só prévia inicialmente. **Complementar** prova de recuperação e de bytes físicos, sem generalizar para `node_modules`, `dist` ou duplicatas. [Limpeza][post-clean] · [Política Hub][retention] |
| Contexto, Skills e revisão | Brief, resposta curta e relatório offline. | V22 fast-path do hook e leitura incremental. V23 dois estágios de revisão. Posterior corrige BOM/interpreter, reforça delegação por `goal max` e instrui continuidade curta. | Hub lê seletivamente, Studio persiste checkpoints e Arena mede evidência. `lia-agent-orchestration` pede capacidade proporcional e revisão por risco. | **Reaproveitar** throttling e continuidade. **Preservar** default seletivo e consentimento. **Complementar** recibo de versão/conteúdo, prova de abertura, diagnóstico de prefixo/cache baseado em dados reportados e revisão marginal. [Hook][post-hook] · [Spending][post-spend] · [Briefs][briefs] · [LR-CMP-008][prior] |

## 3. Conflitos e limites materiais

- **Retomada e cálculo.** `lost_resume` só reclassifica Claude/Agy de sucesso para `session_not_found` quando um ID divergente e não vazio é observável. ID ausente e outros providers ficam sem essa confirmação. Provedores que passaram a exigir worktree no modo de leitura não podem combinar a regra com `resume`. O incremental procura total anterior por provedor/sessão na mesma orquestração, mantém o valor bruto se base/fonte faltarem ou se o contador recuar e marca `unconfirmed`. Para Agy, a métrica ajustada entregue ao orçamento é um total de tokens; o outcome conserva o detalhamento bruto. A deduplicação por ID idempotente na captura continua uma lacuna separada. [Guard/settle][resume-settle] · [Plano][post-plan] · [Cálculo][resume-code]
- **Franquia.** Perfil encaminhado, titular autenticado, atividade simultânea e mudança da janela são fatos distintos. O parser do último rollout não atesta a conta. O guard explícito bloqueia pelo estado conhecido da janela; consentimento passivo, falha de leitura e modo explícito têm regras diferentes. A sonda Claude inicia CLI e pode consumir cota. Zero tokens em `agy /usage` é relato do mantenedor. Nenhuma sonda foi usada aqui. [Codex][post-codex] · [Guard e sondas][post-probe] · [Política][changes]
- **Isolamento e confiança.** `checkoutGuard` compara o escopo observado, inclusive submódulos, depois da execução e é registrado à parte do status da wave. Worktree, denylist e flags de CLI não formam sozinhas uma sandbox, e Windows Job supervisiona a árvore de processos. O filtro de env é heurístico por nome/prefixo mais allowlist. A autoridade de aceitar ação e artefato permanece do lado do Lia. [Checkout guard][post-guard] · [Wave][post-wave] · [Env][post-env]
- **Editor.** O trace evitou interpolação de rótulos em HTML no upstream. Lia ainda protege URI de fonte e já tem teste Chromium. HTML offline embute plano/YAML, preços e quota cacheada, logo tem escopo operacional. Round-trip dos presets deve preservar semântica, sem exigir preservação textual de YAML e comentários quando o editor normaliza o schema. [Editor][post-editor] · [Hardening Lia][lia-hardening]
- **Contexto e custo.** O mantenedor relata Claude Sonnet esforço baixo, 2–3 pares por tarefa sintética, 28–48% menos custo do worker em tarefas curtas e 12% na maior. O limiar de ~20 mil caracteres é observação daquele desenho. Nem esse recorte nem o `spend` demonstram que todo retry melhora tokens ou que carga automática de hooks tem ganho líquido no Lia. [Método e limites][briefs]

## 4. Prova focada e CI

A bancada verifica os SHA-256 de quatro runners e executa somente declarações contábeis e de classificação selecionadas via AST. Duas execuções locais produziram JSON idêntico. Sem inicialização de módulo, hook, subprocesso, conta ou provedor, com dados sintéticos e relógio fixo. SHA-256 do script `5cfa2b15be1d6a5e4af7df7f849ac49bb57215b8db3746f4117c3912c2bf1192`. SHA-256 do JSON `c13754167b6847c3598087481c3923144a26818d4ba03794a2ccbbb3dba82812`. [Script](probe_accounting.py) · [Resultados](probe-results.json)

| Caso | Resultado reproduzido |
|---|---|
| Admissão direta, teto estimado 7, duas tentativas de 4 | A, B-v24 e B-posterior admitem duas no método isolado e não expõem argumento de estimativa em `admit`. Lia admite uma e registra 4. O pré-check no plano upstream continua válido. |
| Métrica negativa sintética | A, B-v24 e B-posterior contabilizam negativos de custo e total de tokens na interface da classe. Lia os mantém desconhecidos. A fixture não é prova de métrica gerada pelo CLI. |
| Retomada posterior e delta de relatório | Divergência Claude/Agy detectada. ID Claude ausente e Copilot divergente sem detecção. Claude custo 3 → 5 vira 2, com tokens do worker iguais aos reportados. Agy 40 → 57 vira 17. Queda, base ausente e métrica Copilot ficam `unconfirmed`. |

Obter os runners nos permalinks [A][v19-run], [B-lançamento][v24-run], [B-posterior][post-run] e [C][lia-run] e salvá-los sem executar. Com Python 3.12:

```sh
python3 comparisons/alethe-upstream/probe_accounting.py v19.py v24.py post.py lia.py
```

O [CI v19][ci19] falhou em Windows 3.9/3.13 e macOS. O [CI do commit v24][ci24] falhou nos dois jobs Windows na suíte unittest, com Ubuntu/macOS verdes. O [CI posterior][cipost] passou os seis jobs, inclusive Windows. Esses resultados são do autor com fixtures. O [CI PR #75][queueci] já observado inclui DevFlow; as 173 funções de teste da fila e o relato de sucesso são evidências distintas no [baseline Lia][prior]. Nenhuma homologação do Windows alvo, provedor real, conta ou build foi executada nesta auditoria. Tokens, esforço, duração de workloads externos e retrabalho `not_reported`. Foram 0 chamadas a provedores na microprova.

## 5. Atribuição e encerramento

A licença completa nos três pinos upstream e em Lia main tem o mesmo SHA-256 `fa909bb135a17371ebdeaf8260732c87a9e755a0b2c8974386478d9b368144e5`. Lia mantém `LICENSE` e `UPSTREAM.md`. O pino posterior acrescenta `CITATION.cff` com autor e versão. Marcas, logos, fontes, assets e dependências ou termos dos CLIs precisam de verificação separada. As duas pesquisas anteriores foram usadas por pino. [MIT original][license] · [Citação][citation] · [Proveniência Lia][lia-origin] · [LR-LIC-003](../../projects/lia-agent-hub/skills/AIRI-AND-ALETHE-PROVENANCE.md)

[v19]: https://github.com/Kc1t/alethe-orchestrate-skill/commit/3268b6d115cb27d58ebf3409de6c49d55f919477
[v24]: https://github.com/Kc1t/alethe-orchestrate-skill/commit/8b6fd9aceb43e78ee2f43a74f0e637216855caed
[post]: https://github.com/Kc1t/alethe-orchestrate-skill/tree/bcc53a604edafdcbf41973e6690af889f85c919a
[postdiff]: https://github.com/Kc1t/alethe-orchestrate-skill/compare/8b6fd9aceb43e78ee2f43a74f0e637216855caed...bcc53a604edafdcbf41973e6690af889f85c919a
[post-commit]: https://github.com/Kc1t/alethe-orchestrate-skill/commit/bcc53a604edafdcbf41973e6690af889f85c919a
[changes]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/CHANGELOG.md
[importdiff]: https://github.com/Kc1t/alethe-orchestrate-skill/compare/3268b6d115cb27d58ebf3409de6c49d55f919477...c36c341c34360f970a07fe3e2d2600ca2bba8ed2
[license]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/LICENSE
[citation]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/CITATION.cff
[lia-origin]: https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/.agents/skills/alethe/UPSTREAM.md
[lia-hardening]: https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/docs/architecture/ALETHE-HARDENING-2026-10-28.md
[lia-budget]: https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/.agents/skills/alethe/scripts/orchestrate.py#L3286-L3345
[queuepr]: https://github.com/BloomRX/Lia-Project/pull/75
[queue]: https://github.com/BloomRX/Lia-Project/blob/d3c9753d4e6b0f98eb524801b70e6b72f7c9715e/tools/alethe-queue/README.md
[queue-code]: https://github.com/BloomRX/Lia-Project/blob/d3c9753d4e6b0f98eb524801b70e6b72f7c9715e/tools/alethe-queue/queue.py#L33-L36
[queueci]: https://github.com/BloomRX/Lia-Project/actions/runs/49537035187
[jcode]: https://github.com/BloomRX/Lia-Research/blob/01cf0f0ef4bbfe128e7eabb4378b1e79be995f46/repositories/jcode/REPORT.md
[prior]: https://github.com/BloomRX/Lia-Research/blob/1b21131a58a47eb0ce8c7cf0a6fa2b9ad8dacf90/cross-project/agents/multiagent-engineering/LIA-BASELINE.md
[retention]: https://github.com/BloomRX/Lia-AgentHub/blob/c2676a94f06ab91e66135233f892f613389c45a6/AGENTS.md#git-como-fonte-de-verdade-e-retenção-mínima
[v19-run]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/3268b6d115cb27d58ebf3409de6c49d55f919477/skills/alethe/scripts/orchestrate.py
[v24-run]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/8b6fd9aceb43e78ee2f43a74f0e637216855caed/skills/alethe/scripts/orchestrate.py
[post-run]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py
[lia-run]: https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/.agents/skills/alethe/scripts/orchestrate.py
[post-budget]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L4135-L4247
[post-editor]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/assets/editor.html#L2066-L2115
[resume-doc]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/references/providers.md#L142-L171
[resume-code]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L4252-L4302
[resume-settle]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L4457-L4476
[post-report]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L6363-L6401
[post-codex]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L1227-L1288
[post-agy]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L1192-L1225
[post-probe]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L1479-L1544
[post-cli]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L3070-L3169
[post-metrics]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L3632-L3697
[test-security]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/tests/test_security.py#L211-L294
[post-trust]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L1968-L1994
[post-git]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L2684-L2839
[gitfix]: https://github.com/Kc1t/alethe-orchestrate-skill/commit/ab8110457d0126737f1a0dea2c312bb4f024c50f
[post-env]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L3174-L3183
[post-pid]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L3329-L3380
[post-plan]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L2456-L2524
[post-guard]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L3832-L3898
[post-wave]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L5956-L5992
[post-clean]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L4799-L4896
[post-spend]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/orchestrate.py#L5020-L5089
[post-hook]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/scripts/hook.py
[briefs]: https://github.com/Kc1t/alethe-orchestrate-skill/blob/bcc53a604edafdcbf41973e6690af889f85c919a/skills/alethe/references/briefs.md#L45-L69
[ci19]: https://github.com/Kc1t/alethe-orchestrate-skill/actions/runs/39971656927
[ci24]: https://github.com/Kc1t/alethe-orchestrate-skill/actions/runs/41899384040
[cipost]: https://github.com/Kc1t/alethe-orchestrate-skill/actions/runs/49137695220
