# Panorama MCP no ecossistema Lia

| Campo | Valor |
|---|---|
| ID | `LR-MCP-002` |
| Categoria | mcp |
| Projetos | Lia Agent Hub, Lia-Project, Lia Forge |
| Fontes | `Lia-Forge:scripts/spriteforge-mcp.mjs` (10 tools), `Lia-Studio@…:docs/research/ARENA-SKILLS-MCP-AGENT-TOOLS-RESEARCH.md` (68 KB), `Lia-AgentHub:docs/research/*`, pesquisa externa desta fundação |
| Data | 2026-11-17 |
| Status | CURRENT |
| Confiança | Alta para o inventário interno; Média para o externo |

## 1. O que a Lia já tem

| Item | Estado | Evidência |
|---|---|---|
| Servidor MCP implementado no Forge (`lia-forge`) | 10 tools | `CONFIRMED` (`spriteforge-mcp.mjs`) |
| Broker de tools no produto (autorização por capability) | existe | `REPORTED` (arquitetura do Project) |
| Catálogo de servidores MCP no Hub | **não existe** | lacuna E-2/E-6 do inventário |
| Validação de segurança de servidor MCP | **não existe** | lacuna |

## 2. Servidores MCP externos pesquisados nesta fundação

| Servidor | Licença | Tools | Transporte | Veredito |
|---|---|---:|---|---|
| `homeassistant-ai/ha-mcp` | MIT | **86** | stdio, HTTP, webhook, in-process | `ADAPTAR` (opcional, atrás de broker) |
| `anefzaoui/misterdownloadmanager` (`mdm-mcp`) | **GPL-3.0** | não contado | stdio + IPC | processo externo apenas |
| MCP nativo do Home Assistant | Apache-2.0 (HA Core) | ~15 | — | insuficiente hoje (`REPORTED`) |

## 3. Padrões que valem ser copiados (de HA-MCP)

1. **Catálogo por URL** (`/catalog/full`, `/catalog/search`): resolve contexto pequeno
   vs catálogo grande sem duplicar servidor.
2. **Read-only por conexão** (`/readonly`): dois níveis de poder, uma instalação.
3. **Redaction como módulo** dedicado (721 linhas): segredo tratado como requisito
   transversal.
4. **Fix de vulnerabilidade documentado com o ID do advisory** no próprio doc.

## 4. O que o ecossistema precisa decidir

| Decisão | Dono | Registro |
|---|---|---|
| Modelo de registro de servidor MCP no Hub (campos, versionamento de contrato) | Agent Hub | `DR-0011` (proposto) |
| Política de instalação de servidor MCP de terceiro (nunca automática) | proprietário | `DR-0012` (proposto) |
| Gate de risco por domínio/serviço antes de qualquer servidor de automação | Lia-Project | `DR-0003` / `DR-0008` |

## 5. Regra permanente

> A Lia **não instala** servidor MCP automaticamente. Todo servidor é escolha explícita
> do usuário, com licença e escopo visíveis.

Caso de teste dessa regra, auditado em 2026-11-22: `repositories/blender-ai-mcp-addon/REPORT.md`
(`LR-SEC-008`) — repositório de imitação sem código-fonte, licença atribuída a terceiro e ZIP binário
de 12,8 MB, com ★2.590 em 3 dias. O issue #65 do projeto mostra o que a regra acima previne: um
servidor local que aceita caminho de arquivo arbitrário e devolve o conteúdo em base64 para uma API
externa é exatamente o tipo de tool call que **nunca** deve passar sem aprovação explícita.

## 6. MCP Apps e o que a regra previne em 2026-11-28

Descoberta da rodada `LR-STUDIO-013` (three.js r187), registrada aqui porque muda o vocabulário
do panorama, não o catálogo:

- **`ui://` como resource, com perfil de MIME próprio.** O `@modelcontextprotocol/server-threejs@2.0.4`
  (publicado do `modelcontextprotocol/ext-apps`, diretório `examples/threejs-server`) expõe 2 tools
  (`show_threejs_scene`, `learn_threejs`) **e** um resource `ui://threejs/mcp-app.html` com
  `mimeType: text/html;profile=mcp-app` — medidos em stdio, não lidos de README. O `ext-apps` se
  descreve como "standard for UIs embedded AI chatbots, served by MCP servers" (★3.167, criado
  2025-11-21, licença **NOASSERTION** pela API).
- Isso não é uma "third tool"; é uma **saída de UI**. O §4 deste documento pede ao ecossistema
  decidir campos de catalogação — a categoria "o servidor devolve HTML de app" não estava prevista
  em lugar nenhum, e `DR-0011` não tem campo para `resources`.
- A regra do §5 provou-se de novo, em duas variantes menores: `basementstudio/mcp-three` (★26,
  **sem `LICENSE` no repo**, push 2026-11-01) e `threenative-asset-mcp@0.21.4` no npm com licença
  **`UNLICENSED`** e ★7. Não são malware alegado — são o caso em que "licença e escopo visíveis"
  simplesmente não existem para o usuário decidir. Menos grave que `LR-SEC-008`, mesma categoria:
  sem licença lida, não se instala, não se lista como candidato.
- As duas maiores listas de MCP do ecossistema **não** têm servidor de three.js: `modelcontextprotocol/servers`
  e `punkpeye/awesome-mcp-servers`, 0 ocorrências de "three" no README de cada uma (medido por `grep`).
  O que existe está espalhado em ★136, ★29, ★26, ★2 — sinal de categoria ainda não consolidada, não
  de ausência de demanda.
