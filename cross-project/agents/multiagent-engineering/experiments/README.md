# Bancada de contratos · LR-CMP-008

Prova autoral, N1, Linux x86-64, Python 3.12.14, biblioteca padrão. Executado em 2026-12-15. Corpus construído antes da execução, com oráculos no [fixture](fixture.json) e resultados da primeira execução fixados em [JSON](results.json). Cada experimento compara o mesmo dado entre as três variantes. **A é um controle sintético inspirado em etapas existentes do Lia**, uma vez que os executores de produção e o Windows local não estão incluídos. As variantes B e C aplicam contratos selecionados durante a pesquisa. A prova mede consequências desses contratos para estes casos.

## Reprodução

Na raiz do Lia Research, executar:

```sh
python3 cross-project/agents/multiagent-engineering/experiments/probe.py
python3 cross-project/agents/multiagent-engineering/experiments/probe.py --metrics
```

A primeira saída é determinística. Na segunda, tempos e RSS dependem do SO e da máquina. O ensaio tem 7 subprocessos próprios, cada um escreve um journal em diretório temporário, sincroniza os bytes e encerra com código 19 antes do ack. O programa pai testa os três caminhos sobre os mesmos bytes. Nenhum executável nem código upstream participa. O SHA-256 do objeto canônico de resultados foi idêntico nas duas rodadas e está no JSON. Os hashes do script e do fixture também estão no resultado. [Script](probe.py) · [Resultados](results.json)

## Controle e tratamentos

| Experimento | A · controle | B · técnica isolada | C · composição |
|---|---|---|---|
| Contexto após seleção | Reenviar o subconjunto selecionado no turno. | Suprimir item cujo texto permaneceu igual, com reidratação após checkpoint. | Suprimir item cuja revisão e conteúdo permaneceram iguais, com reidratação após checkpoint. |
| Gates de qualidade | Gate de desenvolvimento com resultado de unidade preenchido pela fixture. | Mesmo gate mais contrato de campo público e verificação de preservação de rascunho. | B mais recibo do pacote associado à versão aprovada. |
| Retomada | Sem ack final, remeter à revisão. | Aceitar recibo de pacote compatível. Replay ingênuo sem deduplicação. | Validar pacote e recibos, exigir rótulo de rota presente, deduplicar o mesmo evento, bloquear colisão e isolar cauda incompleta. |

## Resultados observados

| Métrica | A | B | C |
|---|---:|---:|---:|
| Bytes JSON das regiões enviadas em 5 turnos | 2.217 | 1.252 | 1.383 |
| Referências entregues com revisão incorreta | 0 | 1 | 0 |
| Falhas detectadas de 7 injetadas | 1 | 5 | 7 |
| Falsos positivos nos 3 controles limpos | 0 | 0 | 0 |
| Casos de retomada com decisão esperada, de 7 | 4 | 4 | 7 |
| Registros contados nas 7 retomadas, incluindo replays | 0 | 10 | 3 |

Troca de pino com texto idêntico ficou invisível em B. C entregou 37,6% menos bytes que A nesta fixture e preservou a revisão em todos os turnos. A comparação de bytes inclui apenas o objeto serializado de regiões, sem custo do prompt, tokenizer, tool envelope nem contexto retido pelo runtime. Em C, caminhos públicos sintéticos e perda de rascunho foram detectados antes do gate de empacotamento. O recibo retirou duas lacunas: ausência de execução e execução do build errado. A prova de retomada diferenciou transição de desenvolvimento, identidade de rota ausente, perda de ack, cauda truncada, colisão de ID e reenvio idêntico. Os 3 registros de C correspondem a três casos independentes aceitos, uma ocorrência cada.

Primeira passada completa, com subidas de subprocesso, 212,658 ms de parede, 5,636 ms CPU do pai e 12.451.840 bytes de pico RSS do pai. O volume dos sete journals foi 1.613 bytes. São números agregados do ensaio, sem comparação de desempenho por variante. CPU/RAM dos filhos, VRAM, economia de tokens, custo por solução, qualidade de código produzido, retrabalho e necessidade de intervenção humana em uso real permanecem `not_reported`. A fixture executou com 0 intervenções, 0 chamadas de modelo e 0 de provedor. Houve duas execuções locais da bancada. [Resultados estruturados](results.json)

## Limites e próximo ensaio

Os casos exercitam um subconjunto construído e o identificador de artefato é uma string de fixture. Linhas de trabalho reais do Studio, Alethe, Hub e Forge exigem validações por tipo de dado, schemas, revisão de segurança e evidência de comportamento no ambiente Windows alvo. A bancada não exercita durabilidade frente a desligamento de hardware, corrida entre processos, provider, perfis de contas, Visual QA, RSS ocioso prolongado ou segurança de runtime. Runbooks e guias das referências serviram para identificar variações, sem replicar instruções upstream.

Em seguida, ensaio pareado no hardware alvo, com autorização própria se houver consumo de franquia. Congelar build, modelo, esforço, perfil, janela de cache, fixtures e limites por tarefa. Alternar a ordem A/B/C e usar revisão cega que marque regressão e falso positivo por risco. Separar gate determinístico de segunda leitura pelo modelo. Usar captura do pacote e mão humana nas tarefas visualmente ambíguas. Registrar reciclagem de processo, RAM/CPU, tamanho de disco, bytes de contexto e tokens efetivamente reportados antes de decidir sobre a adoção. Nenhuma homologação de Windows/RX 580 nesta rodada.

## Contraprova no leitor real do Agent Hub

A contraprova chama a implementação intacta de `read_contexts` no pin `c2676a94f06ab91e66135233f892f613389c45a6`. A usa o leitor em cada lista selecionada. B e C mantêm o leitor, os mesmos conteúdos e manifesto de integridade, variando apenas quais membros pedem por turno. As revisões finas dos itens são dados autorais do catálogo simulado. B e C são políticas de chamada da bancada, sem integração ao Hub. Foram dois runs com saída idêntica.

| Política | Leituras em lote | Membros lidos | Bytes UTF-8 retornados pelo leitor | Referência com revisão incorreta |
|---|---:|---:|---:|---:|
| A · contexto seletivo atual | 5 | 16 | 1.684 | 0 |
| B · supressão baseada no texto | 3 | 9 | 947 | 1 |
| C · revisão e texto | 4 | 10 | 1.047 | 0 |

C retornou 37,8% menos bytes de membros que A neste corpus. Esses bytes vêm do `totalBytes` do leitor, portanto diferem dos bytes JSON da prova sintética. A medida não inclui custo do manifesto, indexação, retenção no host, latência de rede, tokens nem confiabilidade em sessões reais. [Leitor do Hub pinado](https://github.com/BloomRX/Lia-AgentHub/blob/c2676a94f06ab91e66135233f892f613389c45a6/src/lia_agenthub/adapters/skill_consumer.py#L325-L358) · [Resultados](hub-results.json)

Para reproduzir, fazer checkout somente leitura desse SHA em um caminho descartável. Usar os cinco arquivos públicos de `src/lia_agenthub` que constam em `source_files` no [recibo](hub-results.json), sob a mesma árvore, sem materializar outros componentes. O script verifica seus hashes e cria os ZIPs sintéticos no diretório temporário. Com Python 3.12+, sem instalação adicional:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 cross-project/agents/multiagent-engineering/experiments/hub_probe.py /caminho/descartavel/src
```
