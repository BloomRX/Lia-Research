# Claude Code Best Practice

| Campo | Valor |
|---|---|
| ID | `LR-AGENT-032` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P2 |
| Categoria | agents |
| Projetos beneficiados | Alethe, Studio, Agent Hub, Research |
| Fontes | [Árvore no pino](https://github.com/shanraisshan/claude-code-best-practice/tree/cee187ab7d46154f86f301749adfafbfdb5cc6c4) · [Releases oficiais](https://github.com/shanraisshan/claude-code-best-practice/releases) |
| SHA completo | `cee187ab7d46154f86f301749adfafbfdb5cc6c4` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** — GitHub API e árvore no pino |
| HEAD atual | `cee187ab7d46154f86f301749adfafbfdb5cc6c4` |
| Versão/commit analisado | `cee187ab7d46` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `cee187ab7d46` · estável `—` · pré-release `—` |
| Recomendação | **REFERENCE_ONLY** |
| Licença | MIT |
| Confiança | Alta para evidência estática citada. Desempenho e ambiente-alvo pendentes. |

## 1. Identificação e escopo

A ficha descreve comportamentos descritos para Claude, com base na árvore e documentação fixadas no cabeçalho.

## 2. Evidência e estrutura observada

No pino `cee187ab7d46154f86f301749adfafbfdb5cc6c4`, trata-se de material comunitário MIT com relatórios, exemplos e configurações para Claude Code. A técnica com melhor potencial é auditar descoberta de Skills por módulo em monorepos. O autor distingue a descoberta de `.claude/skills` ao trabalhar em caminhos aninhados, as instruções ancestrais de `CLAUDE.md` e o carregamento do corpo da Skill por invocação.

## 3. Dependências e fronteiras

**Proveniência e licença.** A semântica de escopos e precedência de configurações/permissões precisa ser confrontada com a versão efetivamente usada e os controles oficiais do runtime. O conteúdo é evidência documental, sem economia de tokens medida aqui. Exemplos que referenciam serviços, material de terceiros e executáveis requerem licença e inspeção próprias; o MIT do catálogo não altera os termos do Claude Code. [Licença](https://github.com/shanraisshan/claude-code-best-practice/blob/cee187ab7d46154f86f301749adfafbfdb5cc6c4/LICENSE) · [Skills em monorepos](https://github.com/shanraisshan/claude-code-best-practice/blob/cee187ab7d46154f86f301749adfafbfdb5cc6c4/reports/claude-skills-for-larger-mono-repos.md) · [Escopos e precedência](https://github.com/shanraisshan/claude-code-best-practice/blob/cee187ab7d46154f86f301749adfafbfdb5cc6c4/reports/claude-global-vs-project-settings.md)

## 4. Adequação ao Lia

Alethe/Studio/Hub conservam as Skills canônicas de orquestração, retenção e contexto seletivo.

## 5. Build, testes e CI

Adicionar à auditoria de compatibilidade um contrato de visibilidade por caminho: três tarefas equivalentes na raiz, em dois módulos com Skills aninhadas, e após retomada; observar nomes/descrições expostas, corpos realmente carregados, regras de mesmo nome e execução efetiva de permissões no sandbox. Controlar versão, modelo, esforço e orçamento; medir separadamente bytes e tokens reportados pelo runtime. Claude Code é a referência desta documentação. Codex, Copilot e outras superfícies requerem o mesmo teste em seus próprios adaptadores antes de prometer extensão. A leitura do material funciona independentemente de GPU; executar a bancada depende de runtime autorizado e suspensão de credenciais externas para fixtures. Descartar importação em bloco de diretórios `.claude`, hooks, skills e configurações globais; incorporar ao processo apenas melhorias verificadas.

## 6. Riscos e caso negativo

Conferir antes/depois quais Skill names ficaram visíveis por caminho usando a mesma versão fixada de cada runtime.

## 7. Maturidade e recomendação

O adendo classifica prioridade separadamente da recomendação de reaproveitamento. A revisão de código/licença cobre os componentes e links citados nesta ficha.

## 8. Próximos passos

Aplicar o teste mínimo ao contrato existente e encaminhar o resultado ao responsável indicado no handoff.

## 9. Execução nesta rodada

Inspeção estática e consulta ao monitor. Execução de upstream, medições no alvo Windows e adoção pendentes.

## 10. Checkpoint

[Pinos, ordem de transferência e procedimento de monitoramento](../../audits/upstream-2026-12-16/ADENDO-2026-12-17.md).
