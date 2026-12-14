# Open-LLM-VTuber — interrupção de fala com avatar 2D

| Campo | Valor |
| --- | --- |
| ID | `LR-UI-008` |
| Nome | `Open-LLM-VTuber/Open-LLM-VTuber` |
| Tipo | repositorio |
| Licença | Backend MIT com exceção explícita para modelos Live2D de amostra. Frontend com licença própria baseada em Apache-2.0 e restrições comerciais. Cubism e avatares com termos próprios. |
| Fonte oficial | https://github.com/Open-LLM-VTuber/Open-LLM-VTuber |
| Fontes | `Open-LLM-VTuber/Open-LLM-VTuber@992309c0aa19845960228f880013d4685fde93b5` e `Open-LLM-VTuber/Open-LLM-VTuber-Web@d176e7df2366952e3bacbf12cf9a8b18a4315932` |
| Categoria | Companion Live2D com backend Python e frontend React/Electron separado |
| Projetos beneficiados | Desktop/Waifu, Avatar 2D e VoiceStudio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | REFERENCE_ONLY · avaliar os contratos nas bancadas existentes |
| Decisão de adoção | — nenhuma registrada |
| Versão analisada | `Open-LLM-VTuber/Open-LLM-VTuber@992309c0aa19845960228f880013d4685fde93b5` · HEAD da branch padrão. Release separada: v1.2.1 |
| SHA completo | `992309c0aa19845960228f880013d4685fde93b5` |
| Proveniência do SHA | **medido por nós** via GitHub GraphQL, árvore e leituras no pin |
| HEAD atual | `992309c0aa19845960228f880013d4685fde93b5` |
| Data | 2026-12-14 |
| Última verificação | 2026-12-14 |
| Upstream conferido | 2026-12-14 · branch padrão e última release estável |
| Confiança | Alta para os arquivos citados. Empacotamento, desempenho e estabilidade seguem sem confirmação própria. |
| Próxima revisão | 2027-02-12 ou no gate da bancada citada |

## Evidências e oportunidades

O backend FastAPI mantém tarefas por cliente ou grupo. A interrupção cancela a tarefa ativa, notifica clientes e mantém o prefixo que chegou a ser emitido conforme o caminho de histórico. O frontend limpa a fila, para áudio e lip sync e envia um sinal de interrupção. O padrão aproveitável é fechar o cancelamento nos dois lados, usando o mesmo identificador de fala para rejeitar mensagens atrasadas nos adaptadores existentes da Lia. [Backend](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber/blob/992309c0aa19845960228f880013d4685fde93b5/src/open_llm_vtuber/conversations/conversation_handler.py#L112-L190) · [Frontend, pin próprio](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber-Web/blob/d176e7df2366952e3bacbf12cf9a8b18a4315932/src/renderer/src/hooks/utils/use-interrupt.ts)

O manifesto e a árvore mostram ASR/TTS/LLM selecionáveis, com adaptadores para sherpa-onnx e Ollama. O instalador Windows é anunciado no release de 26/08/2025. Compatibilidade do HEAD, disponibilidade offline dos modelos, latência e qualidade pt-BR/AMD permanecem sem ensaio. [Manifesto](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber/blob/992309c0aa19845960228f880013d4685fde93b5/pyproject.toml) · [Release v1.2.1](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber/releases/tag/v1.2.1)

## Direitos e teste focal

O [LICENSE do backend](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber/blob/992309c0aa19845960228f880013d4685fde93b5/LICENSE) declara MIT para o projeto e exclui os modelos Live2D de amostra. O [LICENSE do frontend](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber-Web/blob/d176e7df2366952e3bacbf12cf9a8b18a4315932/LICENSE) requer licença comercial separada para hospedar cobrando, certas redistribuições ou incorporação em produto comercial. As cópias de Cubism Core/Framework e os personagens exigem seus próprios termos. Manter o fluxo como referência. Um teste do Desktop pode usar o Kokoro e um avatar próprio, com corte no meio de frase, reconexão e chegada tardia do último frame. [Modelos Live2D](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber/blob/992309c0aa19845960228f880013d4685fde93b5/LICENSE-Live2D.md) · [Cubism Core no frontend](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber-Web/blob/d176e7df2366952e3bacbf12cf9a8b18a4315932/src/renderer/WebSDK/Core/LICENSE.md)
