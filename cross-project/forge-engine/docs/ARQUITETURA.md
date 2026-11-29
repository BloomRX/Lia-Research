# Arquiteturas candidatas para o Lia Forge Engine

## O produto e seu primeiro teste

O Forge evolui para ter um motor de produção próprio. A prova de independência é criar, editar, validar e empacotar uma produção completa sem Blender, Krita, ComfyUI, serviços pagos ou Agent Hub instalados. Interoperabilidade continua disponível por arquivos ou adaptadores opcionais. O Studio consome ativos e pode abrir outros aplicativos por seus próprios mecanismos. O Desktop pode entregar preferências consentidas por um contrato restrito. O Hub pode descobrir e coordenar capacidades expostas. O Forge conserva sua autonomia e o projeto contém o contexto de produção.

O primeiro corte propõe encaixar uma capacidade nativa em um fluxo existente após o baseline do implementador. Medir equivalência das entradas e o custo da fronteira de execução antes de qualquer mudança de stack. O [encaminhamento de recuperação](RECUPERACAO.md) usa a pesquisa pública anterior e registra hipóteses a verificar.

## Núcleo e documentos

```mermaid
flowchart TD
  P["GUI, CLI, API e MCP"] --> C["Operações e autorização"]
  C --> D["Documentos e revisões"]
  C --> W["Avaliação e execução"]
  W --> R["Artefatos, avisos e provas"]
  R --> D
```

As quatro portas traduzem comandos para o mesmo contrato. O núcleo controla IDs, plano, autorização, dependências, execução, recibo e publicação da saída. Os renderizadores, solvers, decodificadores, provedores e codecs atendem contratos especializados. Cada porta pode aplicar restrições adicionais próprias de sua origem e retorna os mesmos erros funcionais. MCP descobre operações via schema e resultados estruturados, com artefatos referenciados por ID. Execução local usa as mesmas operações mesmo em máquina sem Hub, navegador ou servidor. APIs remotas em implantação futura exigem consentimento de exposição e limites próprios.

| Dado | Representação candidata | Resultado esperado no piloto |
| --- | --- | --- |
| Projeto | Manifesto versionado, identidade do projeto, convenções de espaço e tempo, guia visual/sonoro, referências aprovadas, política de exportação | A mesma intenção produz artefatos ligados, a partir de GUI e headless. |
| Identidade de asset | UUID ou ID estável, edição imutável identificada por hash, estado de revisão, relação tipada, origem e direitos. A identidade persiste entre exports. | Um personagem mantém os vínculos de cabelo, roupa, retraço, rig, expressão, sprite, som e VFX. |
| 2D | Árvore de camadas e grupos, caminhos vetoriais, tiles raster, âncoras, máscaras, fontes e operações não destrutivas | Edição reabre com pixels, camada, transformações e resolução preservados. |
| Cena 3D | Nós, instâncias, espaço local, geometria base e avaliada, skeleton, UV e materiais. Malha, grafo e simulação armazenam blocos tipados. | Trocar backend conserva convenções, IDs, material e validação geométrica. |
| Movimento, VFX e SFX | Clipes e curvas especializadas, timeline racional, portas e eventos semânticos. Cada domínio declara interpolação, duração, repetição e bake. | Um evento liga partículas, pose e início do WAV sem arredondamento cumulativo. |
| Artefatos e mídia | Conteúdo por hash, derivação, tamanho, tipo, consumidor, licença, avisos e evidência. Prévia e export têm perfis separados. | O consumidor identifica o artefato correto. Export alternativo exige estado próprio. |
| Extensões | Manifesto por operação, schema de parâmetros, descrição das permissões, versões de compatibilidade e capacidade opcional | A mesma extensão cria uma operação utilizável manualmente, por workflow, MCP e lote. |

O projeto vincula documentos especializados. A API usa IDs e referências com escopo, revisão e propriedade explícitos, por exemplo edição exata de uma textura ou referência à revisão de cabelo aprovada. Dependências tipadas como utiliza, deriva, referencia e publica determinam o que precisa ser reavaliado. Uma mudança de cor pode invalidar material, thumbnail e sprites, e conservar a malha. Uma alteração estrutural pode marcar rig, clipes e export alternativo para revisão. Uma derivação nova preserva os resultados aprovados anteriores. Compartilhar entre projetos exige licença e vínculo de revisão fixos. O esquema de cena toma o OpenUSD como referência para layers e composição, com adoção do formato condicionada a uma prova de round-trip. GLB é perfil de distribuição, MaterialX descreve redes de materiais e OpenTimelineIO fica como candidato de intercâmbio editorial. [OpenUSD](https://openusd.org/release/intro.html) · [glTF](https://registry.khronos.org/glTF/) · [MaterialX](https://materialx.org/) · [OpenTimelineIO](https://opentimelineio.readthedocs.io/).

## Edição manual, agentes e estado

- **Preview interativo.** Mouse, toque e caneta escrevem uma sessão editável com transação de gesto, seleção e snapping. Prévia usa dados locais enquanto o gesto está aberto. Commit aplica delta ao documento com revisão esperada. Run pesado apresenta prévia progressiva, pode ser cancelado e publica só ao concluir.
- **Undo/redo.** Unidade atômica agrupa alterações relacionadas. Guarda payload inverso ou ponteiro de revisão conforme o tipo de operação. A volta atravessa edição de documento, e efeitos externos no mundo recebem tratamento próprio. Histórico de receitas, migração e execução permite reabrir a sessão sem perder o aceite.
- **Concorrência.** Alterações manuais e de agente se originam de revisões rastreáveis. Commits concorrentes com áreas diferentes podem ser combinados por regras verificadas. Edições conflitantes criam variante ou pedem revisão com diff. Uma prévia obsoleta deixa visível o motivo. Nada de sobrescrever aprovação quando assíncrono termina.
- **Entrada profissional.** Testar pressão, tilt, taxa de amostragem em Windows, mapeamento de atalhos, captura de ponteiro, foco e acessibilidade de teclado. Design Foundation/Stitch conduz decisões de UI. A engenharia fornece os dados de ação, progresso, unidades, warnings, hold/recover e comparação visual. [Pointer Events](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent) · [Qt Undo Framework](https://doc.qt.io/qt-6/qundostack.html).
- **IA.** O núcleo abre vistas estruturadas por seleção, região e permissão com imagem, part IDs, pose, profundidade e grafo de dependências. Receitas aprovadas entram como referências de leitura. A IA sugere plano, parâmetros e correção. O núcleo valida schema, rights e baseRevision antes de aplicar. Modelos locais e remotos são provedores opcionais com capacidades explícitas. Envio remoto tem seleção, custo, destino, consentimento e retenção. Contexto importado do Desktop é o conjunto mínimo autorizado de preferências, sem acesso à memória privada ou ao histórico de conversa.

## Operações e extensibilidade

Uma operação declara ID/versionamento, entrada e saída, custo estimável, versão de modelo, capacidade, efeitos, dados acessados e estratégia de cancelamento. O plano indica revisões e dependências. O dispatcher reserva orçamento previamente, registra o estado antes do primeiro efeito e dá um recibo por operação. Worker devolve resultado e prova no lugar de histórico completo. O núcleo aplica transações curtas, diferencia cancelado, falhou, sucesso parcial e efeito incerto, e só reexecuta trabalho idempotente ou com confirmação do destino.

Para plugins, começar com receitas e grafo declarativos sobre allowlist de operações, registro de ferramentas com schemas e exemplos sintéticos, sem execução arbitrária em processo. P2 permite workers CLI/processo com parâmetros estruturados, acesso concedido por pasta, rede recusada por padrão, memória/tempo e cancelamento. WASM/WASI é candidato para algoritmos apropriados e exige limites de memória, CPU e importações; GPU e bins nativos podem exigir fronteira própria. Plugin nativo in-process aumenta impacto de crash e direitos de atualização. O perfil do instalador mantém lista de materiais e licenças independente das capacidades detectadas. Nenhum marketplace faz parte do piloto. [Wasmtime](https://docs.wasmtime.dev/security.html) · [MCP Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools).

## Alternativas de stack

A liberdade de stack é parte da investigação. A tabela traz hipóteses de engenharia e portas para medição. A prova Python valida a separação funcional e os invariantes. Ela não seleciona uma stack nem compara anos de manutenção.

| Alternativa | Estrutura, distribuição e integração | Vantagens e custos | Gate para avançar |
| --- | --- | --- | --- |
| A. TypeScript compartilhado no Forge, com workers opcionais C++/Rust/WASM | A operação de domínio se encaixa no serviço que o implementador validar. Mídia pesada cruza IPC binária ou arquivos por hash. Node CLI e as demais portas compartilham operações. Prevê avaliar compatibilidade com o instalador em uso. Electron depende de licenças/avisos de Chromium e dependências. | Menor custo de transição e maior reuso. Parse, cópia e vida útil de buffers entre JS e binários precisam limite. WASM e workers ajudam na portabilidade, SDKs nativos podem ampliar matriz de builds. | Executar snapshot real de 2D/export e 3D nativo na máquina alvo. Provar paridade de portas, volume real do IPC e recuperação após interromper worker. |
| B. Núcleo Rust com UI atual e workers especializados | Comandos/IDs e persistência em núcleo nativo, futura GPU wgpu e superfície Node/CLI por IPC local ou FFI bem definida. WASM onde o pipeline permite. Revisar licenças cargo e artefatos da cadeia. | Bom controle de memória e concorrência. A migração de regras pode duplicar lógica por um período, e Rust precisa de cobertura para DSP/cor/simulação. FFI exige ownership, versionamento e profiling. | Um backend trocável faz a mesma receita e formatos da A. Medir latência de startup, throughput de lote e diagnósticos de Windows. |
| C. Núcleo C++20 com UI existente ou bindings e serviços especializados | Biblioteca/worker C++ com bibliotecas de geometria, simulação, cor e DSP e API de dados. Empacotar toolchains, arquitetura e dependências opcionais com SBOM. | Ampla oferta de bibliotecas maduras e integração direta de GPU/DSP. ABI, crashes, alocação, licenças por dependência e manutenção cross-platform mais custosos. | Isolar um kernel de 3D/áudio que esteja fora dos limites da A. Comparar distribuição, diagnóstico, compatibilidade e equipe antes de mover domínio. |
| D. TypeScript/WebGPU em arquitetura de uma linguagem, CPU auxiliar em JS/WASM | Compartilha código em desktop e navegador. GPU usa WebGPU quando disponível. O pacote básico exige apenas runtime distribuído. | Iteração visual e acesso a Three.js. Nem toda máquina tem adapter WebGPU usável e projetos de alta complexidade estouram heap ou JS CPU. API do navegador pode limitar filesystem e processamento crítico. | Rodar fallback e render native CPU nos três perfis. Só considerar como núcleo único se bater os mesmos budgets e suporte de formatos. |
| E. Python como orquestrador de pesquisa e adapters | Python auxilia ensaios de geometria, imagem e ML. A prova funciona com biblioteca padrão. Deploy como worker no produto é opcional e requer pacote/dep auditados. | Prototipagem rápida, ecossistema científico amplo. GIL/IPC, cold start, ABI de wheels e capacidade realtime exigem medição. | Manter em ferramenta experimental salvo fluxo que pede bibliotecas Python e atende custo operacional. |

Como ponto de partida para teste, manter **A como referência de integração e B/C como backends comparáveis**. D é uma alternativa para preview e projetos de menor custo. A produção exige comprovar paridade de comportamento entre MCP, CLI e demais entradas. Um núcleo único pode ter implementações internas especializadas sem impor um formato universal. A escolha de linguagem para uma operação pesada depende dos pares medidos, do suporte ao driver alvo e da licença do pacote entregue. [Fundamentos gráficos](FUNDAMENTOS-GRAFICOS.md) · [Física e áudio](FISICA-ANIMACAO-AUDIO.md).

## Desempenho e falha

CPU produz geometria básica, render de prévia simples, composição e SFX mesmo sem adapter GPU. Detectar níveis de recursos, memória e driver para escolher Vulkan, D3D12, WebGPU via um backend selecionado ou CPU. Tarefas pesadas processam tiles, LODs, batches e cachês, com limites de VRAM e RAM. Nenhum dispatcher cria workers ilimitados. Cache separa artefato aprovado de descarte, inclui schema, backend e perfil no identificador e deduplica somente operações de equivalência documentada. Telemetria separa tempo interativo, compute, I/O, consumo confirmado do provedor, falhas e reutilização. Preservar alertas e logs por referência. Uma prévia usa aproximação declarada, e o export verifica valores finais.

Persistência pode usar banco local como índice e blob/arquivo como mídia. SQLite WAL é candidato para escrita local com controle de versão e escritor serializado. Conteúdo referenciado precisa de commit transacional, verificação de arquivo, revisão ao reabrir, backup e migração reversível. Medir pasta local Windows e conflitos de sincronização pelo fluxo escolhido. [SQLite WAL](https://www.sqlite.org/wal.html) · [Protocolo Windows](WINDOWS.md).
