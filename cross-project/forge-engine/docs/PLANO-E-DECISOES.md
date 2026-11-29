# Plano incremental e painel de decisões do Forge Engine

**Parecer de pesquisa.** As prioridades abaixo dependem de aceite do proprietário. Nenhum produto recebeu implementação no decorrer desta missão. A referência de continuidade é o [checkpoint 50134d9 do Lia Research](https://github.com/BloomRX/Lia-Research/commit/50134d91c2b043465b19dd28c75e6e5004dfbe71).

## Sequência de entregas

| Marco e dependências | Entrega demonstrável | Gate de avanço |
| --- | --- | --- |
| M0. Antes de desenhar a migração | Congelar contratos reais da revisão alvo e hashes de fixtures, identificar entrada normal das quatro portas, validar caminhos e direitos atuais do Forge. Arquivar resultados R06 e currículos de teste sem importar assets. | Baseline reproduzido no Windows por operação, com erros, presets, IDs, paths, backup, arquivos e runtime identificados. Qualquer falha preexistente aparece em linha própria. |
| M1. Depois do baseline e da decisão de arquitetura inicial | Introduzir contrato compartilhado de operação e primeiro backend nativo opt-in. Produzir o Kit Sinalizador pelo núcleo do Forge com edição manual real e CLI headless. GUI, MCP e API usam o mesmo serviço e estado. | Abrir, editar, exportar e reabrir sem runtimes externos de produção; um ID liga GLB, atlas e SFX; comparação de metodologias e warnings no histórico; migração reversível por fixture; pacote aceito pelo Studio. |
| M2. Depois de M1 e dos perfis mínimos de desempenho | Documentos editáveis 2D/3D, operações topológicas robustas, compositor nativo, commit por gesto, preview incremental e SDK de receitas declarativas. | Corpus de snapshots, pressão por caneta, desfazer/refazer, alteração concorrente manual/agente e round-trip editável. Rodar software e GPU no Windows. |
| M3. Depois da convenção de tempo e do perfil de export | Timelines especializadas com eventos comuns, materiais e color management, rig, movimento, física secundária, VFX e SFX em artefatos interoperáveis. | Erro temporal e espacial dentro das tolerâncias, invariantes de contato/deformação, mix sem clipping e inspeção no consumidor. FPS de preview e bake são medidos separadamente. |
| M4. Depois de estabelecidos segurança, rights e fallback | Provedores generativos opcionais, edição semântica permitida, reconstrução condicionada, escalabilidade de GPU, maior cobertura artística e de formatos. | Dados consentidos, custo observável, referência versionada, erros e divergências preservados. Saída de qualidade artística depende de revisão humana. |

Partes paralelizáveis após M0 incluem testes de migração com snapshot, compositor/raster, geometria/UV, tempo/física/DSP, leitores especializados e harness de comparação. Cada frente escreve um contrato e seus testes sob propriedade de um responsável. Finanças de licença e revisão de distribuição acompanham a seleção de componentes. GUI e Design Foundation podem testar interação com fixtures e modelos de estados sem depender da entrega de todos os kernels. A fronteira de tempo e os identificadores publicados precisam ser decididos antes de combinar projetos. [Mapa de capacidades e projetos](MAPA-CAPACIDADES.md).

## Migração gradual e distribuição

1. Versionar a leitura do schema atual e persistir uma cópia autocontida de recuperação. Inventariar saídas, referência, direitos, formatos, callbacks e ações de histórico. Conteúdos aprovados, incluindo revisões antigas, são imutáveis.
2. Incluir o manifesto de capacidade compartilhado em um fluxo estreito e manter o caminho existente para os demais. As duas rotas usam fixture comum. Compare parâmetros, resultados, falhas, direitos, ordem de eventos e recibos antes de promover.
3. Introduzir conversores explícitos leitor antigo → representação tipada → export compatível. Escrever e verificar em staging. Publicar nova revisão quando o índice e os hashes batem. Dados que exigem o app antigo têm um estado detectável. Testar downgrade por cópia e explicitar o que é preservado em cada direção.
4. Empacotar runtime do núcleo junto do instalador existente. Add-ons e modelo local são componentes opcionais que declaram versão mínima, ABI, licença, memória e target. SBOM, avisos e hashes validam atualizações assinadas ou com integridade verificada. Atualização do formato de projeto tem backup e migração por versão.
5. Acrescentar supervisão de workers e rollout de compatibilidade. A primeira distribuição usa a política do Forge validada. Automatizar testes de instalação limpa, upgrade sobre projeto antigo, interrupção, side-by-side em modo de teste e restaurar o backup.
6. Retirar um backend antigo apenas após prova de cobertura, migração, export de escape e aprovação formal. Os fluxos de usuário com Blender e ferramentas opcionais podem coexistir.

## Painel para a decisão humana

| Decisão | Opções delimitadas | Recomendação e evidência que pode mudá-la |
| --- | --- | --- |
| Primeiro corte | Refatorar tudo primeiro, ou oferecer um backend experimental atrás do fluxo existente | Backend existente + opt-in e paridade. A consolidação pública favorece evolução de capacidades existentes. O baseline técnico verifica o reuso na revisão-alvo. Uma limitação estrutural reproduzida de IPC, tempo ou dados pode justificar extração de partes. |
| Stack | TS com workers, núcleo Rust, núcleo C++, stack WebGPU principalmente TS | Autorizar experimento comparativo A/B/C de uma receita, usando a variante TS como referência de integração, sem escolher stack definitiva. Rejeitar hipótese incapaz de funcionar com CPU e drivers alvo. |
| Propriedade estratégica | Código próprio onde diferencia o Forge, bibliotecas incorporadas, provedores opcionais | Priorizar identidade, receitas, transações, comparação, direção artística, QA e workflow próprio. Usar libs maduras de booleana, UV, otimização, codecs e solver conforme gates e direitos. |
| Perfil GPU | WebGPU quando suportado, wgpu nativo, backend específico, CPU básico | Garantir CPU funcional. Pilotar wgpu/Three.js por funções. Escolher adapter e nível por recursos detectados, com log e fallback explícitos. Sem homologar RX 580 com GPU de outra máquina. |
| Arte dos pilotos | Sinalizador original, conjunto 2D, cenário procedural, avatar Lia | Começar pelo sinalizador. O avatar usa fichas oficiais autorizadas e aprovação humana em ambiente próprio. O resultado sintético não serve como aceite artístico. |
| Extensibilidade | Operações declarativas, plugins WASM isolados, plugins nativos | Primeiro receitas parametrizadas. Autorizar extensões executáveis só quando as permissões, limites, cancelamento e recuperação estiverem cobertos. |
| Aquisição e distribuição | Libs abertas, plugin do usuário, provedor remoto | Separar código, partes vendorizadas, modelos/pesos, autoria de assets e oferta de serviço. Projetos Fair Source, source-available e formatos binários têm gates específicos. Um serviço externo é opcional e consentido. |
| Expansões | Música, voz, vídeo editorial e composição cinematográfica avançada | Preservar extensão de timeline e formato. Adiar produção integral até decisão sobre escopo, licença, hardware e benefício. |

## Handoff para Codex Principal

**Pré-requisito para alterar produto: decisão humana do primeiro piloto.** O reprodutor desta missão pode ser executado isoladamente. O guia de handoff pede que o Principal compare o baseline real e teste o caminho normal antes de adicionar componentes.

- Sobre a revisão real do Forge, encontre as rotas de ativos, execução e render já usadas pelo produto. Faça teste de paridade de projeto/resultado, permissões, cancelamento e recibos em CLI, GUI, API e MCP stdio. Localize eventuais divergências do MCP e avalie um chamador comum por capacidade. Preserve schema e todos os fluxos antigos reconhecidos.
- Instale a prova somente em área isolada. Execute a recipe nativa com dois perfis de geometria e eventos, valide GLB, spritesheet e WAV de forma independente e teste o pacote no Studio. Registre padrões de falha observados, compatibilidade de cache e envelope. Se a prova não transferir, registre o método útil e mantenha a implementação como experimental.
- Para o Design Foundation e o Stitch, entregar inventário de estados (ready, tarefa progressiva, cancelando, concluída, parcial, conflito, falta de direitos), contratos de edição de precisão, atalhos e retorno da validação. Os designers definem navegação, visual, foco, menus e apresentação. Use o design system vigente e fixtures sintéticas no planejamento; as fichas oficiais entram conforme autorização.
- Para agentes e Hub, gerar descrição/JSON Schema seletivos, com referência de versão, parâmetros, licença, exemplos e efeitos. Testar escopo, trabalho em lote, percurso offline e opção explícita para gravar preferências. Para Desktop, testar que preferências ausentes, vencidas ou recusadas preservam a função e o conteúdo aprovados.

[Arquitetura](ARQUITETURA.md) · [Recuperação](RECUPERACAO.md) · [Protocolo Windows](WINDOWS.md) · [Provas](../experiments/integrated/README.md).
