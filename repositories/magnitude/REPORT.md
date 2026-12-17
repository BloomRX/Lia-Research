# Magnitude

| Campo | Valor |
|---|---|
| ID | `LR-AGENT-033` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P1 |
| Categoria | agents |
| Projetos beneficiados | Lia Model Lab, Agent Hub, Studio |
| Fontes | [Árvore no pino](https://github.com/magnitudedev/magnitude/tree/1c317ad45851a8d34c29012d4fc6db3f77b59b33) · [Releases oficiais](https://github.com/magnitudedev/magnitude/releases) |
| SHA completo | `1c317ad45851a8d34c29012d4fc6db3f77b59b33` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** — GitHub API e árvore no pino |
| HEAD atual | `1c317ad45851a8d34c29012d4fc6db3f77b59b33` |
| Versão/commit analisado | `1c317ad45851` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `1c317ad45851` · estável `@magnitudedev/cli@0.3.36` · pré-release `—` |
| Recomendação | **REFERENCE_ONLY** |
| Licença | Apache-2.0 |
| Confiança | Alta para evidência estática citada. Desempenho e ambiente-alvo pendentes. |

## 1. Identificação e escopo

A ficha descreve motor de inferência e spill, com base na árvore e documentação fixadas no cabeçalho.

## 2. Evidência e estrutura observada

O repositório fornecido é o motor local para modelos de linguagem. No pino `1c317ad45851a8d34c29012d4fc6db3f77b59b33`, há kernels Vulkan no código e lógica Rust de fila, leituras antecipadas e recuperação de especialistas MoE. A interface de hardware informa/detecta backends. O README descreve distribuição VRAM → RAM → SSD, lê pesos antecipadamente e anuncia redução de KV em ociosidade. As afirmações de ganho, ausência de desgaste e desempenho em SSD permanecem como alegações do autor. O mecanismo de spill para especialistas MoE não estabelece capacidade equivalente em modelos densos. A seleção de GGUF é limitada às famílias suportadas, cujas licenças e as dos modelos auxiliares de speculative decoding são independentes do Apache-2.0 do motor. [Motor Vulkan](https://github.com/magnitudedev/magnitude/tree/1c317ad45851a8d34c29012d4fc6db3f77b59b33/inference/engine/kernels/kernels/vulkan) · [Prefetch Rust](https://github.com/magnitudedev/magnitude/blob/1c317ad45851a8d34c29012d4fc6db3f77b59b33/inference/engine/executor/src/experts/watcher/prefetch.rs) · [README](https://github.com/magnitudedev/magnitude/blob/1c317ad45851a8d34c29012d4fc6db3f77b59b33/README.md#how-does-it-run-models-that-dont-fit-in-memory) · [Apache-2.0](https://github.com/magnitudedev/magnitude/blob/1c317ad45851a8d34c29012d4fc6db3f77b59b33/LICENSE)

## 3. Dependências e fronteiras

**Compatibilidade CPU e Vulkan.** O motor lista Windows x64 e CPU x86-64-v2, compatibilidade de instruções plausível para o Ryzen. A documentação geral diz Vulkan 1.1, mas a do motor exige Vulkan 1.3 no loader e dispositivo, recursos de subgrupo, tipos/storage inteiros, layout explícito de workgroup e orçamento de memória. Polaris/GCN4 consta como alvo; a seção de conformidade diz que GCN de 64 lanes só teve validação offline. O registro RX 580 no inventário é de referência para o dispositivo, sem resultado nessa configuração. ROCm e CUDA são dispensáveis no caminho CPU/Vulkan. Com 16 GB, iniciar por modelo pequeno que caiba em RAM. Modelo, contexto, armazenamento e contenção determinam o limite real. [Visão de hardware](https://github.com/magnitudedev/magnitude/blob/1c317ad45851a8d34c29012d4fc6db3f77b59b33/docs/hardware.mdx#L27-L41) · [Vulkan e lista de dispositivos](https://github.com/magnitudedev/magnitude/blob/1c317ad45851a8d34c29012d4fc6db3f77b59b33/inference/docs/compatibility.md#vulkan) · [Conformidade pendente](https://github.com/magnitudedev/magnitude/blob/1c317ad45851a8d34c29012d4fc6db3f77b59b33/inference/docs/compatibility.md#pending-conformance) · [Inventário RX 580](https://github.com/magnitudedev/magnitude/blob/1c317ad45851a8d34c29012d4fc6db3f77b59b33/assets/hardware/inventory.json#L611-L625)

## 4. Adequação ao Lia

Manter `llama.cpp` como baseline de bancada. No pino `e2dd959dea2a65f86019e6e99ad0c593d58eded1` ele já expõe alocação de camadas em VRAM, CPU para MoE e mapeamento de arquivos. O diferencial a medir é a política de prefetch e admissão por níveis em vez de apenas a presença de CPU/GPU/SSD.

## 5. Build, testes e CI

Usar o mesmo GGUF com SHA-256, quantização, prompt, janela, lote, paralelismo e parâmetros de geração. Medir CPU primeiro, depois Vulkan com registro de driver, recursos e backend efetivo; registrar TTFT, tok/s de prefill e decode, p95, pico e ociosidade de RAM/VRAM, leituras e gravações do SSD, carga do CPU e redução de desempenho ao coexistir com rotina interativa. Usar ensaios frio/quente, sem exceder o orçamento do Hub. Testar MoE com spill em uma segunda faixa, após a liberação de recursos e do modelo, com execução sem drafter como controle. O Lab/Research mede; Hub fornece admissão; Studio e Lia poderiam consumir a capacidade local já exposta pelos contratos existentes após teste. Sem instalação ou homologação nesta rodada. [llama.cpp, opções da CLI](https://github.com/ggml-org/llama.cpp/blob/e2dd959dea2a65f86019e6e99ad0c593d58eded1/tools/cli/README.md)

## 6. Riscos e caso negativo

Registrar fallback efetivo por teste e falha explícita para backend indisponível.

## 7. Maturidade e recomendação

O adendo classifica prioridade separadamente da recomendação de reaproveitamento. A revisão de código/licença cobre os componentes e links citados nesta ficha.

## 8. Próximos passos

Aplicar o teste mínimo ao contrato existente e encaminhar o resultado ao responsável indicado no handoff.

## 9. Execução nesta rodada

Inspeção estática e consulta ao monitor. Execução de upstream, medições no alvo Windows e adoção pendentes.

## 10. Checkpoint

[Pinos, ordem de transferência e procedimento de monitoramento](../../audits/upstream-2026-12-16/ADENDO-2026-12-17.md).
