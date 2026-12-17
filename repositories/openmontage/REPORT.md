# OpenMontage

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-071` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P1 |
| Categoria | creative |
| Projetos beneficiados | Forge, Studio |
| Fontes | [Árvore no pino](https://github.com/OpenMontageInc/OpenMontage/tree/ee02317c6c3e8eb63239dabbe304fecdfeed8987) · [Releases oficiais](https://github.com/OpenMontageInc/OpenMontage/releases) |
| SHA completo | `ee02317c6c3e8eb63239dabbe304fecdfeed8987` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** — GitHub API e árvore no pino |
| HEAD atual | `ee02317c6c3e8eb63239dabbe304fecdfeed8987` |
| Versão/commit analisado | `ee02317c6c3e` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `ee02317c6c3e` · estável `—` · pré-release `—` |
| Recomendação | **INDEPENDENT_REIMPLEMENTATION** |
| Licença | AGPL-3.0 |
| Confiança | Alta para evidência estática citada. Desempenho e ambiente-alvo pendentes. |

## 1. Identificação e escopo

A ficha descreve receitas e composição de mídia, com base na árvore e documentação fixadas no cabeçalho.

## 2. Evidência e estrutura observada

Pipeline Python estruturado em YAML, com etapas de pesquisa, preparação e composição. O repositório contém manifestos de assets, log de decisões e testes de política de aprovação. A composição pode usar Remotion/React ou HyperFrames, com FFmpeg e ferramentas específicas por receita. O README documenta Windows/PowerShell. A rota de fixture pode usar material próprio e processamento local. A disponibilidade de conectores externos é distinta do custo efetivo de produção. Nenhum render ou benchmark foi executado. [README](https://github.com/OpenMontageInc/OpenMontage/blob/ee02317c6c3e8eb63239dabbe304fecdfeed8987/README.md) · [Receita de exemplo](https://github.com/OpenMontageInc/OpenMontage/blob/ee02317c6c3e8eb63239dabbe304fecdfeed8987/pipeline_defs/screen-demo.yaml) · [Teste de aprovação](https://github.com/OpenMontageInc/OpenMontage/blob/ee02317c6c3e8eb63239dabbe304fecdfeed8987/tests/lib/test_decision_log_approval_policy.py)

## 3. Dependências e fronteiras

**Licença por camada e fronteira de autoria.** AGPL-3.0 na raiz. Auditar o licenciamento aplicável da versão de Remotion, a distribuição FFmpeg efetiva e os direitos por fonte, modelo de voz, fonte tipográfica e mídia.

## 4. Adequação ao Lia

Forge mantém autoria e receitas, Studio supervisiona aprovação e custo. MotionScript fornece clips semânticos de personagem que podem abastecer tomadas. A timeline de montagem resolve sincronização, enquadramento, transições, legendas e áudio. A oportunidade é acrescentar tracking de versão das entradas às receitas existentes, com aprovação vinculada ao hash da tomada. [Licença](https://github.com/OpenMontageInc/OpenMontage/blob/ee02317c6c3e8eb63239dabbe304fecdfeed8987/LICENSE) · [Dependências do compositor](https://github.com/OpenMontageInc/OpenMontage/blob/ee02317c6c3e8eb63239dabbe304fecdfeed8987/remotion-composer/package.json) · [Esquema de manifesto](https://github.com/OpenMontageInc/OpenMontage/blob/ee02317c6c3e8eb63239dabbe304fecdfeed8987/schemas/artifacts/asset_manifest.schema.json)

## 5. Build, testes e CI

Montar um teaser de três tomadas com geometria, áudio e legendas sintéticos. Repetir com entradas fixas, revisar só a segunda tomada e medir duração, FPS, limites de pico de áudio, p95 e RAM. Exigir que a mudança de hash derrube a aprovação correspondente, que as outras tomadas mantenham entradas/recibos aprovados e que código e mídia preservem proveniência. Avaliar Windows/RX 580 apenas depois da execução no alvo.

## 6. Riscos e caso negativo

Na repetição, comparar propriedades e conteúdo aprovado. Validar determinismo do encoder separadamente.

## 7. Maturidade e recomendação

O adendo classifica prioridade separadamente da recomendação de reaproveitamento. A revisão de código/licença cobre os componentes e links citados nesta ficha.

## 8. Próximos passos

Aplicar o teste mínimo ao contrato existente e encaminhar o resultado ao responsável indicado no handoff.

## 9. Execução nesta rodada

Inspeção estática e consulta ao monitor. Execução de upstream, medições no alvo Windows e adoção pendentes.

## 10. Checkpoint

[Pinos, ordem de transferência e procedimento de monitoramento](../../audits/upstream-2026-12-16/ADENDO-2026-12-17.md).
