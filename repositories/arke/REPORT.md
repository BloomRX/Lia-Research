# Arke

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-070` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P1 |
| Categoria | creative |
| Projetos beneficiados | Forge |
| Fontes | [Árvore no pino](https://github.com/Koimsurai/Arke/tree/2488504b57cdae68ce36e08374b39c6efdc27b37) · [Releases oficiais](https://github.com/Koimsurai/Arke/releases) |
| SHA completo | `2488504b57cdae68ce36e08374b39c6efdc27b37` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** — GitHub API e árvore no pino |
| HEAD atual | `2488504b57cdae68ce36e08374b39c6efdc27b37` |
| Versão/commit analisado | `2488504b57cd` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `2488504b57cd` · estável `v0.13.2` · pré-release `v0.13.2-rc.2` |
| Recomendação | **INDEPENDENT_REIMPLEMENTATION** |
| Licença | AGPL-3.0 |
| Confiança | Alta para evidência estática citada. Desempenho e ambiente-alvo pendentes. |

## 1. Identificação e escopo

A ficha descreve índice incremental e pipeline de miniaturas, com base na árvore e documentação fixadas no cabeçalho.

## 2. Evidência e estrutura observada

O aplicativo Windows combina Rust/GPUI, um indexador separado e hosts de miniaturas. A leitura da MFT forma a base para volumes NTFS. O journal USN fornece atualizações incrementais. O fluxo de miniaturas usa cache e hosts com timeout e reinício, úteis para evitar que um arquivo problemático bloqueie o navegador. O README discrimina opções de cache para arquivos remotos e reporta, em cenário próprio, aproximadamente 4 min 10 s e 130 MB. Volume, tipo de artefato e equipamento podem mudar o resultado. Sem homologação no Windows alvo. [README](https://github.com/Koimsurai/Arke/blob/2488504b57cdae68ce36e08374b39c6efdc27b37/README.md) · [Indexador USN](https://github.com/Koimsurai/Arke/blob/2488504b57cdae68ce36e08374b39c6efdc27b37/crates/indexd/src/usn.rs) · [Host de miniaturas](https://github.com/Koimsurai/Arke/blob/2488504b57cdae68ce36e08374b39c6efdc27b37/crates/app/src/thumb_host.rs)

## 3. Dependências e fronteiras

**Distribuição e escopo dos volumes.** O repositório é identificado como AGPL-3.0 pelo GitHub e possui avisos separados de terceiros. O fluxo NTFS depende de APIs e permissões Windows.

## 4. Adequação ao Lia

Priorizar as técnicas de cache invalidável, paginação por viewport, cancelamento e isolamento de decodificação na interface do Asset Bank/Resource Catalog do Forge. Preservar IDs canônicos, licenças, proveniência e catálogo semântico. O shell e o daemon de volume têm escopo distinto. [Licença](https://github.com/Koimsurai/Arke/blob/2488504b57cdae68ce36e08374b39c6efdc27b37/LICENSE) · [Terceiros](https://github.com/Koimsurai/Arke/blob/2488504b57cdae68ce36e08374b39c6efdc27b37/THIRD_PARTY_LICENSES.md)

## 5. Build, testes e CI

Gerar dez mil arquivos sintéticos locais heterogêneos e medir primeira viewport fria/quente, p95, RSS e I/O. Exercitar renomeação, substituição, metadados fora de ordem e decodificador bloqueado. Exigir invalidação correta, UI responsiva e zero acesso fora da raiz autorizada ou hidratação de arquivos apenas remotos. Usar fila limitada e registrar reutilização e taxa de acerto do cache.

## 6. Riscos e caso negativo

Em FAT, exFAT ou pasta de rede, tratar a disponibilidade de eventos como hipótese distinta do caminho NTFS.

## 7. Maturidade e recomendação

O adendo classifica prioridade separadamente da recomendação de reaproveitamento. A revisão de código/licença cobre os componentes e links citados nesta ficha.

## 8. Próximos passos

Aplicar o teste mínimo ao contrato existente e encaminhar o resultado ao responsável indicado no handoff.

## 9. Execução nesta rodada

Inspeção estática e consulta ao monitor. Execução de upstream, medições no alvo Windows e adoção pendentes.

## 10. Checkpoint

[Pinos, ordem de transferência e procedimento de monitoramento](../../audits/upstream-2026-12-16/ADENDO-2026-12-17.md).
