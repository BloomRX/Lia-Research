# Inventário de recursos disponíveis

A consulta complementa o [catálogo de tecnologias](README.md) com evidências sobre recursos disponíveis dentro de uma instalação autorizada do ecossistema Lia. O SQLite é derivado de observações de diretório, dados declarados por aplicativos, listas de pacotes e registros de procedência. A base, as raízes, os dados de bibliotecas pessoais e os relatórios gerados ficam em um diretório privado fora de qualquer worktree.

## Relação com os registros existentes

- O catálogo público continua derivado de `repositories/*/REPORT.md`. Preserve os IDs LR, as revisões e os ponteiros da matriz de licença e do registro de proveniência.
- Reutilize os IDs do Asset Bank do Forge e do catálogo histórico do 3d-create em referências com escopo explícito. A disponibilidade, a aquisição e os direitos de um recurso local precisam de evidência correspondente ao item e à versão.
- O inventário é um insumo opcional para decisões de projeto sob [DR-0024](../decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md) e [DR-0025](../decisions/ACCEPTED/DR-0025-MOTOR-PROPRIO-DO-FORGE.md). A seleção de stack, bibliotecas e piloto do motor próprio continua no fluxo de decisão do Forge.
- As camadas do [registro de proveniência](../cross-project/licensing/ASSET-PROVENANCE-REGISTRY.md) orientam o modelo de evidências. A [política de licenciamento](../governance/LICENSE-AND-PROVENANCE-POLICY.md) controla a decisão de uso.

## Entidades e estados

O [schema SQLite](resource-schema.sql) versiona estas unidades:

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
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "medieval" --projects project-arcane --collapsed
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "animações humanoides" --limit 8
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "retopologia" --kind plugin
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "Blender roupas" --kind plugin
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "Godot shaders" --limit 8
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query --commercial-outside-unreal
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query "combate" --kind product --acquisition confirmed
python -B tools/resource_catalog.py --db $env:LIA_RESOURCE_DB query --kind product --acquisition confirmed --availability not_downloaded
```

Use `--id` para aprofundar um registro, `--parent-id` para paginar itens internos, `--tags` para filtrar uma tag e `--offset` com o valor de `next_offset`. Use `--private` quando precisar dos caminhos e houver autorização para vê-los. A consulta padrão devolve uma projeção compacta, por página, por meio de FTS5. Use `--collapsed` para agrupar ocorrências pelo pacote contêiner. O Agent Hub já aplica recuperação seletiva a skills. O catálogo adota a mesma disciplina de projeção pequena, disponível a todos os consumidores por SQLite e uma operação de leitura opcional.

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

A fase de descoberta usa nomes, extensões e metadados. A listagem usa somente diretório central ZIP ou listagem do libarchive com limite de tempo e saída, filtros de nomes e inspeção em um único nível. Modelos, scripts, plugins, instaladores e membros de pacotes são tratados como dados. Hashes usam tamanho, amostra em três pontos e SHA-256 integral para candidatos remanescentes. O relatório de vínculos por nome, tamanho e ID declarado aponta hipóteses para revisão, inclusive relações entre pacote, cópia extraída e versão. Bytes redundantes são lógicos e independem da ocupação física do volume.

## Biblioteca Fab

A aquisição pode ser observada pela interface autenticada oficial da biblioteca. O inventário deve conservar o ID da listagem quando disponível, a origem da aquisição, os estados observados e a procedência. Cruze o material baixado e as instalações por identificador ou evidência correspondente. Um resultado do marketplace ou um nome numa pasta fornece apenas evidência do tipo que foi observado. O fluxo de exportação documentado pela Epic transfere assets para ferramentas e engines. O levantamento de biblioteca permanece pela interface oficial quando ela é a única consulta disponível. [Documentação de compra e acesso](https://dev.epicgames.com/documentation/fab/purchasing-and-downloading-assets-in-fab) · [Documentação de exportação](https://dev.epicgames.com/documentation/fab/exporting-assets-from-fab-in-launcher)

Confira os termos aplicáveis ao produto e à aquisição, em especial para produtos legados e Megascans. A Fab Standard License permite uso comercial em ferramentas compatíveis quando aplicável e tem condições para incorporação e compartilhamento. Compatibilidade técnica, licença vigente para uma aquisição e direitos de redistribuição avulsa têm campos próprios. [Licenças do Fab](https://www.fab.com/eula)

### Fonte opcional pelo Unreal MCP

O Fab Toolset do Unreal Engine 5.9 Preview anuncia busca no marketplace, consulta à biblioteca autenticada e operações de instalação. Verifique a disponibilidade da combinação de plugins no editor em execução. O estado do catálogo continua independente do projeto Unreal usado para a observação. [Notas oficiais do Preview](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes) · [Anúncio do Fab Toolset](https://forums.unrealengine.com/t/preview-2-unreal-engine-5-9-preview/2852840)

1. Confirme no sistema operacional que o listener pertence ao Unreal Editor e está restrito a loopback. Mantenha o Tool Search habilitado e um cliente ativo por vez.
2. Consulte `tools/list` e `list_toolsets`. Use `describe_toolsets` no Fab sem expandir todos os schemas. Peça `describe_tools` para a consulta da biblioteca e para os detalhes que a tarefa exigir. Use no cliente os nomes e esquemas da sessão observada.
3. Quando exposta, `search_fab_my_library` permite listar a biblioteca autenticada com pesquisa vazia. A interface estática da edição avaliada aceita lotes de 1 a 24, ordenação `newest`, cursor opaco `nextCursor` e filtros por formato, tipo, categoria, vendedor, licença, tags e avaliação inteira. Reenvie o cursor intacto, sem mudar os filtros. Compare IDs em cada lote e registre se a última página foi atingida. Use os parâmetros publicados pelo schema da sessão em execução.
4. Projete `listingId`, título, autor, URL oficial fornecida, formato, tipos de licença retornados, versões e plataformas em JSONL privado. A consulta da biblioteca fornece evidência de aquisição quando o registro indica `owned`. A busca pública e a consulta de detalhes acrescentam metadados. Registre a elegibilidade do instalador como dado técnico. A disponibilidade local exige evidência do disco, do VaultCache ou de um registro de instalação.
5. Importe as observações na base privada. Uma consulta incremental pode recuperar páginas recentes e comparar IDs com o snapshot anterior. Use uma rodada integral para verificar cobertura. Uma página incompleta, a ausência em buscas filtradas e a consistência eventual da biblioteca exigem preservar observações anteriores. Revise deduplicação entre registros provisórios do Launcher e IDs oficiais antes de uni-los. Não faça chamadas de escrita ao Fab durante o inventário.

O Unreal MCP é uma fonte opcional e experimental. Lia Research pode manter o contrato de procedência, Lia Studio pode usar resultados para localizar referências disponíveis e Lia Agent Hub pode fornecer a recuperação seletiva sob demanda. Mantenha o cliente e a consulta privados, sem dependência para jogos, projetos distribuídos ou produtos Lia. [Unreal MCP e Tool Search](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor)
