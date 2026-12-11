# Free Game Assets · acervo 3D e UI para entrada no Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-058` |
| Nome | Free Game 3D Assets e Free Game UI Assets |
| Tipo | catálogos externos, APIs REST, CLIs e skills de agentes |
| Fonte oficial | https://3d.freegameui.net/en/ · https://freegameui.net/en/ |
| Responsável | Yu-Rin-Chi Game Studio (operador dos sites) |
| Categoria | aquisição de assets, materiais PBR, UI e interoperabilidade |
| Projetos beneficiados | Forge, Studio, Agent Hub. Relatos e Project Arcane como consumidores |
| Versão analisada | `freegame3d@1.0.0`, `freegameui@1.0.0` e respostas públicas de 2026-12-11 |
| SHA completo | `b4003c377b59fd38c7b7a2a69832a257c4f2e012` (plugin 3D) |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** |
| HEAD atual | `b4003c377b59fd38c7b7a2a69832a257c4f2e012` (3D) |
| Upstream conferido | 2026-12-11 · 3D igual ao pin. UI HEAD `f4f090a41a604780e3adeddc80f3af91f406ab22` e npm `9313c9e0867734be36bf090ac4c7e5a205a9c7fb` |
| Licença | CC0-1.0 declarado para assets das amostras e confirmado em LICENSE dos plugins. Sites e serviços têm termos próprios |
| Estado da pesquisa | PARTIALLY_TESTED |
| Resultado de execução | PARTIAL · downloads, checksums, inspeção, reabertura no Blender e consulta SQLite executados |
| Recomendação | **ADAPT** · consultar sob demanda pelo catálogo existente e validar a entrada no Asset Bank do Forge |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-11 |
| Última verificação | 2026-12-11 |
| Próxima revisão | 2027-03-11 ou mudança de contrato, licença ou política de acesso |
| Confiança | Alta para arquivos, licenças lidas e respostas observadas. Compatibilidade Unreal, qualidade artística e desempenho no alvo seguem pendentes |

## 1. Recorte e resultado

O acervo é candidato para protótipos e aquisição pontual. A prova verificou **cinco assets e sete arquivos** via interfaces oficiais, com 24.566.332 B recebidos. Os cinco pares de tamanho e SHA-256 do portal 3D conferiram. Nos dois arquivos UI, o recibo conserva o SHA-256 calculado localmente. O Khronos retornou **0 erros e 167 avisos de tangentes geradas** para o GLB, e Blender reabriu o GLB e os quatro FBX. A ficha propõe reaproveitar os componentes existentes e manter o motor de produção do Forge independente, conforme [DR-0024](../../decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md) e [DR-0025](../../decisions/ACCEPTED/DR-0025-MOTOR-PROPRIO-DO-FORGE.md). [Recibo](poc/receipt.json).

## 2. Interfaces oficiais e busca

| Interface | Busca e taxonomia | Identidade, paginação e evidência |
|---|---|---|
| 3D REST | `GET /v1/assets` por `q`, `kind`, `category`, `subcategory`, `tag=ns:value` e ordenação. Há cinco famílias: model, material, decal, matcap, skybox. `/v1/meta/facets?kind=model` forneceu contagens, IDs de categoria, nomes em japonês e tags com namespace | `/v1/assets/{kind}/{slug}` identifica o asset. Listagem observada com `items,total,page,limit`. Detalhe traz `updated_at`, `meta`, licença, papéis de arquivos, dimensões quando informadas, tamanho, SHA-256 e `download_url`. Use o URL fornecido pelo detalhe. A revisão curta do caminho e o ETag de catálogo são pistas de cache |
| `freegame3d` | `search`, `get`, `taxonomy`, `download`, com `--json`. A CLI limita a página a 50 e aceita até oito filtros `tag`. O `get` soma bytes das opções de formato | Identidade `kind/slug`. A CLI grava temporário, confere tamanho/SHA-256 e renomeia. Por padrão verifica se o destino existe. Os ZIPs ficam fechados. Seleciona GLB e/ou ZIP FBX, mapas ou ZIP de material, imagem de decal/MatCap e imagem ou ZIP de skybox |
| UI REST | `GET /assets` com `q`, `type`, `category`, `color`, `limit`. `/meta/types` e `/meta/categories` descrevem tipos e categorias. A consulta `q=sword&type=icon&limit=2` retornou dois de seis itens | `GET /assets/{name}` retornou nome, tipo, categoria, tags, `created_at`, licença, `meta`, `nine_slice` e URLs de SVG e PNG. O ícone ensaiado veio com `meta` e `nine_slice` nulos. O detalhe consultado não publicou tamanho ou checksum por arquivo. A lista REST observada possui página, embora a CLI `1.0.0` não exponha flag de paginação |
| `freegameui` | `search`, `get`, `taxonomy`, `download`, com `--json` e limite de 50 por busca da CLI | Identidade pelo nome. Usa SVG por padrão ou PNG conforme opção/disponibilidade. Texturas de ruído podem ser PNG-only. A implementação de download usa o corpo HTTP e grava o arquivo sem comparar checksum upstream |

Nos dois tarballs npm `1.0.0`, o SHA-512 do registro conferiu e o pacote executou `--version` e `get --json` no Node 24.22.3. Ambos declaram Node ≥18.18 e têm zero dependências npm de runtime. Os dois `SKILL.md` orientam pesquisa e seleção antes do download; o 3D também documenta unidades, PBR e engines. Convém revisar o texto antes de materializar a skill e fixar versão/SRI quando houver automação. Os atuais atalhos `@1` das skills não fixam o patch. Os testes aqui usaram as CLIs em uma pasta temporária, de modo separado da aquisição dos sete arquivos pelo REST. [Skill 3D](https://github.com/Yu-Rin-Chi2/free-game-3dassets-plugin/tree/b4003c377b59fd38c7b7a2a69832a257c4f2e012/game-3d-assets/skills/find-game-3d-assets) · [Skill UI](https://github.com/Yu-Rin-Chi2/free-game-ui-assets-plugin/blob/f4f090a41a604780e3adeddc80f3af91f406ab22/game-ui-assets/skills/find-game-ui-assets/SKILL.md) · [Documentação da API 3D](https://3d.freegameui.net/en/ai) · [REST UI no código](https://github.com/Yu-Rin-Chi2/free-game-ui-assets-plugin/blob/9313c9e0867734be36bf090ac4c7e5a205a9c7fb/cli/src/api.ts).

As facetas 3D oferecem rótulos e IDs como `buildings` e `building-exterior`. Use os rótulos documentados ao filtrar pela CLI e conserve os IDs de origem nos registros. O `/meta/types` de UI retornou oito tipos, somando 2.533 registros nessa leitura. É uma observação de metadados, feita sem percorrer resultados paginados. O número aproximado de ~2.100 na documentação dos plugins é um recorte diferente. As respostas 3D amostradas trouxeram CORS `*`, cache de 60 s, janela de revalidação de 600 s e ETag `r7028`. A busca UI amostrada anunciou CORS para `https://freegameui.net` e cache compartilhado de 1.800 s. Uma integração web do Forge precisa considerar essa diferença. [Facetas 3D](https://3d-api.freegameui.net/v1/meta/facets?kind=model) · [Tipos UI](https://api.freegameui.net/meta/types).

## 3. Acesso, licença e proveniência

| Escopo | Evidência primária | Consequência |
|---|---|---|
| Assets 3D | Página de licença e termos declaram CC0 1.0 para modelos, PBR, decalques, MatCaps e skyboxes. Os quatro detalhes da amostra declaram `CC0-1.0` | Uso, modificação, redistribuição e uso comercial do material abrangido, sem atribuição obrigatória. Preservar origem e verificação por arquivo no catálogo. O portal pede que o usuário evite revender packs sem alteração ou agir como autor. A página distingue esses pedidos das obrigações de licença. [Licença](https://3d.freegameui.net/en/license) · [Termos](https://3d.freegameui.net/en/terms) |
| Assets UI | A licença do site declara CC0 para assets gratuitos. Os termos detalhados mencionam os SVGs. O registro do ícone ensaiado declara `CC0-1.0` e fornece o SVG e o PNG do item. A mesma página declara que os assets gratuitos foram gerados inteiramente por IA, sem arte manual nem conteúdo de terceiros, e estende o CC0 às saídas do SVG Editor, do Input Key Icon Generator e do Noise Texture Generator | Uso comercial, modificação e redistribuição do material coberto, sem atribuição obrigatória. Conservar a declaração por item e a relação com o derivado PNG. O campo de licença da listagem não autentica os bytes nem dá cobertura a obra que o usuário carregar numa ferramenta. A origem por IA é declaração do operador: registrá-la na proveniência e não presumir titularidade autoral própria sobre o asset sem alteração. [Licença](https://freegameui.net/license/) · [Termos](https://freegameui.net/terms/) |
| Código e skills dos plugins | Os dois `LICENSE` primários são CC0 1.0. O metadado `gitHead` do npm aponta para `b4003c3` no 3D e `9313c9e` no UI. Este último tem o mesmo texto de licença e o código da CLI ficou igual até `f4f090a` | Os dois tarballs declaram CC0 em `package.json`, porém o arquivo LICENSE do repositório fica fora dos tarballs. Associar o pin à licença primária. Node e eventuais ferramentas de instalação têm direitos próprios. TypeScript (Apache-2.0), `@types/node` e `undici-types` (MIT) são dependências de desenvolvimento declaradas nos locks, ausentes do runtime dos pacotes. [LICENSE 3D](https://github.com/Yu-Rin-Chi2/free-game-3dassets-plugin/blob/b4003c377b59fd38c7b7a2a69832a257c4f2e012/LICENSE) · [LICENSE UI do npm](https://github.com/Yu-Rin-Chi2/free-game-ui-assets-plugin/blob/9313c9e0867734be36bf090ac4c7e5a205a9c7fb/LICENSE) |
| Sites, add-ons e autoria | Os termos do 3D reservam design, código e estrutura do site. O add-on Unity anunciado é separado. O gerador de normais informa que a saída depende dos direitos da imagem de origem. A licença UI cita `spritefusion-pixel-snapper` (MIT, © 2025 Hugo Duprez) no Pixel Art Converter | Aproveitar técnicas por implementação própria. Bibliotecas, fontes, marcas, presets de terceiros e materiais enviados pelo usuário requerem verificação na própria origem. O manifesto do kit referencia dois MatCaps nomeados e quatro conjuntos de texturas, sem cadeia de titularidade por componente. [Termos 3D](https://3d.freegameui.net/en/terms) · [Direitos das entradas do gerador](https://3d.freegameui.net/en/tools/normal-map-generator) · [CC0, §4](https://creativecommons.org/publicdomain/zero/1.0/legalcode) |

Os dois portais vedam hotlinking, coleta em massa e espelhamento do serviço. No 3D, os termos delimitam expressamente o uso normal da API e CLI. Para ler o texto completo de UI, foi inspecionado o módulo público carregado pela página de termos, identificado pelo SHA-256 no recibo. As rotas da prova são públicas e funcionaram sem login. A página 3D de uso com IA documenta **600 requisições de arquivos por 60 s por IP**, com HTTP 429 e `Retry-After` acima do teto. O teto numérico da API/CDN de UI ficou indeterminado. Limite de página e TTL de cache são parâmetros distintos de quota. Consultar uma página pequena por busca explícita, pedir detalhes só do candidato escolhido e suspender diante de 429. Após aquisição, usar cópia local verificada; o jogo serve o próprio arquivo. [API e limite oficial 3D](https://3d.freegameui.net/en/ai) · [Termos 3D](https://3d.freegameui.net/en/terms) · [Termos UI](https://freegameui.net/terms/).

## 4. Prova técnica

| Amostra | Integridade e resultado | Consequência no produto |
|---|---|---|
| Anime Axe Kit, GLB e ZIP FBX | **4.817.604 + 6.483.219 B**, ambos SHA-256 conferidos. GLB com 183 primitivas, 25.040 triângulos, oito materiais, 12 PNGs embutidos, UV0 em todas as primitivas e UV1 ausente. Khronos 2.0.0-dev.3.10 retornou 167 `MESH_PRIMITIVE_GENERATED_TANGENT_SPACE` e 16 notas `UNUSED_OBJECT`. Blender encontrou UV0 finito e nenhuma face com área UV abaixo do limiar nos 25.040 triângulos. Os quatro FBX reabertos somam os mesmos triângulos em 20 objetos de malha. Slots conferem com o manifesto 2.4 | Bounds do GLB medidos em Blender (Z-up) de **3,045 × 0,146 × 1,397637 m**, com base em Z=0. Nos FBX isolados, os mínimos em Z ficaram entre **−0,303 e −0,258 m**. Conferir o pivô por peça no editor e decidir encaixe pelo contrato. Tangentes geradas pedem checagem de normais no consumidor. Este kit não exercita UV1, LOD, colisores, rig ou skinning |
| Birch Plywood Exposed Edge, ZIP de material | **4.985.820 B**, SHA-256 conferido. Quatro mapas 2048², RGB8, com referências completas. BaseColor em sRGB pelo manifesto. ORM observado com R=255, G=91–113 e B=0, mais AO separado. O BaseColor apresentou diferença média de borda horizontal de 0,548 níveis RGB8, contra 8,303 entre colunas internas adjacentes. A normal variou no R e manteve G=128. O AO contém chunk sRGB embora o manifesto declare Non-Color | A amostra é dielétrica e repete a cada **0,30 × 0,15 m**. Use o papel semântico do mapa para definir a importação, com AO/ORM linear. O verde constante impede inferir a orientação Y nessa normal. Um teste de iluminação rasante com relevo nos dois eixos continua necessário para validar a convenção |
| Aged Concrete Wall Moss, decalque | **1.673.537 B**, SHA-256 conferido. PNG 1024² RGBA8, 43,36% de pixels com alfa 0 e 56,63% com alfa parcial. A caixa com alfa ocupa `(33,50)–(999,992)` | O detalhe declara projeção de **2 × 2 m** em sRGB. Usar alfa reto, clamp e material de decalque no consumidor. Bordas e blend no alvo continuam como teste visual |
| Alien Lava Plateau, skybox | **6.595.532 B**, SHA-256 conferido. PNG 4096×2048 RGB8, panorama 2:1 LDR. Diferença média na junção horizontal de 0,776 níveis RGB8, abaixo de 0,900 entre colunas internas adjacentes | Candidato a fundo panorâmico. Separar iluminação e exposição. Conferir horizonte, orientação, banding e costura em mipmaps no consumidor |
| Quest Retry Sword Loop, UI | **544 B SVG** e **10.076 B PNG**, SHA-256 local dos dois no recibo. SVG com `viewBox` 128² e três paths; a sonda não encontrou script, eventos, `foreignObject` ou referências externas de `href/src`. PNG 512² RGBA8 com 79,07% dos pixels transparentes | SVG como master editável e PNG como preview ou entrada de textura. A amostra não tem `nine_slice`. Painéis, botões, fontes, casos SVG com referências e equivalência de rasterização pedem fixtures próprias |

A reabertura foi headless em Blender 4.3.2 Linux. A análise de UV0 cobre presença, coordenadas finitas e área por triângulo. Sobreposição, lightmap, aparência sob iluminação variável e paridade Unreal são gates separados. A checagem de costura considera somente a junção horizontal dos PNGs amostrados. A medição não qualifica todo o catálogo. [Recibo de qualidade](poc/receipt.json) · [Estrutura dos arquivos](https://github.com/Yu-Rin-Chi2/free-game-3dassets-plugin/blob/b4003c377b59fd38c7b7a2a69832a257c4f2e012/game-3d-assets/skills/find-game-3d-assets/references/asset-structure.md).

## 5. Ferramentas de autoria e técnicas de reaproveitamento

| Ferramenta observada | Técnica para avaliar nos componentes existentes |
|---|---|
| [Normal Map Generator 3D](https://3d.freegameui.net/en/tools/normal-map-generator) | Preservar modos de entrada luminância/alfa/canal vermelho, altura, bevel, suavização, visualização rasante e convenção +Y/−Y por receita. Geração de ondas/gotas com seed, wrap e comparação em mosaico é candidata ao fluxo de materiais do Forge |
| [Normal Map Generator UI](https://freegameui.net/tools/normal-map-generator/) e [Noise Texture Generator](https://freegameui.net/tools/noise-generator/) | Tratar relief e ruído como operações determinísticas do editor de materiais existente. Conservar seed, escala, octaves, direção de canal, wrap e espaço de cor explícitos. Validar com faixa periódica sintética |
| [SVG Pattern Generator](https://freegameui.net/tools/pattern-generator/) e [Input Key Icon Generator](https://freegameui.net/tools/input-key-icon-generator/) | Usar símbolo vetorial próprio, paleta versionada, repetição em grade/tijolo e exportação SVG/PNG. Mapear glifos genéricos de teclado e controle com tema aprovado e teste de legibilidade |
| [Image Converter](https://freegameui.net/tools/image-converter/) e [Pixel Art Converter](https://freegameui.net/tools/pixel-snapper/) | Acrescentar presets de crop, dimensão, paleta e reamostragem à rasterização/exportação do Forge. Preservar master e alfa. Validar transparência, edges e comparação de previews |

As descrições oficiais indicam processamento local no navegador. A ficha conferiu o que as páginas públicas anunciam. A sessão gráfica do ambiente falhou na inicialização, então exportações interativas e validação de execução offline dessas ferramentas ficaram pendentes. Código, recursos da interface e bundles do site ficaram fora da transferência.

## 6. Forge, Asset Bank e consulta unificada

O Forge já mantém versões, proveniência, direitos, catálogo com busca transversal, inspeção e comparação por hash. A mudança candidata é **entrada sob demanda no fluxo de ingestão existente**. O Asset Bank mantém o arquivo adquirido localmente, a revisão aceita e os vínculos com o original. O Resource Catalog indexa o que está disponível localmente e referências seletivas de candidatos externos. O catálogo público do Research registra a investigação por ID LR. [Gestão de assets do Forge no pin conferido](https://github.com/BloomRX/Lia-Forge/blob/23cc15520b1b164cdc9dc7d76e7273d86a104ad5/docs/ASSET-MANAGEMENT.md) · [Resource Catalog](../../catalog/RESOURCE-INVENTORY.md).

1. Consultar FTS5 local por tipo, compatibilidade, direitos e disponibilidade. Quando solicitado ou quando os resultados forem insuficientes, consultar uma janela pequena das APIs oficiais em modo explícito. Cada fonte usa a própria taxonomia. Traduzir sinônimos apenas na projeção e guardar ID, categoria e tags originais.
2. Unificar ordenação, mantendo estados `local` e `cloud_metadata` visíveis. Chave do registro externo usa provedor + ID. O payload necessita de revisão e hash próprios. Mesmo hash pode vincular duplicatas de bytes, com autoria, direitos, proveniência e aliases preservados. Usar TTL/ETag por consulta, resultados parciais se um provedor estiver indisponível e atualização sob demanda.
3. Abrir detalhe e planejar antes de baixar. Registrar página/metadados oficiais, título, atribuição declarada pelo operador, revisão ou data de observação, tamanho esperado/medido, checksum do provedor/medido em campos distintos, licença e URL dos termos por camada. Credenciais, URLs efêmeras de autorização e dados locais ficam fora do catálogo público.
4. Quarentena no destino autorizado, limites, verificação da assinatura de formato/arquivo, do ZIP e dos hashes. Na UI, comparar com hash confiável de captura anterior quando disponível e manter a origem do digest explícita. Após revisão, promover versão no banco do Forge. O trabalho local continua com o arquivo aprovado mesmo se o serviço externo ficar indisponível.

A prova usou o `tools/resource_catalog.py` existente e SQLite descartável. Uma consulta `weapon` recuperou um SVG sintético local e duas referências observadas (3D e UI), após mapear manualmente ambas para a tag canônica `combat`. O filtro de CC0 declarado retornou as duas referências. O filtro de uso comercial verificado retornou zero. A prova confirma que a consulta local aceita a projeção e preserva os estados. Ordenação federada ao vivo e promoção no Asset Bank ainda são candidatas. [Sonda do catálogo](poc/catalog_probe.py) · [Recibo](poc/receipt.json).

## 7. Studio e Unreal Engine

O Studio pode orquestrar a importação pela **rota supervisionada que já mantém identidade de editor, workspace, tarefas e recibos**. O cliente Unreal MCP atual descobre capacidades e tem contratos específicos, como `ListTags`. A escrita para importar assets exige uma operação explicitamente autorizada no adapter, com escopo de projeto e fixture. A integração precisa ser demonstrada na versão do Editor e dos plugins que o Studio recebe. [Cliente Unreal do Studio](https://github.com/BloomRX/Lia-Studio/blob/765f3143137b3b422168a275d140693f0faf19d7/app/lia/unreal_mcp.py) · [Revisão da integração](https://github.com/BloomRX/Lia-Studio/blob/765f3143137b3b422168a275d140693f0faf19d7/docs/UNREAL-MCP-INTEGRACAO-2026-12-06.md) · [Intercâmbio glTF do Unreal](https://dev.epicgames.com/documentation/en-us/unreal-engine/importing-gltf-files-into-unreal-engine) · [Opções FBX](https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-import-options-reference-in-unreal-engine).

| Entrada | Configuração e comprovação no consumidor |
|---|---|
| GLB | Preferir rota Interchange compatível com a versão. Medir bounds em cm contra a dimensão em m do manifesto e aplicar conversão uma vez. Conferir pivô, materiais, texturas incorporadas, normais e tangentes. Resolver os 167 avisos com uma prova de aparência/normal no alvo ou tangentes explícitas no derivado |
| FBX | Usar manifest, arquivo por peça, eixos já convertidos e slots por nome. Medir origem e bounds no Unreal a partir do mesmo hash. Preservar UV0 e UV1 se presente; validar lightmap em canal próprio. Montar materiais a partir do manifesto e validar transparência, emissão, MatCap ou seus equivalentes. Testar ausência de dependências e slots |
| PBR e decalque | BaseColor e imagem de decalque em sRGB, alpha de acordo com a função do material. Desativar sRGB para ORM, AO e normal mesmo se o PNG contiver metadados de cor divergentes. ORM R/AO, G/Roughness, B/Metallic, AO dedicado conforme manifesto. Conservar densidade em m por repetição. Ajustar verde uma vez conforme a normal medida e o importador, com controle rasante. Usar Deferred Decal e dimensão do footprint quando aplicável |
| UI e skybox | SVG como master no Forge, PNG em UMG com transparência e dimensões conferidas. Verificar bordas `nine_slice` em amostra dedicada. Panorama LDR como fundo, com luz independente e teste da costura sob escala e mipmaps do Editor |

Vincular cada `.uasset` e versão ao recibo aprovado com hash do original, opções de importação, engine/plugin, autor/origem, licença, evidência e dependências de textura. Um manifesto versionado do pacote no projeto preserva os registros na reimportação. Cada importação deve reabrir os assets no consumidor, validar slots, cores, dimensões e relatório de erros, e permitir repetir sem criar cópias ou promover importação incompleta. O ensaio desta pesquisa ocorreu em Linux. O gate do Studio fica na rota normal do Unreal 5.9 em Windows x64/Ryzen 5 5500/16 GB/RX 580 8 GB 2048SP, com fixture autorizada antes dos jogos.

## 8. Agent Hub

O Hub pode publicar os metadados da capacidade e fazer recuperação seletiva das referências de consulta, com os recibos e a autorização já existentes. O Forge mantém ingestão, Asset Bank e decisões de materiais. O Studio mantém orquestração e verificação no consumidor. Reutilizar uma implementação de consulta por provedor, acionada pelo contrato em uso, com permissões distintas para ler metadados, gravar arquivo e importar no projeto. Usar IDs, licenças, opções e bytes no recibo compacto. Pinar pacote ou código revisado, linkar a origem da skill e reavaliar por versão. O inventário de capacidades do Hub admite registros de procedência sem instalação automática. [Governança do Hub](https://github.com/BloomRX/Lia-AgentHub/blob/0c9dd3ab92e8aee0d31cc30a162bbdddcad79217/docs/architecture/CENTRAL-CAPABILITY-GOVERNANCE.md) · [Execução supervisionada](https://github.com/BloomRX/Lia-AgentHub/blob/0c9dd3ab92e8aee0d31cc30a162bbdddcad79217/docs/architecture/SUPERVISED-EXECUTION-V1.md).

## 9. Relatos e Project Arcane

| Consumidor | Teste candidato pequeno |
|---|---|
| Relatos | Uma fixture de parede com decalque e uma superfície de madeira da amostra, ao lado de uma referência de escala. Conferir contraste e um ícone temporário em UMG pela rota do Studio. Reaproveitar autorização e aceites existentes em vez de abrir outra missão M2 |
| Project Arcane | Um prop e um painel de teste, com comparação de silhouette e legibilidade sob a direção artística do jogo. O material, decalque e fundo panorâmico também servem como candidatos para comparar convenções de escala, projeção e iluminação em uma cena autorizada |

Os jogos são consumidores dos componentes do ecossistema. A aprovação artística, a entrada no repositório de um jogo, o uso de distribuições e os gates de runtime ficam com os responsáveis. [Estado operacional dos produtos](../../audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11).

## 10. Reprodução limitada

Use uma pasta temporária fora do repositório, `curl`, Python 3 com Pillow/NumPy e Blender 4.3.2. O recibo fixado limita a reexecução aos mesmos arquivos. A aquisição faz cinco consultas de detalhe, contém uma lista fixa de papéis, limita arquivos a 12 MiB e o total a 32 MiB e interrompe a execução em erro HTTP. O download conserva os arquivos somente na pasta temporária. Para as CLIs, a verificação foi por tarballs npm 1.0.0 (SRI no recibo). Para Khronos, use o pacote oficial 2.0.0-dev.3.10 extraído localmente com SRI confrontado com o registro npm. [Tarball 3D](https://registry.npmjs.org/freegame3d/-/freegame3d-1.0.0.tgz) · [Tarball UI](https://registry.npmjs.org/freegameui/-/freegameui-1.0.0.tgz) · [Tarball Khronos](https://registry.npmjs.org/gltf-validator/-/gltf-validator-2.0.0-dev.3.10.tgz).

```sh
# Na raiz do Lia Research. Khronos deve apontar para o pacote oficial local já verificado.
study="$PWD/repositories/free-game-assets/poc"
sample_dir="$(mktemp -d)"
python3 -B "$study/acquire.py" "$sample_dir" --expected "$study/receipt.json" > "$sample_dir/downloads.json"
python3 -B "$study/quality.py" "$sample_dir" "$sample_dir/downloads.json" > "$sample_dir/quality.json"
blender --background --factory-startup --disable-autoexec --python-exit-code 1 \
  --python "$study/blender_probe.py" -- "$sample_dir" > "$sample_dir/blender.log"
node "$study/khronos.cjs" "$khronos_package" "$sample_dir/downloads/anime-axe-kit.glb"
python3 -B "$study/catalog_probe.py" "$PWD" "$sample_dir" "$sample_dir/downloads.json"
```

A rechecagem de sintaxe e tamanho usa a resposta do HTTP. O SHA-256 do provedor fica separado do SHA-256 observado. Em revisão nova ou retirada de um arquivo no serviço, interromper o replay, conferir o detalhe e fazer uma ficha de proveniência para a nova versão. Sem login, operação de escrita no provedor, pacote de terceiros publicado no Lia Research ou custo adicional.
