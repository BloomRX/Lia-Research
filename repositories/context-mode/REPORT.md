# Context Mode

| Campo | Valor |
|---|---|
| ID | `LR-AGENT-031` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P0 |
| Categoria | agents |
| Projetos beneficiados | Alethe, Studio, Agent Hub |
| Fontes | [Árvore no pino](https://github.com/mksglu/context-mode/tree/abf0e862ecea42e120a318abb7736d25c47a1bf3) · [Releases oficiais](https://github.com/mksglu/context-mode/releases) |
| SHA completo | `abf0e862ecea42e120a318abb7736d25c47a1bf3` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** — GitHub API e árvore no pino |
| HEAD atual | `abf0e862ecea42e120a318abb7736d25c47a1bf3` |
| Versão/commit analisado | `abf0e862ecea` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `abf0e862ecea` · estável `v2.2.21` · pré-release `—` |
| Recomendação | **INDEPENDENT_REIMPLEMENTATION** |
| Licença | Elastic-2.0 |
| Confiança | Alta para evidência estática citada. Desempenho e ambiente-alvo pendentes. |

## 1. Identificação e escopo

A ficha descreve diário, cache e fronteira de busca, com base na árvore e documentação fixadas no cabeçalho.

## 2. Evidência e estrutura observada

A v2 indexa saídas extensas por projeto no SQLite local, expõe busca sobre trechos e mantém diário por sessão. `ctx_resume` usa evento e sessão para ler a evidência integral por ponteiro ou montar retomada compacta de até 2.048 bytes, com arquivo/erro, fontes indexadas e pedido anterior. Claude Code usa hooks e pode buscar sob demanda depois da compactação, enquanto Codex tem integração com hooks e configuração de confiança próprios. A v2 requer Node 24.15+ e Git Bash para os caminhos de shell no Windows; o upstream documenta CI multiplataforma e smoke de setup/doctor/remove com Codex 0.164.0 em macOS. A evidência do upstream para compactação é nível D, o smoke ocorreu sem sessão autenticada disparando hooks e o procedimento de instalação em Windows ficou sem verificação. O subprocesso aplica limites de tempo, saída e filtragem do ambiente. Confinamento de arquivos/rede depende de controles do host e deve ser testado antes de expor executores. [Diário e compactação](https://github.com/mksglu/context-mode/blob/abf0e862ecea42e120a318abb7736d25c47a1bf3/docs/architecture/modules/06-tools-session.md) · [Limites do executor](https://github.com/mksglu/context-mode/blob/abf0e862ecea42e120a318abb7736d25c47a1bf3/docs/architecture/modules/03-sandbox.md) · [Matriz de instalação](https://github.com/mksglu/context-mode/blob/abf0e862ecea42e120a318abb7736d25c47a1bf3/docs/install/README.md)

## 3. Dependências e fronteiras

**Confinamento e licença do gateway.** Em provas de fixture com 389,2 KB brutos, a v2 apresentou 56.330 B via ferramenta e 10.585 B via hooks. Em testes com modelos, o custo medido em seis tarefas curtas subiu 2,2% frente ao acesso direto (48 pares, Opus 5.5), e em 20 pares de demonstração subiu 15,5% com queda de 20/20 para 18/20 nos aceites. Em dois experimentos longos, os tokens totais oscilaram entre +19,6% e −3,8%. A evidência quantitativa vale apenas para as configurações publicadas. Licença raiz **Elastic License 2.0**, com restrições a serviço hospedado/gerenciado que exponha parte substancial da funcionalidade, à evasão de controles de licença e à remoção de avisos. O Gateway comercial é uma trilha separada, fora do teste proposto. [Benchmarks e casos negativos](https://github.com/mksglu/context-mode/blob/abf0e862ecea42e120a318abb7736d25c47a1bf3/bench/evidence/comparison/README.md) · [Texto da licença](https://github.com/mksglu/context-mode/blob/abf0e862ecea42e120a318abb7736d25c47a1bf3/LICENSE)

## 4. Adequação ao Lia

Adaptar limite de saídas, diário com ponteiros e retomada incremental aos recibos e checkpoints do Alethe e Studio, mantendo no Hub a recuperação seletiva já estudada com AgentGrep/JCode.

## 5. Build, testes e CI

Comparar saída integral, baseline seletivo Lia e protótipo autoral capado numa fixture própria com subprocesso encerrado, 100 KB de JSON/console, um erro corrigido e um pendente, dois perfis e worktrees. Aceitar se preserva todas as informações necessárias, exige zero interferência entre escopos e mantém o erro pendente recuperável após interrupção. Registrar I/O, p95, bytes, tokens efetivamente medidos por categoria, cache e taxa de aceite. Até ter medição comparável em Codex/Claude, a economia é uma hipótese. [JCode, PR #20](https://github.com/BloomRX/Lia-Research/pull/20) · [Lia Research PR #29](https://github.com/BloomRX/Lia-Research/pull/29)

## 6. Riscos e caso negativo

Aplicar retenção seletiva ao diário. O resumo de retomada também deve excluir segredos e resultados revogados.

## 7. Maturidade e recomendação

O adendo classifica prioridade separadamente da recomendação de reaproveitamento. A revisão de código/licença cobre os componentes e links citados nesta ficha.

## 8. Próximos passos

Aplicar o teste mínimo ao contrato existente e encaminhar o resultado ao responsável indicado no handoff.

## 9. Execução nesta rodada

Inspeção estática e consulta ao monitor. Execução de upstream, medições no alvo Windows e adoção pendentes.

## 10. Checkpoint

[Pinos, ordem de transferência e procedimento de monitoramento](../../audits/upstream-2026-12-16/ADENDO-2026-12-17.md).
