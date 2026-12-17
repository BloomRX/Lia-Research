# E-chan · overlay de companhia e execução de avatar 2D

| Campo | Valor |
|---|---|
| ID | `LR-UI-016` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P0 |
| Categoria | ui |
| Projetos beneficiados | Lia, Avatar, Forge, Agent Hub, Studio |
| Fontes | [Árvore no pino](https://github.com/shino369/echan/tree/9f921936d541e080cbb4aa902a3add72fc9d10b6) |
| SHA completo | `9f921936d541e080cbb4aa902a3add72fc9d10b6` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · API e árvore no pino |
| HEAD atual | `9f921936d541e080cbb4aa902a3add72fc9d10b6` |
| Versão/commit analisado | `9f921936d541` da branch `main` · tag v0.3.1 |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `9f921936d541` · estável GitHub `v0.3.1` |
| Recomendação | **ADAPT** |
| Licença | MIT para código; runtime MIT separado; arte/modelo restritos |
| Confiança | Alta para evidência estática; execução no alvo pendente. |

## 1. Escopo e método

P0 por relevância para a experiência de companhia. Inspeção da v0.3.1, tag resolvida para o SHA do cabeçalho. Orçamento desta rodada cobre o código da janela, comandos, áudio, importação, IPC e as duas referências diretas. Reutiliza as constatações sobre AV1/AV3b/AV4, Stage, State Tree e PSD2Live. O critério de encerramento é uma fronteira de responsabilidade, riscos e testes mínimos por capacidade, com pinos e revisão independente. [Reauditoria Desktop](../../audits/upstream-2026-12-16/DESKTOP.md) · [Auditoria arquitetural Lia, PR #25](https://github.com/BloomRX/Lia-Research/pull/25)

## 2. Evidência de overlay, interação e persistência

O processo principal Electron usa janela transparente, sem moldura, sempre visível e sem ícone na barra de tarefas. Ativa click-through por padrão na área vazia da janela e encaminha movimentos do mouse. O renderer lê alfa e comunica ao main quando pode capturar cliques. Arraste move a janela, roda muda escala e os hit areas disparam reações de cabeça e corpo. Há olhar para cursor e animação de seguimento da cabeça/corpo; a movimentação da janela observada é manual. A reação a eventos não demonstra locomoção autônoma pela área de trabalho. O aplicativo usa bloqueio de instância única. Posição, escala, acessórios/roupa, olhar e opções persistem em `state.json`; o modelo ativo é configurado à parte e só é salvo após carregar com sucesso, com tentativa de rollback em caso de falha. [Janela][main] · [Hit test][pointer] · [Estado][store] · [Teste E2E escrito][overlaytest]

## 3. Protocolo, mixer e comportamento offline

O daemon Node recebe eventos dos hooks. O socket do app aceita inventário de rig/cues, estado, snapshot, comando individual ou lote de até 32. A camada semântica mapeia nomes para clips, expressões, olhar, poses e propriedades persistentes com dependências de opções, como roupa e braços exigidos para ativar patas. A camada direta oferece controle de parâmetros, limitação aos intervalos do rig, trilhas temporizadas, easing e liberação. O modelo traz combinações de roupa desenhadas e rigadas. A troca de roupa aciona propriedades existentes. `motions.json` associa eventos de ferramenta e parada a cues, com supressão durante fala para parte dos eventos e cooldown; interação, idle, blink, respiração, olhar e esses mapeamentos podem rodar deterministicamente sem LLM. Síntese, sumarização e tagging usam caminhos separados e configuráveis. [Protocolo][protocol] · [Cues][motions] · [Reações e topologia][design]

O mixer arbitra runtime → estado persistente → cue → procedural → fala → controle direto. O jogo de parâmetros em PSD2Live usa exports de override sem contrato público estável nesse build. A documentação registra que gaze do runtime pode se somar depois do override e descreve neutralização de gaze durante hold direto. É um caso de regressão para Avatar, cujo Core já tem arbitragem por fonte/prioridade/TTL. Testar a ordem no adaptador específico e manter a identidade semântica em uma tabela por rig. [Mixer][mixer] · [Arbitragem e limites][avatardoc] · [Candidato Avatar estudado na PR #25](https://github.com/BloomRX/Lia-Avatar/tree/6f4e3c5de53485b998a8448e58a8d44b05e85615)

## 4. Fala, visemas e interrupção

PCM mono s16le, relógio de amostras, início agendado com 100 ms de antecedência e mensagens de texto por offset/amostra. RMS dirige abertura. LPC estima F1/F2 quando a janela tem energia e poucos cruzamentos, e o código suaviza pesos A/I/U/E/O usando referências escaladas para uma voz. Isso gera trajetória de visemas aproximada, sem timestamps de fonemas nem validação em português. O renderer para as fontes na troca/abort e identifica áudio e legenda por geração. O daemon cancela trabalho anterior na fila. O mute preserva a animação do visema. A especificidade das vogais e o protocolo de cancelamento devem ser avaliados separadamente. [Analisador][lipsync] · [Relógio e reprodução][audio] · [Daemon e cancelamento][daemon] · [Sink por amostras][sinks] · [Casos E2E escritos][audiotest]

Delta para Lia. Manter Kokoro sob supervisão do Stage e alimentar o PCM já reproduzido no contrato existente de lipsync AV4. Usar `profileId/sessionId/turnId/generation` e uma linha temporal compartilhada entre playout, boca, legenda e histórico. Testar uma implementação autoral de LPC como fallback acústico comparada ao AV4 e à abertura RMS, com áudio PT-BR próprio e vogais orais/nasais separadas. Para barge-in, medir cancelamento→silêncio/fechamento, contagem de frames do turno velho e prefixo efetivamente reproduzido. A substituição de stream implementada é evidência de mecanização do cancelamento. A detecção e a política de interrupção por microfone pertencem à Lia e requerem prova própria. [Baseline Kokoro e turno existente](../../audits/upstream-2026-12-16/DESKTOP.md#state-tree-personalidade-e-gates)

## 5. Cubism para P2LRT v2 e rota do viewer

`moc3.js` lê versões 1–6 e tabela de campos atribuída ao schema público Mochi2D. O conversor mapeia canvas, malhas/UV/texturas, deformadores, parâmetros/keyforms, draw order, máscaras e glue. Converte sidecars de motion, expressão, física, pose, hit areas e userdata. Limita tamanhos e cardinalidades, verifica referências/ranges e restringe paths ao pacote. A paridade Cubism é parcial. Grupos/composição offscreen v6, glue de blend shapes e alguns chunks avançados de PSD2Live ficam sem tradução. Há diferenças de combinação de pesos para blend shapes com várias restrições e aproximação nas bordas de keyforms. Exigir casos negativos e recibo de perdas antes de expor interoperabilidade. [Leitor .moc3][moc] · [Conversor][convert] · [Escrita P2LRT][p2lrt] · [Limitações][avatardoc]

O importador de HTML obtém apenas os bytes P2LRT e `WEB_UI`, com limite de arquivo, inventaria o rig no WASM distribuído pelo próprio echan e empacota versão conhecida de `p2l.js` e `p2l_runtime.wasm`. O LICENSE raiz afirma também copiar runtime a partir do viewer fornecido. O código do pino e `docs/avatar.md` mostram que o runtime do HTML é ignorado. A importação escreve rig, inventário e runtime, com staging e rollback de falhas. Uma pasta de modelo inserida manualmente tem outra superfície de confiança: o renderer carrega o JS daquela pasta. Verificar a origem/versão do build, manter runtime do host independente do pacote de arte e admitir apenas artefatos declarativos provenientes de exportadores conhecidos. [Importação HTML][viewer] · [Importação Cubism][importmodel] · [Publicação do pacote][importfiles] · [Fonte conflitante][license]

## 6. Licenças por componente

| Componente | Direitos e implicações |
|---|---|
| Código echan | MIT para aplicativo, CLI, importador implementado no repo, hooks, Skill, motions autorais, testes e documentação. Preservar aviso. |
| Runtime PSD2Live | `runtime/LICENSE` MIT, separado da aplicação GPL-3.0. O aviso echan identifica extração do viewer Echan v2.3 e fornece hashes. Commit fonte, flags e build reproduzível não foram apresentados. A lista de arquivos de importação não carrega `LICENSE.txt` junto aos dois binários; preservar aviso em qualquer empacotamento futuro autorizado. |
| PSD2Live anterior e atual | A pesquisa LangCore registrou app GPL-3.0, módulos MIT e uma rota de exportação que dependia de Core proprietário baixado à parte. O PSD2Live atual separa runtime MIT e declara ausência do SDK proprietário no repositório estudado. Essas observações descrevem pinos e vias diferentes. |
| Cubism e Mochi2D | echan atribui a tabela de campos à documentação MIT de Mochi2D e declara que não distribui nem executa seu motor. SDK/Core e Editor oficiais têm termos próprios. Separar regras de publicação com SDK, risco de engenharia reversa/patentes, termos de aplicações expansíveis e direitos por modelo. O relatório técnico não conclui liberação jurídica do parser. |
| Personagem, arte e assets | Rig, viewer, partes, roupas, expressões, ícones e preview E-chan reservados a shino369. A licença limita o release do modelo a uso pessoal, local e não comercial. O conceito original é de ZipZipPipe, sem cessão. Fonte Yusei Magic OFL-1.1. Presets de voz, prompts, amostras e pesos demandam evidência própria de direitos. O guia atribui Fish Audio Community License a Drama-3-Japanese e identifica opções Irodori; ausência de licença/pino por preset impede seu reaproveitamento nesta tarefa. |

Os hashes dos blobs no pino foram verificados independentemente em streaming, somente leitura. `p2l.js` SHA-256 `a550ebd265b84fb1d297727c0dbd942071d56191bad4ea3a19a21cd66e3086a2`. `p2l_runtime.wasm` SHA-256 `6f29c627ab706b0c4215835af74b053d377e60c6867af73b08473093c79aae66`. Igualdade de bytes com o aviso atesta integridade do pin. [Licença echan][license] · [Aviso runtime][runtime] · [Runtime PSD2Live MIT][psdlicense] · [Avisos PSD2Live atuais][psdnotices] · [LR-FORGE-054 e termos do Core](../langcore-vts-kit/REPORT.md#4-licença-por-componente) · [Publicação Cubism SDK](https://www.live2d.com/en/sdk/license/) · [Voz e licenças][voice]

## 7. IPC, hooks e perfis Windows

HTTP local por socket Unix ou named pipe Windows para daemon e app. Ao contrário de comentários antigos, a rota de produção fornece bearer de 256 bits comparado em tempo constante. `ECHAN_HOME` altera diretório e namespace do pipe Windows, e o nome usa prefixo do token; no POSIX há modos 0700/0600. A segmentação por nome/token e pasta precisa de verificação de ACLs no Windows e de identidade do endpoint. `ECHAN_HOME` dá separação de dados e transporte, sem provar duas sessões Electron concorrentes independentes na mesma conta, dados por perfil Lia ou separação de engine, cuja porta loopback padrão é 8199. O limite de 64 KiB para JSON e o schema fechado ajudam. A documentação lista quota ausente para snapshots/áudio e cues salvos por cliente autorizado. [Paths e bearer][paths] · [Servidor][server] · [Servidores e limites][design]

Renderer isolado, sandbox, sem Node, preload com mensagens fixas, CSP e bloqueio de navegação/novas janelas. Os hooks suportam escopos por projeto para Claude Code/Codex, agy por projeto e dsh via bridge, conforme instalador. Podem abrir daemon destacado, ler insumos por harness/transcrição e alimentar notas e voz. Há filtragem/redação, que precisa de casos de privacidade próprios antes de qualquer integração. O daemon encerra após 30 min ocioso e pode religar componentes por configuração. Na Lia, preferir evento mínimo já mediado pelo Hub e pelo executor existente, com allowlist e consentimento explícito. Testar o app empacotado com conta padrão, ACL de pasta/pipe, token errado, perfil trocado, credencial expirada, cancelamento/filas e afirmação de zero conteúdo de transcrição em logs ou no endpoint de outro perfil. [Preload][preload] · [Hook][hook] · [Escopos][targets] · [Daemon][daemon] · [Política de segurança][security]

## 8. Comparação por fronteira

| Dono | Base Lia reaproveitada | Próximo delta |
|---|---|---|
| Lia Desktop/Stage | Host Electron com voz/persona e VRM. State Tree é referência de contrato para turnos e ação local. | Overlay e consentimento, preferências por perfil, política local de reação tipada, cancelamento do turno e visualização de recuperação. Transições determinísticas de idle → olhar/toque → postura → retorno, com TTL, cooldown e dedup. |
| Avatar | Core AV1 já arbitra por origem/prioridade/TTL. AV3b e AV4 dão os baselines 2D, máscaras, expressões e fala. | Capabilities e bindings abstratos para gesto, expressão, olhar, visemas e roupa, com identificação de rig, reset e teste de conflito por peso. Avaliar adaptador P2LRT opcional somente após proveniência e QA, preservando backend nativo e VRM. |
| Forge | C2/C3, raster/rig2d, exportando arte e rig com versão, e bancada já estabelecida. | Presets semânticos autorados, manifesto de origem, importação de artefato em staging e relatório de perdas do conversor. Testar arte própria e preservar PSD/edições. |
| Agent Hub | Distribuição de capacidades e execução supervisionada. | Publicar esquema pequeno de comandos com escopo e recibos. Reusar identidade do executor. Consentimento e rota visual ficam com a Lia. |
| Studio | Sessão/projeto, Studio V2, eventos e supervisão. | Consumir eventos opt-in com poucos campos, vínculo com sessão e coalescência. Evitar que animações, eventos de progresso ou síntese alterem execução ou estado de projeto. |

[Amostra de contratos e pinos por produto, PR #25](https://github.com/BloomRX/Lia-Research/pull/25) · [Estado da missão 07/07A](https://github.com/BloomRX/Lia-Avatar/pull/1) · [Execução e recuperação Lia](../../audits/upstream-2026-12-16/STUDIO-HUB-ALETHE.md)

## 9. Bancada e compatibilidade

No pino, app em Electron 45 na faixa declarada, Node ≥24 para CLI/daemon e pnpm 12.14.0. Renderização com WebGL/Chromium e WASM. Windows 11 é alvo documentado. CI versionado executa análise estática/unitários Windows e Linux. E2E Electron requer modelo externo e fica fora daquela CI. Hardware de referência para TTS Vulkan citado é RTX 5090. O caminho Drama + ASR publicado passa de 20 GiB combinados de RAM/VRAM, inadequado como baseline da máquina. A rota Lia precisa usar o Kokoro já existente e medir overlay com o driver efetivo da RX 580. [Manifesto][package] · [CI][ci] · [Guia de voz][voice]

| Prioridade | Fixture própria e critério |
|---|---|
| P0 overlay e identidade de perfil | Plano quadriculado com regiões opacas, alfa parcial e vazias, janela de fundo de teste, dois monitores em 100/150% DPI. Verificar 100% dos cliques esperados, arraste e restauração após reinício/desconexão de monitor, matriz de isolamento do §7 e custo de leitura de alfa/polling. |
| P0 cues e voz | Pipa ou rig próprio de dois estados, expressões e cinco visemas. Repetir trace sintético determinístico em 30/60/120 Hz, trocar roupa com gesto e fala, invalidar evento antigo, interromper pela metade e entregar chunk atrasado. Exigir traço semântico equivalente, nenhum frame de geração revogada, zero reabertura após restart, registro de latência e concordância de visemas por classe. |
| P0 passagem de formato | Modelo próprio mínimo e viewer de fixture com rig, máscara, draw order, glue e física. Validar inventário, overflows de limite e falha limpa. Incluir offscreen v6 e glue de blend shape como negativos documentados. Comparar pose/pixels sob câmera e composição fixas no baseline disponível e artefato convertido. |
| P1 desempenho | No Electron empacotado Windows, Ryzen 5 5500, 16 GB e RX 580, medir p95 de frame e input, CPU, working set e VRAM, estado focado/oculto/repouso, com Kokoro e sob contenção de produção. Registrar driver, backend Chromium efetivo/alternativa software e diferenças em janela transparente. |

## 10. Decisão pendente e fontes associadas

**ADAPT** para desenho de overlay, relógio e comportamento por eventos nas interfaces existentes. **REFERENCE_ONLY** para IPC/hooks e portabilidade do importador até validação das fronteiras e da proveniência aplicável. `NOT_RUN` para app, suíte upstream, modelos e provas projetadas. A coleta executada foi a leitura estática, verificação de hashes e smoke do watcher. Sem instalação, redistribuição de assets, uso de API paga, alteração de produtos ou decisão de adoção. [Live2D From Image](../live2d-from-image/REPORT.md) · [Mochi2D](../mochi2d/REPORT.md) · [Handoff e checkpoint](../../audits/upstream-2026-12-16/ADENDO-ECHAN-2026-12-17.md)

[main]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/main/main.js
[pointer]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/renderer/pointer.js
[store]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/shared/store.js
[overlaytest]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/e2e/window.e2e.js
[protocol]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/shared/protocol.js
[motions]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/motions.json
[design]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/docs/design.md
[mixer]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/shared/mixer.js
[avatardoc]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/docs/avatar.md
[lipsync]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/shared/lipsync.js
[audio]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/renderer/audio.js
[daemon]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/daemon/daemon.js
[sinks]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/daemon/sinks.js
[audiotest]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/e2e/audio.e2e.js
[moc]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/tools/cubism/moc3.js
[convert]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/tools/cubism/convert.js
[p2lrt]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/tools/cubism/p2lrt.js
[viewer]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/tools/import-viewer.js
[importmodel]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/tools/import-model.js
[importfiles]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/tools/import-files.js
[license]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/LICENSE
[runtime]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/tools/cubism/runtime/LICENSE.txt
[voice]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/docs/voice.md
[paths]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/shared/paths.js
[server]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/main/server.js
[preload]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/src/preload/preload.cjs
[hook]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/hooks/echan/hook.js
[targets]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/install/targets.js
[security]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/.github/SECURITY.md
[package]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/package.json
[ci]: https://github.com/shino369/echan/blob/9f921936d541e080cbb4aa902a3add72fc9d10b6/.github/workflows/test.yml
[psdlicense]: https://github.com/tsunehimatoi/psd2live/blob/52ecd2846ecfd352c47764ee4d03dfc9a1d77ccb/runtime/LICENSE
[psdnotices]: https://github.com/tsunehimatoi/psd2live/blob/52ecd2846ecfd352c47764ee4d03dfc9a1d77ccb/THIRD_PARTY_NOTICES.md
