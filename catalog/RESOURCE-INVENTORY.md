# Inventário de recursos disponíveis

A consulta complementa o [catálogo de tecnologias](README.md) com evidências sobre recursos disponíveis dentro de uma instalação autorizada do ecossistema Lia. O SQLite é derivado de observações de diretório, dados declarados por aplicativos, listas de pacotes e registros de procedência. A base, as raízes, os dados de bibliotecas pessoais e os relatórios gerados ficam em um diretório privado fora de qualquer worktree.

## Relação com os registros existentes

- O catálogo público continua derivado de `repositories/*/REPORT.md`. Preserve os IDs LR, as revisões e os ponteiros da matriz de licença e do registro de proveniência.
- Reutilize os IDs do Asset Bank do Forge e do catálogo histórico do 3d-create em referências com escopo explícito. A disponibilidade, a aquisição e os direitos de um recurso local precisam de evidência correspondente ao item e à versão.
- O inventário é um insumo opcional para decisões de projeto sob [DR-0024](../decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md) e [DR-0025](../decisions/ACCEPTED/DR-0025-MOTOR-PROPRIO-DO-FORGE.md). A seleção de stack, bibliotecas e piloto do motor próprio continua no fluxo de decisão do Forge.
- As camadas do [registro de proveniência](../cross-project/licensing/ASSET-PROVENANCE-REGISTRY.md) orientam o modelo de evidências. A [política de licenciamento](../governance/LICENSE-AND-PROVENANCE-POLICY.md) controla a decisão de uso.

## Entidades e estados

O [schema SQLite](resource-schema.sql) versiona as unidades. A versão 3 acrescenta vínculos auditáveis entre IDs provisórios do Launcher e IDs oficiais da mesma listagem.

| Unidade | Identidade e evidência |
| --- | --- |
| Produto | Identificador estável da plataforma quando observado. Separe origem, aquisição, disponibilidade, instalação e termos. |
| Pacote | Diretório explicitamente agrupado ou arquivo compactado. O tamanho de arquivo inclui o contêiner comprimido. |
| Arquivo | Caminho normalizado e metadados. O ID sobrevive a atualizações no mesmo caminho. Uma cópia em outra localização mantém seu próprio registro. |
| Componente | Caminho lógico em um pacote e vínculo com o contêiner. Um membro de arquivo comprimido é consultável via `parent_id`. |
| Projeto | Diretório com marcador técnico em raiz autorizada. Um monorepo pode conter vários marcadores de unidades. |
| Ferramenta ou plugin | Metadados observados em registro de instalação, manifesto estático ou descritor. Registros de versão e perfil continuam distintos. |
| Referência | ID ou ponteiro de um estudo, catálogo histórico ou Asset Bank. A evidência conserva seu escopo de origem. |

A taxonomia inclui produção 3D, 2D, animação, materiais e VFX, áudio, vídeo, IA, software, projetos e código, pacotes, tipografia e referências. Tags pesquisáveis cobrem cabelo, roupa, personagens, anime, magia, ambiente, movimento, plugins, engines e demais capacidades inferidas por nomes e extensões. A coluna de evidência técnica distingue arquivos e diretórios observados, formato inferido, projeto identificado por marcador e compatibilidade declarada. A identificação é estática.

Estados operacionais: `local` indica material observado no sistema de arquivos, `installed_evidence` uma instalação registrada, `in_archive` um membro listado, `cloud_metadata` uma entrada sem confirmação de presença offline, `not_downloaded` ausência de download indicada pela plataforma, `unavailable` indisponibilidade expressa, `unknown` pendência e `removed` ausência confirmada no escopo de uma nova varredura. `confirmed`, `public_only` e `unknown` são estados de aquisição, independentes das outras colunas. Registre os direitos separadamente para código, conteúdo, pesos, saída gerada e outras camadas conforme a fonte. Declare uso comercial, modificação, incorporação, redistribuição, restrições de engine, treinamento e compartilhamento conforme a evidência aplicável. Termos declarados permanecem sob revisão. Para direitos verificados, registre a fonte exata e a evidência que associa o termo à versão inventariada.

## Consulta pelos agentes

Defina a variável local `LIA_RESOURCE_DB` com o caminho autorizado da base privada e execute o utilitário da cópia de Research:

```powershell
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "anime personagens" --collapsed --limit 8
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "hair" --limit 8
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "magia" --category materials-vfx --limit 8
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "medieval" --projects <id-do-projeto> --collapsed
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "animações humanoides" --limit 8
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "retopologia" --kind plugin
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "Blender roupas" --kind plugin
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "Godot shaders" --limit 8
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query --commercial-outside-unreal
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "combate" --kind product --acquisition confirmed
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query --kind product --acquisition confirmed --availability not_downloaded
```

O mapa de projetos usado na inferência de tags fica em `LIA_RESOURCE_PROJECTS` (JSON privado `{projeto: [tags]}`), fora do repositório: a base pública nomeia apenas os projetos já publicados aqui, e nenhum nome de projeto privado entra no diff. Use `--id` para aprofundar um registro, `--parent-id` para paginar itens internos, `--tags` para filtrar uma tag e `--offset` com o valor de `next_offset`. Use `--private` quando precisar dos caminhos e houver autorização para vê-los. A consulta padrão devolve uma projeção compacta, por página, por meio de FTS5. Use `--collapsed` para agrupar ocorrências pelo pacote contêiner. O Agent Hub já aplica recuperação seletiva a skills. O catálogo adota a mesma disciplina de projeção pequena, disponível a todos os consumidores por SQLite e uma operação de leitura opcional.

`--engine` e `--license` procuram texto em metadados declarados. `--license-status verified` filtra direitos verificados. `--license-status pending` inclui registros sem afirmação de direitos e os explicitamente pendentes. `--commercial-outside-unreal` exige evidência de direitos compatíveis em todas as camadas registradas e pelo menos uma camada de conteúdo verificada. O resultado de um filtro técnico requer confirmação da versão e do uso pretendido.

### Texto para AGENTS.md e CLAUDE.md

> Consulte o Resource Catalog quando a tarefa envolver aquisição, download, ferramentas, assets ou implementação potencialmente redundante. Com `LIA_RESOURCE_DB` definido, use `python tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "termos" --collapsed --limit 8` no PowerShell, a partir da cópia autorizada do Research. Continue com `--id` para os metadados ou `--offset` para a página seguinte. Trate disponibilidade e licença como evidências independentes e confira a compatibilidade no alvo antes de decidir. Preserve os dados privados no escopo autorizado. Sem a variável, use as fontes do projeto e as referências públicas disponíveis.

### Diretriz operacional proposta

Claude, Codex e os agentes do ecossistema devem consultar o inventário quando a tarefa envolver adquirir, baixar, recomendar ou desenvolver um recurso que já possa estar disponível. A recomendação deve considerar qualidade, compatibilidade, segurança, manutenção e direitos. A cópia de material e a adoção seguem a autorização e o fluxo do projeto. Os artefatos distribuídos podem continuar sendo usados em ambientes que não têm catálogo pessoal.

## Atualização sob demanda

Use Python com SQLite e FTS5. O parâmetro `--roots` aceita um ou mais JSON em formato de lista. Cada objeto tem `path`, `label`, `profile` (`content`, `project`, `downloads`, `tools`) e `mode` (`recursive`, `shallow`). Opcionalmente, especifique `exclude` (subcaminhos), `metadata_only` (volume virtual), `installed`, `package_depth` e `category_hints` (nomes da primeira camada em minúsculas). Um checkpoint registra contagem, duração e lacunas por raiz. A atualização usa metadados para detectar mudanças e evita inferir remoção a partir de raiz inacessível, reparse point ou subárvore excluída. Arquivos modificados invalidam hashes e listagens anteriores.

```powershell
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB scan --roots $env:LIA_RESOURCE_ROOTS
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB archives --lister "$env:WINDIR/System32/tar.exe"
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB dedup --budget-gib 24
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB import --source fab --kind product --input $env:LIA_FAB_OBSERVED
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB report --output $env:LIA_RESOURCE_REPORTS
```

Execute operações de escrita em sequência. Use a mesma origem de importação para a rodada seguinte e os mesmos IDs da plataforma. O importador consolida observações positivas. A ausência em uma página, numa sessão indisponível ou num arquivo de observações parcial preserva o registro anterior. Registre mudanças de disponibilidade por evidência explícita. Os relatórios TSV e a saída JSON são privados, inclusive os hashes e caminhos. Retome hashes com o cache persistente e use `archives --retry` para uma nova tentativa com limites ajustados.

## Checkpoints, recuperação e triagem

Antes de atualizar o schema ou importar um novo lote, use a operação de backup do SQLite para salvar uma cópia consistente em diretório privado. Registre a versão do schema, o resultado de `PRAGMA quick_check` e o checkpoint de coleta associado. Uma importação que falha reverte as novas observações dessa rodada. Uma varredura de arquivos registra estados por raiz. Use as linhas de cobertura, alterações e métricas para identificar a última rodada concluída e repetir apenas a raiz ou o lote necessário. Valide a cópia restaurada separadamente antes de apontar consultas para ela.

Use os campos de tipo, categoria, compatibilidade e licença para mapear recursos aos contratos do projeto. `retag` recalcula etiquetas de finalidade a partir dos nomes que já estão indexados, com preservação das tags anteriores e sem reler os arquivos. Uma etiqueta inferida orienta a triagem. Confirme alternativas nativas e abertas primeiro. Encaminhe comparações técnicas com hipóteses, versão, critério de aceitação e medição ao Research Work. Encaminhe metodologia, schema e testes sintéticos à Arena após inspeção do diff, commits, tipos de arquivo e referências. Resultados de aquisição e observações por produto ficam na base privada.

A fase de descoberta usa nomes, extensões e metadados. A listagem usa somente diretório central ZIP ou listagem do libarchive com limite de tempo e saída, filtros de nomes e inspeção em um único nível. Modelos, scripts, plugins, instaladores e membros de pacotes são tratados como dados. Hashes usam tamanho, amostra em três pontos e SHA-256 integral para candidatos remanescentes. O relatório de vínculos por nome, tamanho e ID declarado aponta hipóteses para revisão, inclusive relações entre pacote, cópia extraída e versão. Bytes redundantes são lógicos e independem da ocupação física do volume.

## Biblioteca Fab

A aquisição pode ser observada pela interface autenticada oficial da biblioteca. O inventário deve conservar o ID da listagem quando disponível, a origem da aquisição, os estados observados e a procedência. Cruze o material baixado e as instalações por identificador ou evidência correspondente. Um resultado do marketplace ou um nome numa pasta fornece apenas evidência do tipo que foi observado. O fluxo de exportação documentado pela Epic transfere assets para ferramentas e engines. O levantamento de biblioteca permanece pela interface oficial quando ela é a única consulta disponível. [Documentação de compra e acesso](https://dev.epicgames.com/documentation/fab/purchasing-and-downloading-assets-in-fab) · [Documentação de exportação](https://dev.epicgames.com/documentation/fab/exporting-assets-from-fab-in-launcher)

Confira os termos aplicáveis ao produto e à aquisição, em especial para produtos legados e Megascans. A Fab Standard License permite uso comercial em ferramentas compatíveis quando aplicável e tem condições para incorporação e compartilhamento. Compatibilidade técnica, licença vigente para uma aquisição e direitos de redistribuição avulsa têm campos próprios. [Licenças do Fab](https://www.fab.com/eula)

### Fonte opcional pelo Unreal MCP

O Fab Toolset do Unreal Engine 5.9 Preview anuncia busca no marketplace, consulta à biblioteca autenticada e operações de instalação. Verifique a disponibilidade da combinação de plugins no editor em execução. O estado do catálogo continua independente do projeto Unreal usado para a observação. [Notas oficiais do Preview](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes) · [Anúncio do Fab Toolset](https://forums.unrealengine.com/t/preview-2-unreal-engine-5-9-preview/2852840)

1. Confirme no sistema operacional que o listener pertence ao Unreal Editor e está restrito a loopback. Mantenha o Tool Search habilitado e um cliente ativo por vez.
2. Consulte `tools/list` e `list_toolsets`. Use `describe_toolsets` no Fab sem expandir todos os schemas. Peça `describe_tools` para a consulta da biblioteca e para os detalhes que a tarefa exigir. Use no cliente os nomes e esquemas da sessão observada.
3. Quando exposta, `FabToolset.FabToolset.SearchFabMyLibrary` permite listar a biblioteca autenticada com pesquisa vazia. Na edição observada, o schema em execução ofereceu `count` entre 1 e 24, `sortBy`, `cursor`, `addedSince` e filtros de formato, tipo, categoria, vendedor, licença, tags e avaliação inteira. Reenvie `nextCursor` intacto enquanto houver mais páginas, com os mesmos filtros e ordenação. Para validar cobertura em uma coleta integral, compare os conjuntos de IDs obtidos em ordenações opostas. Grave observações por página e mantenha cursores e identificadores da sessão na memória do cliente.
4. Projete `listingId`, título, autor, URL oficial fornecida, formato, tipos de licença retornados, versões e plataformas em JSONL privado. A consulta da biblioteca fornece evidência de aquisição quando o registro indica `owned`. A busca pública e a consulta de detalhes acrescentam metadados. Registre a elegibilidade do instalador como dado técnico. A disponibilidade local exige evidência do disco, do VaultCache ou de um registro de instalação.
5. Importe as observações na base privada. Consulta incremental por `addedSince` e ID reduz releitura quando o schema suportar o filtro. Use uma rodada integral para verificar cobertura. Uma ausência em buscas filtradas ou incompletas preserva observações anteriores. Grave um ID `fab:` por listagem oficial. Com `import --reconcile-fab`, o campo `prior_catalog_ids` pode relacionar IDs provisórios `fab-ui:` após uma correspondência única de título e publisher normalizados, revisada nos dois recortes. O registro histórico permanece guardado e a consulta padrão pelo ID anterior resolve para o atual. `--all-states --id` recupera o registro histórico. Use somente as operações de leitura necessárias. Detalhes públicos de preço ou gratuidade atual não provam preço pago na aquisição.

O Unreal MCP é uma fonte opcional e experimental. Lia Research pode manter o contrato de procedência, Lia Studio pode usar resultados para localizar referências disponíveis e Lia Agent Hub pode fornecer a recuperação seletiva sob demanda. Mantenha o cliente e a consulta privados, sem dependência para jogos, projetos distribuídos ou produtos Lia. [Unreal MCP e Tool Search](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor)

## Handoff para o Arena

Revise o tópico contra a ponta atual da Arena. Execute `python -B tools/validate.py`, `python -B tools/build_catalog.py --check` e `python -B -m unittest discover -s tools -p test_resource_catalog.py`. Os testes usam fixtures sintéticas, incluindo uma atualização interrompida, paginação, relação de IDs, rejeição de conflitos e desambiguação de licenças por camada. Confira a migração numa cópia privada separada antes de disponibilizar a versão nova aos consumidores. A aprovação editorial da contribuição segue o fluxo de revisão do Research.

Leve as oportunidades de pesquisa ao Work por capacidade e contrato existente. Os primeiros recortes são recuperação seletiva, proveniência e direitos por camada, validação de intercâmbio glTF/VRM, retarget e skinning, autoria de cabelo/vestuário, materiais portáveis e sincronização audiovisual. Use fixtures sintéticas ou autorais para os ensaios publicados.
