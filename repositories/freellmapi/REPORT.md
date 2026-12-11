# FreeLLMAPI — agrega free tiers num único `/v1`, com roteamento e orçamento por chave

| Campo | Valor |
|---|---|
| ID | `LR-MODEL-006` |
| Tipo | repositorio |
| Estado da pesquisa | PARTIALLY_TESTED |
| Resultado de execução | PARTIAL |
| Decisão de adoção | — (nenhuma registrada) |
| Categoria | model |
| Projetos beneficiados | Lia Model Lab (roteamento), Lia Agent Hub (provider adapter), Lia-Research (política de termos) |
| Fontes | `tashfeenahmed/freellmapi@main` (2026-11-19): `README.md`, `LICENSE`, API do GitHub; site freellmapi.co/models |
| SHA completo | `dd0fb71351746ed7bfcbe061a7aa7c6bdb291e1d` |
| Proveniência do SHA | **CANDIDATO_POR_DATA** — leitura de `main` em 2026-11-19 sem SHA registrado; candidato = último commit antes do fim do dia, NÃO confirmado |
| HEAD atual | `7ad9097fd9d83bc3e1af0f925ea813a913b18dde` (conferido em 2026-11-20) |
| Data | 2026-11-17 |
| Última verificação | 2026-11-28 |
| Upstream conferido | 2026-11-28 · `tashfeenahmed/freellmapi` · HEAD `abbdc526d293` · 78 commits desde 2026-11-20 · release `v0.16.51@2026-11-27` · ★59.364 · **mudou desde a análise** (conteúdo novo não lido)
| Próxima revisão | 2026-12-20 |
| Recomendação | **REFERENCE_ONLY** — o desenho de roteamento/orçamento serve; o serviço, não |
| Licença | MIT (`CONFIRMED`) — a licença do **software**, não dos provedores que ele agrega |
| Confiança | Alta para o que o README declara; **UNVERIFIED** para conformidade com termos de uso |

---

## 1. Identificação

| Item | Valor |
|---|---|
| Repositório | https://github.com/tashfeenahmed/freellmapi · site https://freellmapi.co |
| Métricas | ★ **55.337** · 31 MB · TypeScript · criado 2026-04-21 · push 2026-11-19 |
| Licença | MIT |
| Distribuição | self-host (Docker), apps macOS/Windows/Android/iOS, Store |

## 2. Resumo executivo

É um **agregador de free tiers**: 87 provedores, 1.313 endpoints gratuitos, atrás de um
`/v1` compatível com OpenAI. Faz três coisas bem: **roteia** para o melhor modelo
disponível, **falha para o próximo** quando um provedor limita, e **contabiliza uso por
chave** para não estourar cota.

O desenho técnico é diretamente aplicável ao problema que o Model Lab tem hoje (54
providers lidos, 0 medidos, roteamento inexistente). O **uso prático**, não: agregar free
tiers de terceiros é campo minado de termos de uso — o próprio repositório se descreve como
"personal experimentation only". Isso precisa estar escrito com todas as letras antes de
qualquer projeto pensar em depender dele.

## 3. O que resolve

| Problema | Solução |
|---|---|
| Muitos provedores, contratos diferentes | um endpoint compatível com OpenAI |
| Estourar cota gratuita sem perceber | orçamento e uso por chave |
| Provedor limitou no meio da tarefa | failover automático |
| Catálogo de modelos desatualiza | feed assinado; snapshot mensal no plano gratuito |
| Chaves espalhadas | armazenamento cifrado |

## 4. Arquitetura (como descrito)

```text
cliente (OpenAI-compatible) → /v1
        │
        ├── router: escolhe modelo conforme pedido/cota/capacidade
        ├── contadores por chave (evita estourar free tier)
        ├── failover para o próximo provedor em 429/erro
        └── catálogo (feed assinado; snapshot mensal no gratuito, diário no pago)
```

## 5. Funcionalidades

Chat/embedding/imagem/áudio por endpoint compatível · roteamento · failover · uso por
chave · chaves cifradas · catálogo assinado · clientes desktop/mobile · Docker.

## 6. Dependências

Node/TypeScript para rodar; Docker para self-host; contas nos provedores de origem (cada uma
com seus próprios termos).

## 7. Requisitos de hardware e sistema

Nenhum requisito de GPU no agregador; o custo é de rede e de cadastro em 87 serviços.

## 8. Segurança e privacidade

| Item | Situação |
|---|---|
| Chaves | cifradas no produto (`REPORTED`) |
| Tráfego | **o conteúdo das requisições passa por provedores de terceiros** — a política de privacidade de cada um se aplica |
| Terceirização | um intermediário a mais no caminho; para dados de usuário da Lia, isso é decisão de privacidade, não de engenharia |
| Termos | **risco principal** (ver §9) |

## 9. Licença e proveniência

Duas camadas que **não** se confundem:

1. **Software**: MIT (`CONFIRMED`) — pode forkar, modificar, usar comercialmente, com aviso.
2. **Serviço que ele agrega**: cada free tier tem termos próprios, e a maioria proíbe
   revenda/agregação automatizada ou exige atribuição/cota por aplicação. O repo se
   descreve como **"personal experimentation only"** (`CONFIRMED` na descrição).

Logo: MIT no código **não** concede direito de usar os free tiers de terceiros. Esta é a
mesma armadilha registrada em `LR-PROV-001` (RouterHub): licença permissiva do invólucro,
licença desconhecida do que ele serve.

## 10. Maturidade e manutenção

★55.337, 7 meses, push no dia da coleta, CI por badge, apps publicados em 3 lojas, modelo
de negócio (US$ 19/ano pelo catálogo ao vivo) — produto real. `UNVERIFIED`: se o catálogo
declarado corresponde ao que os provedores permitem hoje.

## 11. Custos e limitações

Gratuito = snapshot de 30 dias do catálogo; pago = ao vivo. Custo escondido: cadastro em
dezenas de serviços, termos de uso, e fragilidade (provedor pode cortar free tier).

## 12. Compatibilidade com o ecossistema Lia

| Dimensão | Situação |
|---|---|
| Windows 11 | sim (app publicado) |
| Electron/Vue | consome por HTTP — integrável |
| Skills/MCP | não é MCP, é API compatível com OpenAI |
| Licença | MIT |
| **Conformidade** | **não verificada** — bloqueia uso em produto |

## 13. Projetos beneficiados

**Model Lab** (desenho de roteamento e orçamento por chave) · **Agent Hub** (adapter de
provider) · **Lia-Research** (política de termos de uso de agregação).

## 14. Oportunidades de reutilização

| # | Prática | O que copiar |
|---|---|---|
| F1 | **Orçamento por chave com contagem** | evita surpresa de cota em qualquer provider |
| F2 | **Failover com registro de motivo** | troca de modelo auditável, não silenciosa |
| F3 | **Catálogo assinado** | atualização de catálogo sem `git pull` |
| F4 | **`/v1` compatível** | trocar provedor sem tocar no cliente |

## 15. Riscos e incompatibilidades

| Risco | Severidade |
|---|---|
| Violar termos de free tiers | **alta** — pode derrubar conta e produto |
| Conteúdo do usuário passar por intermediário | alta (privacidade) |
| Catálogo envelhecer/cortar | média |
| Dependência de 87 terceiros | média |

## 16. Evidências e fontes

| # | Evidência | Rótulo |
|---|---|---|
| E1 | MIT, ★55.337, TypeScript, push 2026-11-19 | CONFIRMED (API) |
| E2 | 87 provedores, 1.313 endpoints, `/v1` compatível | REPORTED (README) |
| E3 | Roteamento, failover, uso por chave, chaves cifradas | REPORTED (README) |
| E4 | "Personal experimentation only" | CONFIRMED (descrição do repo) |
| E5 | Conformidade com termos dos provedores | **UNVERIFIED** — e não é verificável por leitura |
| E6 | Qualidade do roteamento | **UNVERIFIED** |

## 17. Recomendação

**Recomendação (opinião técnica, não é aprovação): ** REFERENCE_ONLY`.** Copiar o **desenho** (F1–F4) para o roteamento da Lia — é
exatamente o que falta em `LR-MODEL-005`. **Não** usar o agregador como dependência de
produto: a licença MIT cobre o código, não os free tiers, e o próprio autor restringe o uso
a experimentação pessoal.

Se o proprietário quiser usar como ferramenta pessoal de teste de modelos, isso é decisão
dele; o que esta base registra é que **não pode virar caminho de produto** sem parecer sobre
termos de uso.

## 18. Próximos passos

| # | Ação | Dono | Gate |
|---|---|---|---|
| 1 | Escrever o desenho de orçamento por chave + failover no Model Lab | Model Lab | `DR-0020` |
| 2 | Registrar política: agregação de free tier não entra em produto | Lia-Research | decisão do proprietário |
| 3 | Comparar com `litellm` (upstream) antes de qualquer gateway caseiro | Lia-Research | fila da triagem |
| 4 | Se usar pessoalmente, medir o roteamento e registrar | Model Lab | — |

## Reauditoria 2026-11-20

| Campo | Valor |
|---|---|
| Versão anteriormente analisada | ``dd0fb7135174` (leitura de `main` em 2026-11-19, SHA candidato)` |
| Versão novamente examinada | ``7ad9097` (+4 commits, release `v0.16.37` de 2026-11-20)` (2026-11-20) |
| Método | `compare` da API do GitHub (commits + arquivos), leitura de arquivos materiais no HEAD, estado de CI no HEAD, releases |
| Mudanças encontradas | 4 commits, 28 arquivos: `server/` (10), `client/` (6), `desktop/` (2), `README.ja.md` novo, `docs/` (2). Commits materiais: provedor novo (`cheapllm.shop`, DeepSeek V4.1 Flash), teste de modelo de decisão a partir do cartão, teste de buscadores. |
| Evidências novas | O catálogo de provedores cresce a cada release — o que confirma a limitação central do relatório: a lista de free tiers é uma foto, não um estado. Primeiro SHA confirmado por esta reauditoria é o do HEAD; a leitura de 2026-11-19 continua `CANDIDATO`. |
| Testes próprios | **Executado parcialmente**: `npm ci && npm test` → **2044 passaram, 1796 falharam, 1656 pulados**; 749 falhas citam `better-sqlite3 is not installed` (módulo nativo ausente no sandbox). Veredito sobre a suíte fica inconclusivo e está registrado como `PARTIAL`. |
| Testes independentes | CI no HEAD: 9 *success*, 0 falhas. |
| Conclusão | Recomendação **reavaliada e mantida em `REFERENCE_ONLY`**: nada no intervalo muda o fato de que o valor está na lista, e a lista vence em 30 dias. |
| Próxima revisão | 30 dias (é o objeto com prazo mais curto do catálogo). |

## Reavaliação de ponteiro — 2026-11-28 (varredura de upstream)

Medido por `tools/check_upstream.py`, cuja saída bruta está em `data/inventory/upstream-reaudit-2026-11-28.tsv`. É leitura de API (`gh api`), sem clone e sem execução — conferência de ponteiro, não releitura. A janela de commits é contada a partir de `2026-11-20`, que era a `Última verificação` registrada no catálogo antes desta varredura.

| Fato | Hoje (2026-11-28) | O que a base tinha |
|---|---|---|
| HEAD de `main` | `abbdc526d293` | `7ad9097fd9d8` (do catálogo) |
| Commits desde a nossa verificação | 78 commits | última verificação em 2026-11-20 |
| Release mais nova | `v0.16.51@2026-11-27` | — |
| Estrelas | 59.364 | |
| Arquivado | não | |

**Nada do conteúdo novo foi lido e nada foi executado aqui.** O efeito é o gatilho de revisão: a recomendação `REFERENCE_ONLY — o desenho de roteamento/orçamento serve; o serviço, não` continua referível à versão analisada, mas essa versão deixou de ser a superfície atual do projeto. Tabela completa dos 61 objetos e os casos que mudam de status em `audits/REAUDIT-2026-11-28.md`.
