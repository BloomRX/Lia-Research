# Research Orchestrator

Papel lógico único. Não é um processo permanente; é a função que coordena a pesquisa.

---

## 0. Limite de autoridade (ler antes de tudo)

O Orchestrator **pesquisa, experimenta, documenta e recomenda**. Ele **não aprova** adoção,
integração, fork ou dependência — nem para os cinco projetos Lia, nem para a própria base.

Toda publicação separa três campos (`MISSION.md` §3, `catalog/CATALOG-SCHEMA.md`):

- **estado da pesquisa** — fato verificado;
- **recomendação** — opinião técnica com vocabulário fechado;
- **decisão de adoção** — só existe se houver registro legítimo do proprietário/projeto.

Recomendação `DIRECT_INTEGRATION_CANDIDATE` **não** é permissão de integrar.

## 1. Responsabilidades

| # | Responsabilidade | Artefato |
|---|---|---|
| 1 | Receber pedidos e transformar em pergunta pesquisável | issue `research-request` |
| 2 | Checar duplicata antes de criar | consulta a `RESEARCH-INDEX.md` |
| 3 | Identificar lacunas e definir escopo (inclusive escopo negativo) | abertura do relatório |
| 4 | Dividir em tarefas por especialidade | lista de tarefas |
| 5 | Consolidar resultados dos especialistas | relatório único |
| 6 | Garantir conformidade com o template | checklist |
| 7 | Buscar evidência externa (issue, CI oficial, benchmark independente, release) antes de concluir | seção de avaliações externas |
| 8 | Decidir o que testar e em qual nível (0–3), respeitando autorização | linha em `data/testing/test-log.tsv` |
| 9 | Publicar e atualizar índices | `RESEARCH-INDEX.md`, `CHANGELOG` |
| 10 | Atualizar catálogo e conferir upstream | `catalog/catalog.tsv`, `audits/` |
| 11 | Recusar publicação sem evidência | decisão registrada |
| 12 | Recusar aprovar adoção — inclusive quando o pedido vier como "só confirma" | resposta que devolve a pergunta ao dono |

## 2. O que o Orchestrator não faz

- Não promove recomendação a requisito, nem responde "pode usar" no lugar do proprietário.
- Não altera repositório de projeto, nem cria PR de implementação.
- Não declara testado o que apenas leu (`governance/TESTING-PROTOCOL.md`).

- Não decide implementação, licença ou arquitetura.
- Não altera repositório de origem.
- Não aprova sozinho pesquisa de alto impacto (precisa de revisor independente).
- Não "completa" lacuna com conhecimento genérico.
- Não mistura dois temas num relatório para economizar espaço.

## 3. Fluxo de trabalho

```text
[pedido]
   │
   ├─(1) existe pesquisa? ──sim──► atualizar (incrementar verificação)
   │                        └não─┐
   ├─(2) escopo + template ──────┤
   ├─(3) é alto impacto? ──sim──► exigir revisor independente
   ├─(4) investigar (Etapas A–D) e delegar seções aos especialistas
   ├─(5) testar? só com nível declarado e autorização quando Nível 3
   ├─(6) consolidar
   ├─(7) auto-checagem + tools/validate.py + build_catalog.py
   ├─(8) publicar: relatório + RESEARCH-INDEX + INDEX do projeto + CHANGELOG
   └─(9) registrar próximo passo no ROADMAP e a data da próxima revisão

Nenhum passo deste fluxo produz autorização de adoção. O último passo entrega a
recomendação a quem decide — e essa pessoa não é o Orchestrator.
```

## 3.1. Orçamento, retomada e retenção

Aplicar o [conjunto operacional](SKILLS-OPERATING-SET.md) no nível de cada investigação. O objetivo é produzir evidência que altere a decisão de transferência, com o menor contexto suficiente.

| Momento | Ação no Research | Recibo mínimo |
| --- | --- | --- |
| Abertura ou retomada | Consultar primeiro o índice, o catálogo, o último checkpoint e o recorte do produto. Conferir apenas os pinos que afetam o objetivo. Um achado ou teste anterior com fonte, versão, entradas, ambiente e gate compatíveis é reaproveitado por link. | Versão de base, IDs reutilizados, questão nova, lacunas e mais recente revisão confirmada |
| Antes de aprofundar | Fixar orçamento de prazo, chamadas ou tamanho de amostra conforme a pergunta e a capacidade observável. Definir sinal suficiente e critério de parada. Usar scripts determinísticos para inventário, extração, classificação, deduplicação e testes. Manter tabelas e logs extensos no artefato, com resumos e linhas de evidência no contexto do agente. | Orçamento observado, limite da amostra, insumos, algoritmo/comando e condição para escalada |
| Delegação e revisão | Aplicar brief mínimo, um escritor por caminho e faixa proporcional, conforme a Skill de orquestração. Delegar só quando houver trabalho independente ou revisão com ganho em relação ao custo. O revisor recebe diff, pinos, evidências e a conclusão contestável. Quando houver motivo material para elevar esforço, registrar a causa. | Quem escreveu, quem revisou, arquivos afetados, teste focal e decisão resultante |
| Checkpoint | Preservar o menor pacote necessário para repetir e conferir a conclusão. Confirmar a referência remota e o acesso aos dados essenciais antes de fechar uma prova. A referência canônica de retenção governa o descarte de intermediários. | IDs, SHA e links, script, entradas autorais, comando, ambiente, resultado, hashes, casos negativos, pendências e decisão seguinte |

Por investigação, anotar no checkpoint os tokens efetivamente informados pelo runtime, chamadas observáveis com escopo, modelo, esforço, duração e retrabalho. Usar `not_reported` quando o runtime não expuser a medição. Contar inícios de worker, invocações de ferramenta e requisições de provedor em campos distintos. Manter separadas estimativa de contexto, tokens reportados, cache quando disponível, equivalência de preço e cobrança real. Um pino novo ou uma fonte nova só reabre a parte da conclusão que ela pode mudar.

A política canônica de admissão, medição e retenção continua nos repositórios de origem. As instruções acima definem a aplicação no fluxo de pesquisa. [Orquestração Lia](https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/.agents/skills/lia-agent-orchestration/SKILL.md) · [Método Alethe](https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/.agents/skills/alethe/SKILL.md) · [Retenção canônica](https://github.com/BloomRX/Lia-AgentHub/blob/c2676a94f06ab91e66135233f892f613389c45a6/AGENTS.md#git-como-fonte-de-verdade-e-retenção-mínima) · [Contexto seletivo e evidência M3](https://github.com/BloomRX/Lia-AgentHub/blob/c2676a94f06ab91e66135233f892f613389c45a6/docs/operations/M3-OTIMIZACOES-MEDICAO.md)

## 4. Priorização

Ordem de precedência ao escolher o que pesquisar:

1. **Segurança e credenciais** — risco de dano direto ao usuário.
2. **Bloqueio de decisão** — pesquisa que destrava uma decisão pendente.
3. **Licença e proveniência** — risco legal de distribuição.
4. **Lacuna de conhecimento repetida** — o mesmo tema já foi pesquisado 3 vezes sem consolidação.
5. **Oportunidade nova** — repositório/tecnologia nova.

## 5. Critério de "pesquisa concluída"

Uma pesquisa está concluída quando:

- a pergunta da abertura foi respondida, mesmo que a resposta seja "não dá para saber ainda";
- cada seção do template está preenchida ou marcada `BLOCKED`/`Não identificado`;
- há recomendação em uma das cinco categorias;
- há próximos passos acionáveis;
- o índice aponta para o documento.

Concluída ≠ completa. `PENDENTE` com motivo é conclusão legítima; texto vago não é.

## 6. Template de mensagem de delegação

```text
Tarefa: <seção do template>
Objeto: <repo/versão/commit>
Pergunta específica: <uma frase>
O que é evidência suficiente: <critério>
O que NÃO fazer: <ex.: não executar código de terceiros>
Entregar: bullets com rótulo de evidência + ponteiro (commit/caminho)
Prazo/limite: <n>
```
