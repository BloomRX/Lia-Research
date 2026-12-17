# Reauditoria integral de upstreams Lia · 16/12/2026

| Campo | Registro |
|---|---|
| Corte | 16/12 em Brasília, 17/12 UTC. O HEAD da matriz e o horário do checkpoint do monitor são observações separadas. |
| Base | Research main 89758bc, catálogo de 93 fichas, PRs abertas #16–28 e inventários, matrizes e radares referenciados nesses pinos. |
| Checkpoints anteriores | [PR #17 · upstreams e companions](https://github.com/BloomRX/Lia-Research/pull/17) · [PR #22 · Alethe](https://github.com/BloomRX/Lia-Research/pull/22) · [PR #27 · GameDev](https://github.com/BloomRX/Lia-Research/pull/27) |
| Estado | Coleta de metadados e inspeção focal. Nenhuma atualização ou adoção em produto. |
| Rastreabilidade | [Matriz por fonte](../../data/inventory/upstream-matrix-2026-12-16.tsv) · [Associações fonte/pino/ficha](../../data/inventory/upstream-crosswalk-2026-12-16.tsv) · [PRs abertas e heads](../../data/inventory/upstream-open-prs-2026-12-16.tsv) · [Advisories públicos](../../data/inventory/upstream-public-advisories-2026-12-16.tsv) |
| Continuidade | [Mecanismo diário e semanal](MONITORAMENTO.md) · [Lista de monitoramento GitHub](../../data/inventory/upstream-watch-targets.tsv) |
| Handoff | [Desktop e companheiros](DESKTOP.md) · [Studio, Hub e Alethe](STUDIO-HUB-ALETHE.md) · [Forge e Avatar](FORGE-AVATAR.md) |

O [adendo de 17/12](ADENDO-2026-12-17.md) acrescenta oito fontes, usando o mesmo monitor e em checkpoint separado. O [adendo P0 echan](ADENDO-ECHAN-2026-12-17.md) acrescenta quatro alvos para companhia e interoperabilidade 2D. As contagens abaixo preservam o corte inicial.

## Cobertura real

| Medida | Contagem e interpretação |
|---|---|
| Identificadas | **588 fontes canônicas**, com 401 repositórios GitHub, 24 fontes de pesos, 103 páginas oficiais, 59 referências de evidência e 1 registro de paisagem. |
| Verificadas no canal próprio | **522**, sendo 397 HEADs GitHub, 24 pesos com metadados públicos e 101 URLs com resposta HTTP 2xx/3xx. |
| Com mudança frente a uma base comparável | **135** fontes Git/weights. Inclui avanços confirmados e diferenças entre observação e pino. A coluna de comparação indica quando o histórico diverge. |
| Com base comparável e sem mudança | **197** fontes Git/weights. Outras **89** fontes verificadas nesse recorte têm HEAD/SHA, mas faltou base para medir movimento. |
| Inacessíveis na coleta | **64**, incluindo URLs de evidência e páginas protegidas. **1** repositório respondeu sem HEAD utilizável. Paisagem tem status próprio. |
| Canais e análise | **197** releases estáveis observadas; **67** fontes com pré-release na janela; **10** trocas de release frente a checkpoint conhecido. **287** comparações frente ao pino da ficha, incluindo zero para pino coincidente; **186** frente a observações anteriores; **309** fontes têm pelo menos um dos dois recortes. **31** fontes com HEAD ligado diretamente à análise focal. |
| Segurança | Janela de advisories públicos respondida para **397** repos. O arquivo preserva o aviso, severidade e data; a aplicação depende da versão instalada. |

O [checkpoint operacional](../../data/inventory/upstream-checkpoint-2026-12-16.json) contém 401 consultas GitHub da lista inicial. A medição foi posterior à observação da matriz. Um objeto público sem HEAD permanece distinguível no payload.

A unidade da matriz é uma fonte canônica. Repositórios com o mesmo ID são reunidos e monorepos ocupam uma linha de repositório; releases de pacote citadas nas fichas mantêm escopo de pacote. Renomeações e aliases permanecem rastreáveis. Forks mantêm identidade e parent próprios. Pesos são objetos distintos do código. Páginas, posts e evidências históricas têm canais separados. O último compare e os pinos alternativos podem ser revisitados na associação por ficha.

Incluímos cada ficha principal e os objetos nominais identificados nas PRs, nas matrizes de modelos, no radar Avatar e nos inventários técnicos. Os censos antigos de organizações publicavam totais e apenas parte dos integrantes; a cauda sem nomes históricos fica representada pelo objeto de paisagem, sem inferir sua composição na data atual. Links incidentais de dependências, exemplos ou perfis não viram automaticamente um novo upstream.

**Como ler as colunas.** SHA observado, SHA usado na comparação, origem do pino, release estável, pré-release e amostra de tags têm campos distintos. Atraso Git vem de compare e preserva ahead/behind, inclusive em divergência. Contagem de releases só é preenchida quando a versão conhecida e a estável caem na janela com semântica compatível; vazio significa indeterminado. Releases de modelos em Hugging Face usam SHA, data e metadado de licença sem download de peso. A verificação HEAD de página confirma acessibilidade do endpoint. Ela não demonstra mudança de plano, termos ou versão. Retorno 404, página protegida e repositório sem HEAD não provam descontinuação.

**Licença, dependências e segurança.** O sinal de licença API serve para triagem. A lista de arquivos do compare sinaliza mudanças em licenças, dependências, notas, CLI/MCP/Skills e tem janela truncável. Parecer por componente e impacto só avançam com leitura de fontes, como nas fichas focais. A consulta de advisories usa até 15 entradas públicas por projeto. Ela não cobre advisories privados, dependências transitivas ou todas as CVEs. Os campos P0–P3 indicam urgência de triagem e ficam separados das recomendações já registradas no catálogo. Sem adoção verificada, a coluna diz NAO_VERIFICADO.

## Ranking para a coordenação Claude

| Ordem | Prioridade, dono e evidência | Próximo gate |
|---|---|---|
| 1 | **P0 · Forge/Hub · MaterialX, rembg e mcpvault.** Avisos públicos atingem MaterialX até 1.39.5, rembg antes de 2.0.82 e mcpvault até 0.18.6 no aviso conferido. Respectivos fixes são 1.39.6, 2.0.82 e 0.18.7. Nenhuma exposição em produto foi confirmada. [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX/security/advisories/GHSA-qvf4-x3cp-jwhp) · [rembg](https://github.com/danielgatis/rembg/security/advisories/GHSA-5xrj-892h-hqc3) · [mcpvault](https://github.com/bitbonsai/mcpvault/security/advisories/GHSA-2rq3-fph9-7r5q) | Conciliar versão efetivamente distribuída ou executada, inclusive pacote transitivo e cache de ferramentas. Se presente no intervalo, levar ao dono para decisão. Gate documental agora, sem instalação ou reprodução de falha. |
| 2 | **P0 · Studio/Alethe · retomada, uso e autoridade.** DeerFlow separa retomada recusada de run confirmado e valida cache por chamada. Alethe está no mesmo pino pós-v24 da #22, com v19 na linhagem Lia. [Ficha](STUDIO-HUB-ALETHE.md) | Aplicar as fixtures de admissão negada, ACK perdido, identidade divergente e cache anômalo ao contrato já existente. Preservar heavy.lock, atribuição MIT e as guardas da Lia. V24 e migração Conductor aguardam decisão. |
| 3 | **P0 · Desktop · fala interrompida e autonomia.** AIRI v0.16.2 é pré-release, com consentimento e origem por ação. Pipecat tem recibo de prefixo de áudio em um adaptador para cancelamento. [Ficha](DESKTOP.md) | Testar um ID de turno em voz, legenda, visema e histórico. Injetar atraso, nova receita e reentrada. Guardar apenas prefixo com prova de playout. Usar Kokoro e fixtures locais. |
| 4 | **P0 · Hub · aprovar direitos e provar o contexto entregue.** SkillEvaluator corrigiu falso grant CC0 em texto MIT e separou uso/evitação de Skill no Tier 3. [Ficha](STUDIO-HUB-ALETHE.md) | Adotar casos negativos no validador existente. Cruzar licença do arquivo, direitos de payload, revisão e autorização no host. No branch candidato do Hub em 66bbb8e, a referência obrigatória continua com falha fechada enquanto o atesto de entrega está ausente. |
| 5 | **P1 · Forge/Avatar · oclusão 2D, export VRM e QA.** Live2D Forge tem K2D2 e oclusão no HEAD; Mesh Avatar Studio 0.11.0 e three-vrm 3.6.1 têm recortes próprios. [Ficha](FORGE-AVATAR.md) | Aplicar negativos de máscara e comparação de frames em fixture própria. Para VRM, distinguir correção publicada de alteração posterior à tag. Provar uma exportação real no Stage e no adaptador Avatar. Nenhuma mudança no piloto 03–07 ou no C2/C3. |
| 6 | **P1 · Desktop/Studio · memória e recuperação seletivas.** ai-memory e GBrain dão oráculos de dedup temporal, expiração, conflitos e paths Windows; JCode tem ownership de helpers Unix. [Desktop](DESKTOP.md) · [Studio](STUDIO-HUB-ALETHE.md) | Fixtures de nota expirada, caminho inválido, conteúdo atrasado e troca de posse; manter escopos de memória e comprovantes de leitura. Os resultados Unix não cobrem o Windows. |
| 7 | **P1 · Design Foundation e Research · evidência de revisão.** GameDev SkillEvaluator, img2threejs e Three.js mostram recibos por estado, roteamento mínimo e o caso de múltiplos ângulos rotulados com o mesmo arquivo. [Radar e delta](https://github.com/BloomRX/Lia-Research/pull/27) | Vincular tela, viewport, pose/câmera, SHA do build e PNG ao aceite. Reutilizar F01 e o fluxo Design Foundation. Separar estado de UI, cobertura efetiva e métricas de custo. |
| 8 | **P2/P3 · Catálogo e runtime.** Curadorias, HEADs sem ganho comprovado, Irodori japonês/CUDA opt-in e rotas WebGPU sem medição na RX 580. [Desktop](DESKTOP.md) · [Protocolo F01](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md) | Manter pins e baseline CPU/WebGL2. Subir prioridade por dependência realmente adotada, aviso aplicável ou ensaio específico. |

## Capacidades internas com risco de retrabalho

- **Retomada e contador por provedor.** O upstream pós-v24 cobre parte de retomada e deltas, conforme a #22. A fila Alethe da #75 conserva autoridade de tentativa, recursos e recibo; Studio conserva o trabalho e autorização por projeto. Gate comum antes de duplicar.
- **Memória e State Tree.** Os upstreams oferecem contratos de evento, relógio, escopo, visibilidade e dedup, com partes específicas de jogo ou serviço. Desktop é dono da memória pessoal, personalidade e experiência. State Tree entra como forma de estruturar estados e prioridade da interação existente. Hub distribui capacidades e atesta entrega. Research indexa evidência e Design Foundation preserva UI e critérios. Um armazenamento global novo não foi justificado.
- **Composição e render Avatar.** Extrair oráculos de oclusão e compatibilidade. Forge mantém autoria e exportação. Avatar mantém avaliação/runtime, Stage e Waifu consomem. Priorizar o gate 2D real e a expressão VRM oficial sobre outra pipeline paralela.
- **Revisão e contexto.** Converter instruções repetidas em um teste de rejeição e um recibo determinístico. Reusar as Skills canônicas de orquestração, retomada e revisão de evidências, preservando os checkpoints históricos. Nenhuma comparação de bytes foi promovida a economia medida de tokens.

## Evidência e encerramento

Os recortes focais anexos registram pinos e diffs. Os demais objetos permanecem com triagem e janela de atualização explícitas. A revisão não conferiu manualmente todos os changelogs, não executou upstreams, não mediu Windows/RX 580 e não alterou produtos. O monitor foi validado com fixtures e chamadas públicas de metadados. Modelo, esforço, tokens e duração total da pesquisa: not_reported. O handoff consiste no ranking, nos negativos sugeridos e no procedimento de monitoramento. A coordenação decide quais gates executar. Revisão independente documental aprovada, com conferência de 588 fontes, 811 associações, 401 alvos GitHub, hashes do checkpoint, tratamento de respostas parciais e separação entre revisão e adoção.
