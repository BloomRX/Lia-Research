# open-3d-skills — criação programática e inspeção de cena

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-050` |
| Nome | open-3d-skills |
| Tipo | repositorio |
| Fonte oficial | https://github.com/moh4696/open-3d-skills |
| SHA completo | 53beb899e77f65d50160a3765f36f5ddb8b3c19b |
| HEAD atual | 53beb899e77f65d50160a3765f36f5ddb8b3c19b |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · ref main confirmada e árvore lida |
| Upstream conferido | 2026-11-29 · ref principal |
| Categoria | criação 3D por código e evidência visual |
| Projetos beneficiados | Lia Forge, Lia Research, Lia Studio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **ADAPT** · padrões de cena, captura e QA |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-11-29 |
| Última verificação | 2026-11-29 |
| Próxima revisão | 2027-02-25 |
| Licença | MIT |
| Confiança | Alta para evidência estática, pendente para execução |

## 1. Identificação e evidências

Pacote público de instruções e scripts para agentes, com receitas Three.js, análise de página, captura, transparência e movimento. A árvore consultada tem 64 arquivos e 8 skills. Onze fontes Python passaram pelo parser AST da biblioteca padrão. A inspeção de sintaxe mede leitura estática. [Pin](https://github.com/moh4696/open-3d-skills/tree/53beb899e77f65d50160a3765f36f5ddb8b3c19b) · [Hashes e escopo](../../cross-project/forge-engine/results/open-3d-source-survey.json)

## 2. Capacidades e aplicação

| Skill | Técnica observada | Possível reuso |
|---|---|---|
| threejs-scene | Primitivas, componentes, materiais, luz, câmera e receita web. | Gerar cena revisável com IDs, parâmetros e câmera fixa. |
| exploded-view | Seleção por partes, offsets, trajetória de câmera e inspeção visual. | QA de hierarquia, lateralidade, pivôs, folgas e componente selecionado. |
| frame-capture | Captura por quadros com relógio controlável e montagem via FFmpeg. | Render de regressão em tempo fixo, com avisos de codec, versão e recursos. |
| site-check | Playwright para Chrome/Chromium e WebKit, capturas e métricas web. | Smoke no preview, imagens responsivas, erros de console, frame e fallback. |
| alpha-cutout | Chroma key, placa, limpeza do alfa e bordas. | Caso comparável para recorte e transparência, com métrica de vazamento de cor. |
| cursor-rig | Parâmetros de cursor e rig de sobreposição. | Inspeção demonstrativa. Avaliar movimento e edição nos controles existentes. |
| motion-assets | Preparo de arte em movimento e saída consumível. | Contrato de atlas ou clip com duração, pivô, origem e ordem de frames. |
| scroll-film | Fluxo de vídeo guiado por scroll, com geração ou consumo de mídia. | Referência de saída em sequência. Provedor, mídia, direitos e custos são externos ao Forge offline. |

[Documentação de cada skill no pin](https://github.com/moh4696/open-3d-skills/tree/53beb899e77f65d50160a3765f36f5ddb8b3c19b/skills)

## 3. Comparação e integração

img2threejs registra uma reconstrução por etapas a partir de imagem. open-3d-skills expande visualização por partes, captura e smoke de browser. Forge pode combinar receita, resultado esperado, captura em instantes fixos, inspeção independente e histórico. A [prova própria](../../cross-project/forge-engine/experiments/integrated/README.md) testa leitura e animação do GLB no Three.js usando fixture independente. A validação das ferramentas de frame-capture e site-check empacotadas segue pendente.

## 4. Riscos, ambiente e automação

Existem manifestos de plugins de agentes, dependências do ecossistema Node/browser e ferramentas auxiliares Python. FFmpeg, quando utilizado, requer identificação da build e dos codecs. A evidência de revisão aponta para fluxos web, com validação ainda pendente no Electron/Windows da máquina-alvo. A prova do Forge mantém tempo, seed, câmera, perfil de cor e tolerâncias como entradas explícitas.

## 5. Aceite candidato

Comparar fixture assimétrica com três componentes, pivôs, seleção e cinco quadros fixos. Dois consumidores precisam concordar quanto a partes, transform e duração dentro das tolerâncias. Testar GPU, fallback, exportação transparente e falha visível com dependência ausente. O modo de captura deve preservar alertas, contexto do erro e evidência. Usar entrada autoral ou licenciada e gravar perfil da imagem, tempo e ferramenta.

## 6. Reprodutibilidade

A revisão pode ser recomposta com a árvore do SHA fixo, os manifests das oito pastas e o parser AST de Python 3. O [manifesto de evidências](../../cross-project/forge-engine/results/open-3d-source-survey.json) liga arquivos, comprimentos em bytes e hashes.

## 7. Compatibilidade

Os scripts são exemplos para host de agente, ferramentas de imagem e browser. Confirmar dependências declaradas e matriz de runtime antes de um pacote do Forge. A modalidade proposta usa o registro de operações existente e o consumidor Three.js.

## 8. Alternativas

A máquina de captura e inspeção pode ser implementada por métodos equivalentes com `GLTFLoader`, relógio do Forge e captura do host. A validação Khronos é um oráculo estrutural complementar à captura.

## 9. Licenciamento

O arquivo MIT autoriza uso, modificação e distribuição do material coberto com copyright e licença nas cópias ou partes substanciais. A autoria indicada no arquivo é exploraX. Cobertura de modelos, imagens, presets, exemplos, pesos, codecs e serviços depende da origem e dos termos de cada item. Instalação, scripts de terceiros e chamadas a provedor ficaram fora do ensaio. [Licença no commit](https://github.com/moh4696/open-3d-skills/blob/53beb899e77f65d50160a3765f36f5ddb8b3c19b/LICENSE)


## 10. Evidências e pendências

| Afirmação | Qualificação | Referência |
|---|---|---|
| Oito famílias de instruções | CONFIRMED na árvore do pin | [Skills](https://github.com/moh4696/open-3d-skills/tree/53beb899e77f65d50160a3765f36f5ddb8b3c19b/skills) |
| Sintaxe Python em 11 scripts | CONFIRMED por AST, execução permanece pendente | [Hashes](../../cross-project/forge-engine/results/open-3d-source-survey.json) |
| Licença MIT no repositório | CONFIRMED para o material coberto | [LICENSE](https://github.com/moh4696/open-3d-skills/blob/53beb899e77f65d50160a3765f36f5ddb8b3c19b/LICENSE) |
| Paridade em Windows e uso em produção | UNVERIFIED | [Protocolo](../../cross-project/forge-engine/docs/WINDOWS.md) |
