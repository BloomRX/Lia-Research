# 1. Escopo e autoridade

> **Limite de autoridade.** Pesquisa recomenda; não aprova adoção. Vocabulário fechado,
> estados e resultado de execução: `catalog/CATALOG-SCHEMA.md`. Protocolo de
> investigação: `governance/INVESTIGATION-PROTOCOL.md`; de teste:
> `governance/TESTING-PROTOCOL.md`.


Este documento define quem pode fazer o quê no Lia-Research. Ele deriva da ordem de
serviço de 2026-11-17 e não pode ser ampliado por conveniência de uma sessão.

| Papel | Pode | Não pode |
|---|---|---|
| Research Orchestrator (agente) | pesquisar, redigir, publicar relatório, atualizar índices, abrir issue | autorizar implementação, mudar licença, alterar projetos de origem |
| Especialista (subagente temporário) | produzir seção técnica para o Orchestrator | publicar sozinho, aprovar o próprio trabalho |
| Revisor independente | aprovar/rejeitar pesquisa de alto impacto | editar o relatório que revisa |
| Responsável de projeto (humano) | decidir implementação, decidir licença, aprovar riscos | reescrever evidência (pode contestar com evidência nova) |
| Proprietário BloomRX (humano) | tudo, inclusive criar/arquivar decisões | — |

**Regra de separação:** quem pesquisa não decide implementação; quem decide
implementação não reescreve evidência.

# 2. O que conta como "publicado"

Um documento só está publicado quando, na mesma alteração:

1. existe no caminho definido pelo template aplicável;
2. tem cabeçalho de identificação completo (§4);
3. está referenciado em `RESEARCH-INDEX.md`;
4. está referenciado no `INDEX.md` do projeto beneficiado;
5. tem entrada em `RESEARCH-CHANGELOG.md`;
6. passou pelo `tools/validate.py` sem erro.

Item ausente = documento não publicado, mesmo que o arquivo exista. Esta regra
existe porque a falha dominante do ecossistema Lia em 2026-11 era exatamente essa:
**pesquisa existindo em branch de sessão, invisível para todo mundo**.

# 3. Estados de um documento

| Estado | Definição | Ação esperada |
|---|---|---|
| `CURRENT` | válido, evidência atual | revisar na data planejada |
| `HISTORICAL` | não é a melhor fonte, mas explica decisões passadas | manter, nunca apagar |
| `SUPERSEDED` | existe substituto mais novo | cabeçalho aponta para o substituto |
| `INCOMPLETE` | pesquisa interrompida | declarar o que falta |
| `UNVERIFIED` | conteúdo coletado sem validação suficiente | não citar como fato |
| `CONFLICTING` | conclusões contraditórias entre documentos | registrar o conflito, não escolher por conta própria |
| `NOT-RECOVERED` | referência localizada, conteúdo inacessível | registrar onde se procurou |

`NOT-RECOVERED` não autoriza inventar o conteúdo. `HISTORICAL` não autoriza
apagar. `SUPERSEDED` não autoriza remover o arquivo.

# 4. Cabeçalho obrigatório (frontmatter em tabela)

Todo relatório começa com esta tabela, sem exceção:

```markdown
| Campo | Valor |
|---|---|
| ID | LR-XXX-000 |
| Título | ... |
| Categoria | agents \| mcp \| voice \| models \| ui \| security \| forge \| studio \| hardware \| licensing |
| Projetos beneficiados | Lia-Project, Lia Forge, ... |
| Fontes | repo/branch/caminho@commit |
| Versão/commit analisado | sha ou tag |
| Data da pesquisa | AAAA-MM-DD |
| Última verificação | AAAA-MM-DD |
| Próxima revisão | AAAA-MM-DD |
| Responsável | Research Orchestrator / especialista |
| Status | CURRENT \| HISTORICAL \| ... |
| Recomendação | ADOTAR \| ADAPTAR \| REFERÊNCIA \| REJEITAR \| PENDENTE |
| Licença do objeto pesquisado | SPDX ou "não identificada" |
| Confiança das evidências | alta \| média \| baixa + rótulos usados |
```

# 5. Ciclo de revisão

| Tipo de objeto | Validade da pesquisa | Motivo |
|---|---|---|
| Serviço comercial, provider, preços, catálogo de modelos | 30 dias | preço/modelo/política mudam sem aviso |
| Repositório externo ativo (commits semanais) | 60–90 dias | arquitetura muda |
| Segurança, autenticação, credenciais | 90 dias ou a cada advisory | risco muda mais rápido que o código |
| Arquitetura estável, padrões, conceitos | 6–12 meses | baixa taxa de mudança |
| Licença e proveniência | a cada release que redistribuímos | obrigação legal acompanha a versão |

Revisão atrasada não invalida o documento: marca-se `stale` no índice e a
recomendação passa a exigir reconferência antes de uso.

# 6. Duplicação e conflito

Antes de criar documento: consultar `RESEARCH-INDEX.md` por projeto, categoria e
tecnologia. Três resultados possíveis:

1. **Coberto** → atualizar o documento existente, incrementando a data de verificação.
2. **Escopo diferente** → novo documento, com referência cruzada explícita.
3. **Contraditório** → **não** sobrescrever. Abrir seção `## Conflito` no documento
   mais novo, listar as duas posições com evidência, marcar `CONFLICTING` e criar
   item em `decisions/PENDING/`.

# 6.1 Anti-fragmentação funcional (determinação do proprietário, 2026-11-29)

Texto ditado pelo dono em `DR-0024`; o agente registrou, não promulga. Vige sobre **recomendação**,
e é a cláusula que a duplicação de §6 não cobre: vale também para propostas de código, não só de arquivo.

- **Repositório de origem ≠ fronteira arquitetural.** Um repo antigo é origem tecnológica. Propor
  módulo porque "existia um repo para isso" é recusado por este critério, sem necessidade de outra análise.
- **Família antes de módulo.** Capacidade entra na família funcional do produto destino (no Forge:
  Produção 3D · Produção 2D · Animação e movimento · Efeitos visuais · Infraestrutura transversal de
  produção). Família sem candidato fica vazia — não se cria conteúdo para preencher taxonomia.
- **A travessia é única.** Animação, spritesheet, texturização e exportação servem a mais de uma área:
  uma implementação, N consumidores; dois portões privados para o mesmo problema é falha desta política
  (caso real na casa: `rig_profiles.py` do Forge vs. `check-native-avatar-rig.mjs` do Desktop).
- **As 5 perguntas do princípio de adoção** (`MISSION.md` §4.1, com a direção da `DR-0025` registrada em §4.2) vêm antes de qualquer recomendação de
  módulo novo, nesta ordem: já existe · evoluir · compartilhar · adaptador · módulo independente.
- **Projeto de jogo não é módulo.** `MaidCat Café`, `Waifus`, `ProjectRacers` (e qualquer outro título)
  são consumidores e ambientes de validação dos produtos Lia. Ferramenta genérica de jogo entra na fila
  de reuso **isolada do jogo**, sem regra de gameplay, identidade artística ou componente específico.
- **Exceção de fronteira (`DR-0025`, 2026-11-29):** o dono determinou que o Lia Forge evolui para ter **motor
  de produção próprio e independente**. Essa direção encerra a pergunta "núcleo próprio ou dependência de
  ferramentas externas?" e **não** abre exceção a nenhuma cláusula acima: motor próprio é o núcleo do produto
  que já existe, não um app, serviço ou repositório novo, e não autoriza stack, pacote, piloto nem implementação
  (que continuam pendentes do dono). Recomendar "o Forge deveria ter motor próprio" passa a ser recomendação
  reaberta fora de escopo; o que se pesquisa é paridade por capacidade, custo da fronteira de execução, direitos
  por componente e desempenho nos perfis-alvo.
- O instrumento que materializa a política nesta base é `data/inventory/internal-consolidation-map-2026-11-29.tsv`
  (47 linhas × 12: origem, classe da origem, família, transversalidade, alvo existente, pergunta que
  resolve, veredito). Reexecução a cada rodada de recuperação, junto da régua de 5 estados.

# 6.2 O que o catálogo cobre — e o que ele não cobre

`tools/build_catalog.py` define o catálogo por `repositories/*/REPORT.md`, e `tools/validate.py` só cobra o que está
sob `INTERNAL_ROOTS` (`data/inventory`, `projects`, `repositories`, `decisions`). É correto: o catálogo é o índice de
**objetos de avaliação** (repositórios e serviços), não de notas transversais. A consequência fica escrita aqui porque
já produziu leitura errada numa consolidação: uma ficha em `cross-project/` não entra no catálogo nem é cobrada por ele,
então “`catalog.tsv` em dia (83)” quer dizer apenas “os 83 `repositories/*/REPORT.md` estão no catálogo” — os 43 documentos de `cross-project/` medidos em 2026-11-29 nunca entraram nele, nem deviam. Notas de consolidação e de
QA com ID próprio (`LR-LIC-007`, `LR-FORGE-048`, `LR-FORGE-049`) pertencem a `cross-project/` e são localizadas por §1
e §3 de `RESEARCH-INDEX.md` e pelo índice do projeto beneficiado — é onde precisam estar registradas, e o validador já
cobra a ligação ID → arquivo nesses índices (foi assim que o caminho interno inexistente citado por uma destas fichas
virou ERRO e foi corrigido, em vez de ficar invisível).

As três tabelas de “83” da base são **o mesmo conjunto**, medido por interseção de IDs em 2026-11-29:
`catalog/catalog.tsv` (83) · `data/inventory/license-matrix.tsv` (83) · tabela-mestra de `LR-LIC-005` em
`cross-project/licensing/READY-TO-USE-LICENSES.md` (83) — as **seis** diferenças ordenadas entre os três conjuntos dão
**vazio**: são exatamente os mesmos 83 IDs nas três. Então “83” é uma coisa só, não três contagens a reconciliar, e é
por isso que os documentos transversais desta rodada não aparecem em nenhuma delas. Conferir o arquivo antes de
encostar um número no outro.

Não abrir quinto índice nem “catálogo de documentos”: se um dia o catálogo precisar cobrir `cross-project/`, isso é
caso para DR, não para um script novo. O §6.1 não muda estrutura alguma; esta cláusula só fecha a porta de “vamos
criar mais um índice” com a regra que já existe. A nota `índices × fichas` do validador existe pelo mesmo motivo:
separa as duas leituras possíveis de uma contagem — hoje 62 IDs em índice sem relatório em `repositories/` (notas
transversais e de produto, que é o caso esperado) e 0 fichas fora do índice-mestre.

# 7. Proibições absolutas

- Excluir branch, fazer reset/clean/rebase/force push em repositório de origem.
- Sobrescrever documento original de outro projeto.
- Remover arquivo "duplicado" de projeto de origem.
- Atribuir licença a material Lia-* sem decisão do proprietário.
- Armazenar token, chave, senha, cookie, credencial ou dado pessoal.
- Apresentar README de terceiro como resultado comprovado.
- Apresentar benchmark de terceiro como medição no hardware do usuário.
- Propor módulo novo sem responder às 5 perguntas do princípio de adoção (§6.1 / `MISSION.md` §4.1).
- Transformar projeto de jogo em módulo de produto Lia, ou trazer regra de gameplay para os produtos.

# 8. Auditoria

A cada trimestre (ou a cada 50 pesquisas publicadas), o Orchestrator executa:

1. `python3 tools/validate.py` — cabeçalhos, IDs, links, duplicatas;
2. conferência de `stale` no índice;
3. amostragem de 10% dos relatórios contra a fonte citada;
4. registro do resultado em `RESEARCH-CHANGELOG.md`.

Falha de auditoria bloqueia novas publicações até correção, exceto correções de
segurança.

# 9. Alteração desta política

Somente o proprietário BloomRX altera este arquivo. O agente pode propor mudança
via issue com label `governance`, incluindo justificativa e impacto.
