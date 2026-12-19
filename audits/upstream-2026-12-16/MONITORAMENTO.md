# Monitoramento de upstreams · procedimento incremental

O Research mantém o monitor. Cada produto informa os pinos efetivamente instalados e verifica se um alerta é aplicável. O watcher registra observações. Revisão de conteúdo e adoção são decisões posteriores.

- **Observado:** checkpoint com UTC, identidade, commit, canal de release e resultado do acesso.
- **Analisado:** leitura focal do diff, licença, changelog, dependências e requisitos. Preservar o pino anterior e seu resultado.
- **Adotado:** versão ou hash em lock, pacote, configuração ou recibo do produto. Credenciais, modelos, pesos e assets seguem escopos próprios.

| Ritmo proposto | Cobertura | Saída |
|---|---|---|
| **Diária** | Dependências efetivamente instaladas e P0 pendentes. Começar com Alethe, AIRI, three-vrm, SkillEvaluator, MaterialX e DeerFlow, revendo a lista a cada mudança de dependência. | Checkpoint pequeno e fila de alertas sobre HEAD, release, licença, archive/disabled e advisories públicos do conjunto crítico. |
| **Semanal** | Catálogo GitHub completo e seus nomes resolvidos. Completar pelos canais oficiais de pacotes, pesos e páginas versionadas. | Matriz incremental e números de inacessibilidade. Página sem versionamento gera apenas observação de disponibilidade. |
| **Por alerta** | Compare, release, licença ou advisory da mudança relevante contra o pino estudado e o executado. | Recibo com evidência, prioridade, risco, teste mínimo e produto dono. |

O subcomando snapshot mantém o modo legado do check_upstream.py e faz lotes GitHub, com fallback REST controlado, tags amostradas e checkpoints JSON exclusivos com o SHA do input e do predecessor. Pushed-at sozinho preserva telemetria e recebe analysis_signal=false. HEAD novo sinaliza triagem mecânica; a próxima etapa classifica paths, versão e impacto antes de usar IA. Metadado ausente em resposta parcial não é remoção. Licença, release, mudança de branch, estado de manutenção e aviso aplicável vão à revisão. Sem alerta material, encerrar o ciclo sem agente de IA.

O ciclo periódico de registros de pacotes, Hugging Face, sites e advisories ainda exige adaptadores ou chamadas oficiais explícitas. A reauditoria desta rodada obteve metadados dessas fontes em lote separado. A janela GitHub é de 24 releases por repositório, com cobertura explícita. Tags entre HEAD e release podem ter canais distintos. O retorno 1 significa checkpoint gravado com lacunas. Retry respeita rate limit e preserva o checkpoint íntegro. Sem instalação, atualização automática, execução de código externo ou schedule ativado.

## Reproduzir em checkout autorizado

Iniciar dois históricos, diário e semanal. O comando abaixo usa o [checkpoint inicial](../../data/inventory/upstream-checkpoint-2026-12-16.json). Um filtro diário usa a parte correspondente do checkpoint semanal para iniciar. Cada ciclo seguinte compara com o anterior do mesmo escopo.

```sh
python3 tools/check_upstream.py snapshot --input data/inventory/upstream-watch-targets.tsv \
  --previous data/inventory/upstream-checkpoint-2026-12-16.json --output daily-next.json \
  --critical moeru-ai/airi --critical Kc1t/alethe-orchestrate-skill \
  --critical pixiv/three-vrm --critical NVIDIA/SkillEvaluator \
  --critical AcademySoftwareFoundation/MaterialX --critical bytedance/deer-flow

python3 tools/check_upstream.py snapshot --input data/inventory/upstream-watch-targets.tsv \
  --previous data/inventory/upstream-checkpoint-2026-12-16.json --output weekly-next.json
```

Revisar changes com analysis_signal=true. Guardar o último checkpoint íntegro, o checkpoint de incidentes e os agregados semanais. Se mudança afetar produto, conferir pino ou checksum do pacote efetivo e definir o teste mínimo, inclusive Windows/AMD quando aplicável. Alterações em ferramentas que acessam dados privados mantêm grants e validação do host. A política diária/semanal é recomendação de operação, com ativação posterior.

## Adendo de 2026-12-17

As oito fontes do [adendo](ADENDO-2026-12-17.md) usam o mesmo arquivo de alvos, agora com 409 entradas. O [checkpoint parcial](../../data/inventory/upstream-checkpoint-2026-12-17-addendum.json) registra somente os oito itens novos. A próxima rodada semanal usa o checkpoint integral de 16/12 como predecessor até existir um checkpoint integral mais recente. Hindsight, Context Mode e OpenSky são os três P0 candidatos ao escopo diário, quando o ciclo for agendado.

## Adendo echan de 2026-12-17

O [adendo de companhia e interoperabilidade](ADENDO-ECHAN-2026-12-17.md) usa a mesma lista do watcher, agora com 413 alvos. O [suplemento echan](../../data/inventory/upstream-checkpoint-2026-12-17-echan.json) abrange quatro fontes. Ele registra o suplemento de oito fontes como predecessor para fins de rastreabilidade. A cadência semanal mantém o predecessor integral conforme o procedimento acima.

## Radar dirigido do X · 2026-12-18

[LR-CMP-010](../../cross-project/gamedev/RADAR-X-2026-12-18.md) registrou 34 fontes GitHub e cinco serviços em triagem estática. São 23 novas identidades no TSV, de 413 para 436 alvos, no escopo semanal. [Checkpoint focal](../../data/inventory/upstream-checkpoint-2026-12-18-radar-x.json) com 34/34 respondidas. A matriz do radar indica URLs oficiais, termos e APIs dos cinco serviços para a revisão manual prevista acima. Um [suplemento Live2D-like](../../data/inventory/upstream-checkpoint-2026-12-18-live2d-like.json) acrescenta 1/1 fonte e eleva o total a 437. O [suplemento Gemini Neko](../../data/inventory/upstream-checkpoint-2026-12-18-gemini-neko.json) acrescenta mais 1/1 fonte, totalizando 438. A coleta focal não substitui o checkpoint semanal integral nem altera a cadência diária.

O [suplemento Astra 3D Studio](../../data/inventory/upstream-checkpoint-2026-12-19-astra-3d-studio.json) acrescenta 1/1 fonte no mesmo TSV e eleva o total a 439 alvos. A lista de 50 referências do Astra fica como [inventário cruzado](../../data/inventory/astra-3d-studio-referencias-2026-12-19.tsv), sem duplicar os alvos já cobertos.

O [suplemento de criadores](../../data/inventory/upstream-checkpoint-2026-12-19-perfis.json) acrescenta 9/9 fontes e eleva o total a 448. O recorte contém as seis indicações e três deltas prioritários. As outras seis fontes permanecem como referências fixadas no [radar de perfis](../../cross-project/gamedev/RADAR-PERFIS-2026-12-19.md).

O [suplemento ECC](../../data/inventory/upstream-checkpoint-2026-12-19-ecc.json) registra 1/1 fonte e eleva o total a 449 alvos. `everything-claude-code` é alias do mesmo repositório.

O [suplemento artístico](../../data/inventory/upstream-checkpoint-2026-12-19-art.json) observa três fontes e acrescenta duas identidades ao watcher, agora com 451 alvos.
