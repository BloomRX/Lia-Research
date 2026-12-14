# ChatdollKit — referência para um consumidor Unity

| Campo | Valor |
| --- | --- |
| ID | `LR-UI-010` |
| Nome | `uezo/ChatdollKit` |
| Tipo | repositorio |
| Licença | Apache-2.0 na raiz do código. UniVRM, complementos da Asset Store, arte, voz, modelos e serviços têm escopos próprios. |
| Fonte oficial | https://github.com/uezo/ChatdollKit |
| Fontes | `uezo/ChatdollKit@e694f443247e0a322ea5f0b5dc4a36838defc20e` |
| Categoria | Toolkit Unity/C# com componentes separados de diálogo, modelo e fala |
| Projetos beneficiados | Avatar 3D e Studio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | REFERENCE_ONLY · avaliar os contratos nas bancadas existentes |
| Decisão de adoção | — nenhuma registrada |
| Versão analisada | `uezo/ChatdollKit@e694f443247e0a322ea5f0b5dc4a36838defc20e` · HEAD da branch padrão. Release separada: v0.8.16 |
| SHA completo | `e694f443247e0a322ea5f0b5dc4a36838defc20e` |
| Proveniência do SHA | **medido por nós** via GitHub GraphQL, árvore e leituras no pin |
| HEAD atual | `e694f443247e0a322ea5f0b5dc4a36838defc20e` |
| Data | 2026-12-14 |
| Última verificação | 2026-12-14 |
| Upstream conferido | 2026-12-14 · branch padrão e última release estável |
| Confiança | Alta para os arquivos citados. Empacotamento, desempenho e estabilidade seguem sem confirmação própria. |
| Próxima revisão | 2027-02-12 ou no gate da bancada citada |

## Evidências e oportunidades

`DialogPriorityManager` separa pedido imediato e fila de prioridade. `SpeechController` coordena síntese, prefetch, reprodução e cancelamento com tokens de cancelamento, enquanto `ModelController` mantém o papel do modelo. Isso exercita a fronteira do SDK geral do Avatar: expor estado e eventos de reprodução a um consumidor Unity, mantendo fala e lógica de conversa no host. [Fila](https://github.com/uezo/ChatdollKit/blob/e694f443247e0a322ea5f0b5dc4a36838defc20e/Scripts/Dialog/DialogPriorityManager.cs) · [Fala](https://github.com/uezo/ChatdollKit/blob/e694f443247e0a322ea5f0b5dc4a36838defc20e/Scripts/Model/SpeechController.cs) · [Modelo](https://github.com/uezo/ChatdollKit/blob/e694f443247e0a322ea5f0b5dc4a36838defc20e/Scripts/Model/ModelController.cs)

## Limites e teste focal

O guia fixa UniVRM, UniTask, Burst, JSON.NET e extensão VRM, e pede template Unity com render pipeline incorporado para o percurso documentado. A release v0.8.16 descreve barge-in e separação de face e voz. Windows/RX 580, URP, lip sync e provedores opcionais ficaram sem ensaio. Rodar um consumidor Unity descartável com VRM e áudio próprios quando a bancada de interoperabilidade chegar ao adaptador Unity. [Guia](https://github.com/uezo/ChatdollKit/blob/e694f443247e0a322ea5f0b5dc4a36838defc20e/README.md) · [Release](https://github.com/uezo/ChatdollKit/releases/tag/v0.8.16) · [Licença](https://github.com/uezo/ChatdollKit/blob/e694f443247e0a322ea5f0b5dc4a36838defc20e/LICENSE)
