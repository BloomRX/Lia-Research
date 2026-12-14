# LangCore Live2D Studio v1.1.0 — estúdio WebGL2 sem SDK Cubism, exportação PSD para VTube Studio, Agent Driver MCP e lip sync por envelope de áudio

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-053` |
| Nome | `Misakago/langcore-live2d-studio` — release `v1.1.0` |
| Tipo | repositório de aplicação web/desktop (React + WebGL2 + Vite + Electron opcional) com Skill de agente e servidor MCP local |
| Fonte oficial | https://github.com/Misakago/langcore-live2d-studio |
| Responsável | Misakago e contribuidores da comunidade (PRs #78, #79, #92, #100, #103 citados na release) |
| Versão analisada | tag `v1.1.0` → `83af89d079a2b1f08771fe458785e4b198aa297b` (release publicada em 2026-12-11T06:21:31Z) |
| SHA completo | `83af89d079a2b1f08771fe458785e4b198aa297b` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · tag resolvida por `gh api repos/Misakago/langcore-live2d-studio/tags` em 2026-12-11 |
| HEAD atual | INDISPONÍVEL em 2026-12-14. Último HEAD histórico conferido: `bfff90880b38b0b2d6ed26f7e643dcc3e6d126b6` (2026-12-11) |
| Upstream conferido | 2026-12-14 · repositório público sem HEAD acessível. Pin histórico preservado |
| Categoria | autoria e runtime 2D/2.5D de personagem, exportação Live2D/VTS, condução por agente, lip sync |
| Projetos beneficiados | Lia Forge (exportação de personagem em camadas, lip sync por envelope) e Lia Studio (contrato de condução de avatar por agente) |
| Licença | **Dividida por escopo e por versão.** v1.1.0: código AGPL-3.0-only (`LICENSE` e `package.json`); arte, partes, `rig.json` e mídia de vitrine CC BY-NC-ND 4.0 (`docs/ASSETS_LICENSE.md` e `public/characters/*/LICENSE.md`); marcas LangCore e Noumi reservadas; `public/mediapipe/**` Apache-2.0. Pino ensaiado `5ea6521` e tag `v1.0.0` (`b36f71f`) tinham `LICENSE` MIT. Licença comercial dual só por contato com os mantenedores |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **REFERENCE_ONLY** · padrões de exportação, contrato de condução e algoritmo de lip sync como referência para reimplementação própria; nenhum código, Skill ou arte da v1.1.0 entra nos produtos Lia |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-11 |
| Última verificação | 2026-12-11 |
| Próxima revisão | 2027-01-11 (projeto com dezenas de PRs por semana; licença já mudou uma vez) |
| Confiança | Alta para licença, árvore e arquivos lidos na tag. Nenhuma para qualidade visual, desempenho ou compatibilidade VTS, que não foram executados aqui |

## 1. O que a v1.1.0 entrega

A release `v1.1.0` (marco de 2.000 estrelas) agrega: palco com até quatro personagens (`Cast`), cartão holográfico 2.5D exportável em HTML offline, Agent Driver local com servidor MCP sem dependências, exportação para VTube Studio em PSD em camadas gerado no navegador, modo de privacidade de face tracking por padrão, lip sync alinhado à forma de onda de TTS, pet de desktop transparente e PiP. O renderizador é WebGL2 próprio ("Zero-SDK"): a árvore da tag não contém `.moc3`, `.model3.json` nem binários Cubism. [Release v1.1.0](https://github.com/Misakago/langcore-live2d-studio/releases/tag/v1.1.0) · [Árvore na tag](https://github.com/Misakago/langcore-live2d-studio/tree/83af89d079a2b1f08771fe458785e4b198aa297b)

## 2. Evidência no código (leitura estática na tag)

| Frente | Arquivo na tag | O que faz |
|---|---|---|
| Exportação VTS | `src/export/cubismExport.ts`, `src/export/psdWriter.ts`, `src/components/CubismExportDialog.tsx` | Gera no navegador PSD em camadas (uma camada por parte, nome = ID da parte), `parts.json`, `parameters.json`, `expressions/*.exp3.json` e `PROMPT.md` para a rota manual no Cubism Editor |
| Bootstrapper do kit | `src/export/vtsKit/get-vts-kit.py`, `src/export/vtsKitFiles.ts`, `AGENTS.export.md`, `CLAUDE.export.md` | Baixa `langcore-vts-kit` v0.1.0 com SHA-256 fixado (`bd0c6ae4…a8f`), recusa caminho fora de `vts-kit/`, pede consentimento antes do download (`LR-FORGE-054`) |
| Agent Driver | `server/agentDriverCore.ts`, `server/agentDriverPlugin.ts`, `src/engine/agentDriver.ts`, `src/engine/agentTimeline.ts`, `src/types/agentDriver.ts`, `tests/agentDriver.test.mjs` | HTTP `/api/agent/*` e WebSocket `/ws/agent-driver` no servidor Vite; clipes atômicos com fala, keyframes de parâmetro, expressão e props; fila FIFO ou interrupção |
| MCP | `scripts/agent-mcp-server.mjs` (`npm run mcp:agent`) | Servidor stdio JSON-RPC, protocolo `2024-11-05`, ferramentas `avatar_get_capabilities`, `avatar_perform` e outras, que repassam ao Agent Driver em `http://127.0.0.1:5173` |
| Lip sync | `src/engine/audioLipSync.ts`, `src/engine/viseme.ts` | DSP WebAudio: envelope de 10 ms, taxa de cruzamento por zero, porta de ruído adaptativa, ilhas de voz (VAD), FFT de 2048 pontos para sibilantes; alinha a linha do tempo de visemas AIUEO às ilhas e fecha a boca no silêncio |
| Skill | `.agents/skills/nb3-live2d-studio/` | Skill de decomposição de partes, rig e empacotamento; AGPL na tag |

[Guia do Agent Driver](https://github.com/Misakago/langcore-live2d-studio/blob/83af89d079a2b1f08771fe458785e4b198aa297b/docs/AGENT_DRIVER_GUIDE.md) · [MCP](https://github.com/Misakago/langcore-live2d-studio/blob/83af89d079a2b1f08771fe458785e4b198aa297b/scripts/agent-mcp-server.mjs) · [Lip sync](https://github.com/Misakago/langcore-live2d-studio/blob/83af89d079a2b1f08771fe458785e4b198aa297b/src/engine/audioLipSync.ts) · [Exportação](https://github.com/Misakago/langcore-live2d-studio/blob/83af89d079a2b1f08771fe458785e4b198aa297b/src/export/cubismExport.ts)

## 3. Licença por versão e por componente

| Escopo | v1.0.0 (`b36f71f`) e pino ensaiado `5ea6521` | v1.1.0 (`83af89d`) | Fonte primária |
|---|---|---|---|
| Código (`src/`, `scripts/`, `server/`, `.agents/`, configs) | MIT | **AGPL-3.0-only** | [`LICENSE` v1.1.0](https://github.com/Misakago/langcore-live2d-studio/blob/83af89d079a2b1f08771fe458785e4b198aa297b/LICENSE) · [`package.json` v1.1.0](https://github.com/Misakago/langcore-live2d-studio/blob/83af89d079a2b1f08771fe458785e4b198aa297b/package.json) · [`LICENSE` v1.0.0](https://github.com/Misakago/langcore-live2d-studio/blob/b36f71fe19f37d86ff9bd2e2c776b18bbf5d8c85/LICENSE) |
| Arte, partes PNG, `rig.json`, retratos, mídia de vitrine | sem licença separada no pino MIT (tratar como direito não concedido) | **CC BY-NC-ND 4.0**: uso comercial e derivados proibidos sem permissão escrita | [`docs/ASSETS_LICENSE.md`](https://github.com/Misakago/langcore-live2d-studio/blob/83af89d079a2b1f08771fe458785e4b198aa297b/docs/ASSETS_LICENSE.md) · [pack `dafeiyu`](https://github.com/Misakago/langcore-live2d-studio/blob/83af89d079a2b1f08771fe458785e4b198aa297b/public/characters/dafeiyu/LICENSE.md) |
| Marcas LangCore, Noumi | — | Todos os direitos reservados | `docs/ASSETS_LICENSE.md` §3 |
| MediaPipe (`public/mediapipe/**`) | — | Apache-2.0 (upstream Google) | `docs/ASSETS_LICENSE.md` §4 |
| Kit de conversão VTS | — | Projeto separado, MIT, baixado sob demanda | `LR-FORGE-054` |
| Live2D Cubism SDK/Core | ausente | ausente da árvore ("Zero-SDK"); só o kit externo baixa o Core no computador do usuário | árvore da tag e `LR-FORGE-054` |

Observação: `package.json` continua com `"version": "1.0.0"` na tag `v1.1.0`. A versão do produto vem da tag e da release, não do manifesto.

## 4. Compatibilidade com o alvo Lia

Navegador com WebGL2 e Node/Vite. Electron e `koffi` são dependências opcionais (pet de desktop). Não exige CUDA. O alvo Windows 11 com RX 580 não foi medido. Face tracking usa MediaPipe local. Nada indica serviço pago obrigatório no núcleo. A TTS na nuvem e o script `agent:gemini-live` dependem de provedores externos e ficam fora do escopo sem custo.

## 5. Segurança

O Agent Driver vive no servidor de desenvolvimento Vite, que o guia descreve com `host: true`. A proteção é filtragem por loopback e validação de `Host` e `Origin`, com 403 fora disso. Não há token por cliente. Para a Lia isso é referência, não modelo: uma ponte equivalente no Studio deve escutar só em loopback, exigir credencial por sessão e registrar recibo por chamada. O `get-vts-kit.py` é bom exemplo de download com hash fixado, consentimento explícito e recusa de path traversal.

## 6. Transferência para o Forge

| O que levar | Onde no Forge (`origin/main` `3d6f8a3`) | Como | Aceite |
|---|---|---|---|
| Contrato de exportação de personagem 2D em camadas: uma camada por parte com ID estável, `parts.json` (posição, grupo, visibilidade padrão, âncora), `parameters.json`, expressões | `shared/rig2d/core.mjs`, `shared/adapters/forge-raster-export.mjs` | Reimplementar o **formato de dados**, não o código AGPL. PSD só por escritor próprio ou biblioteca permissiva homologada | Reabrir o PSD exportado em leitor independente e conferir ordem, nomes, alfa e âncoras contra o documento de origem |
| Lip sync por envelope de áudio (VAD por ilhas, porta de ruído, sibilantes) | `shared/animation/pipeline.mjs` (linha *Expressões e visemas* do mapa de capacidades) | Reimplementar a partir de DSP clássico; o arquivo AGPL serve de leitura, não de cópia | Fixture WAV sintética com silêncio inicial, pausa e sibilante: boca fechada em 100 % dos frames de silêncio, abertura proporcional ao envelope, desvio de alinhamento medido em ms |

## 7. Transferência para o Studio

| O que levar | Onde no Studio (`origin/main` `e840f8e`) | Como | Aceite |
|---|---|---|---|
| Contrato de condução de avatar por agente: descoberta de capacidades, clipe atômico (fala + keyframes + expressão), fila FIFO e interrupção | camada de orquestração de agentes do Studio, sob contrato publicado pelo Hub quando existir | Especificar contrato próprio; MCP opcional e sempre local | Fila com três clipes e interrupção no segundo: o terceiro não toca, o recibo registra o cancelamento, nenhuma chamada sai de loopback |

## 8. Riscos

AGPL-3.0 na v1.1.0 alcança qualquer cópia de código em produto distribuído ou oferecido em rede. CC BY-NC-ND impede usar arte, partes e rigs em produto comercial e proíbe derivados. A troca MIT → AGPL entre `v1.0.0` e `v1.1.0` mostra licenciamento volátil: qualquer uso da versão MIT histórica precisa citar o SHA exato e não pode trazer arte. O modelo exportado, ao ser carregado em VTube Studio ou em runtime Cubism, passa a depender da licença Live2D (`LR-FORGE-054` §5).

## 9. Estado de execução

Revisão estática por API do GitHub: release, tags, árvore recursiva, `LICENSE`, `package.json`, `docs/ASSETS_LICENSE.md`, `public/characters/dafeiyu/LICENSE.md`, `scripts/agent-mcp-server.mjs`, `docs/AGENT_DRIVER_GUIDE.md`, `src/engine/audioLipSync.ts`, `src/export/vtsKit/*`. Nenhum código foi baixado como pacote, instalado ou executado.

## 10. Disposição

**REFERENCE_ONLY.** Os padrões de exportação, condução por agente e lip sync estão mapeados no [pacote de transferência](../../audits/TRANSFER-PACKAGE-2026-12-11.md). Código, Skill e arte da v1.1.0 ficam fora dos produtos. Evidência: links fixados ao SHA `83af89d` acima.

## Disponibilidade de upstream · 2026-12-14

A [origem pública](https://github.com/Misakago/langcore-live2d-studio) mantém a página e declara `main` como branch padrão. O GraphQL não retornou `defaultBranchRef`. O REST de commits devolveu HTTP 409 `Git Repository is empty`, inclusive ao tentar o último commit histórico observado. O comando `git ls-remote --symref` terminou com status zero e sem refs. O registro descreve o estado observado. A causa permanece indeterminada.

Preservar os pinos históricos, a distinção de licenças por versão e a procedência das evidências existentes. Materiais sem permissão de redistribuição ficam na origem. O [LangCore VTS Kit](../langcore-vts-kit/REPORT.md) é um upstream separado e manteve seu pin na conferência. [Inventário da rodada](../../audits/CATALOGO-UPSTREAM-COMPANIONS-2026-12-14.md)
