# Amica — transições de gestos VRMA no navegador

| Campo | Valor |
| --- | --- |
| ID | `LR-UI-009` |
| Nome | `semperai/amica` |
| Tipo | repositorio |
| Licença | MIT para a maior parte do código. Modelos, imagens, animações de exemplo e dependências sob termos próprios. |
| Fonte oficial | https://github.com/semperai/amica |
| Fontes | `semperai/amica@b337a9a44f969f6e87636c1b6fd706298df912cb` |
| Categoria | Companion Web com React/Next.js, Three.js e three-vrm |
| Projetos beneficiados | Avatar 3D, Desktop/Waifu e Forge |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | REFERENCE_ONLY · avaliar os contratos nas bancadas existentes |
| Decisão de adoção | — nenhuma registrada |
| Versão analisada | `semperai/amica@b337a9a44f969f6e87636c1b6fd706298df912cb` · HEAD da branch padrão. Release separada: nenhuma release estável retornada pela consulta |
| SHA completo | `b337a9a44f969f6e87636c1b6fd706298df912cb` |
| Proveniência do SHA | **medido por nós** via GitHub GraphQL, árvore e leituras no pin |
| HEAD atual | `b337a9a44f969f6e87636c1b6fd706298df912cb` |
| Data | 2026-12-14 |
| Última verificação | 2026-12-14 |
| Upstream conferido | 2026-12-14 · branch padrão e última release estável |
| Confiança | Alta para os arquivos citados. Empacotamento, desempenho e estabilidade seguem sem confirmação própria. |
| Próxima revisão | 2027-02-12 ou no gate da bancada citada |

## Evidências e oportunidades

O runtime do personagem combina ações VRMA, transição para idle, alvo de olhar e expressão de fala. Os trechos de gesto incluem condições ligadas aos nomes de clipes demonstrativos. Para um adaptador genérico da Lia, externalizar papel, política de retorno e blend para os metadados do clipe. O lip sync mostrado no caminho de reprodução é amplitude aplicada a `aa`. [Runtime](https://github.com/semperai/amica/blob/b337a9a44f969f6e87636c1b6fd706298df912cb/src/features/vrmViewer/model.ts#L369-L432) · [Manifesto](https://github.com/semperai/amica/blob/b337a9a44f969f6e87636c1b6fd706298df912cb/package.json)

## Limites e teste focal

O README documenta navegador/local, vários provedores de voz e LLM e um instalador Windows distribuído por outro repositório. A ficha cobre o código Web fixado. Instalador, áudio, VRAM e navegador em RX 580 ficaram sem ensaio. [README](https://github.com/semperai/amica/blob/b337a9a44f969f6e87636c1b6fd706298df912cb/README.md) · [Licença](https://github.com/semperai/amica/blob/b337a9a44f969f6e87636c1b6fd706298df912cb/LICENSE)

Usar três VRMA próprios com nomes arbitrários em dois rigs, verificar transições, início interrompido e retorno a idle e comparar os logs com a bancada AV1/AV2. Preservar os arquivos VRM/VRMA de demonstração na origem até existir direito verificável.
