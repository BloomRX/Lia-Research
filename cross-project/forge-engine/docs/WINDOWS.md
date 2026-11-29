# Protocolo de validação local do Forge Engine

## Perfis e comparabilidade

Referência pedida: Windows 11 x64, Ryzen 5 5500, Radeon RX 580 2048SP 8 GB, RAM 16 GB. As medições desta missão vêm de Linux x64/CPU para as provas integradas, booleana/UV e física/DSP. Não houve acesso ao hardware de referência. Registre modelo exato da placa (incluindo 2048SP), versão de driver, edição/build do Windows, clocks aproximados, Python/Node, executáveis/pacotes, baseline do produto e hash das fixtures. Trave DPI e tamanho de viewport, resoluções, câmera, perfil de cor, FPS, queda de frames e preço do provedor quando aplicável.

Compare três perfis em ordem alternada: (1) CPU sem adapter GPU; (2) GPU normal no Windows e driver aprovado; (3) GPU de hardware superior em experimento de escalabilidade. Para GPU teste render e compute separadamente, enumerando recursos reais: D3D12/Vulkan ou runtime WebGPU e chaves opcionais. A ausência de um adapter ou feature seleciona CPU/fallback antes da execução. Teste sem CUDA e sem depender de backend de PyTorch/ML não homologado. Trate DirectML, ROCm e ZLUDA conforme a aplicação e a versão, com manifests e ensaio isolado. Nenhuma tecnologia ganha suporte por associação a uma API.

## Execução reprodutível

Em PowerShell, dentro do diretório da prova integrada, use Python 3.11+ em ambiente descartável. Scripts principais usam só stdlib. Separe saída fria da cheia.

```powershell
py -3 -B .\verify_lab.py .\saida-windows-a --trials 7
py -3 -B .\verify_lab.py .\saida-windows-b --trials 7
```

Registre resultados de cada variante. Compare hashes entre execuções do mesmo ambiente; entre plataformas compare invariantes e valores com tolerância. Em `beacon.glb`, valide 3 malhas, 24 chaves, quaternions unitários, materiais e geometria fechada nas fixtures. Em PNG, compare alfa, layout, pivô, perfil e contagem de pixels marcados. Em WAV, valide formato, clipping e alinhamento em amostras. Para verificação independente opcional dos GLB, siga o comando Node documentado no experimento.

Em cada perfil, medir n≥7 execuções frias e quentes por cenário, com uma série mais longa para p95/p99. Registre tempo de CPU por etapa, wall time incluindo I/O, p50/p95, pico RSS do processo e filhos, heap e VRAM quando observáveis, tamanhos e localizações do cache e contagem de operações. Cronometrar preview (submissão a apresentação), avaliação de asset, export e validação em colunas distintas. Use Performance Monitor/ETW ou ferramenta já aprovada no Windows. Reportar benchmark de loop e memória sem instrumentação interna se o profiler mudar o comportamento. Medir custo remoto apenas a partir de métricas do provedor visíveis.

| Faixa inicial candidata | Aceite de referência | Medir diferença |
| --- | --- | --- |
| Interação básica | P95 até 33,3 ms por frame visível no cenário de referência ou fallback previsível com qualidade reduzida | Primeira pintura, alteração, arraste, caneta e zoom. Em partida fria, distinguir carregamento de feedback inicial. |
| P0 de kit nativo | 4 direções de atlas, cena, ruído e clipe. Reabertura, situação de falha ou cancelamento e duas execuções sem ferramentas externas | Compare tempo total, tempo por estágio e uso de CPU/RAM com projeto sozinho e ao lado de um editor aberto. |
| Direitos e dados | Retenção de revisões, replay igual por hash em mesmo ambiente e nenhum alerta crítico perdido. | Entradas inválidas, mudança de unidade/eixo, licença insuficiente, falta de provider, geração parcial. |
| Simulação | Erro e ação de bake documentados por fixture. Passos fixos para referência e tolerância entre engines. | Jitter, penetração, energia, tempo de bake, determinismo e custo em níveis low/medium/high. |
| 2D/3D visual e áudio | Comparar atributos de operação e arte, visual por vista e evento. O áudio registra margem de saída e sincronismo. | Avaliação pareada com corpora próprias, além de SSIM/erro de pixel onde fizer sentido. Pacotes com significado interativo precisam de teste no consumidor. |

Os números de orçamento são propostas para o piloto. O proprietário ajusta depois da primeira medição. A migração e o hardware precisam de casos distintos. Cenários de benchmark incluem suave/complexo, pelo menos uma malha inválida, imagens de tamanho crescente, geração em lote, falha de runtime, restart entre etapas e usuário editando enquanto o worker calcula. Uma captura comparativa deve anotar backend, versão, parâmetros, referência, aprovação humana ou estado pendente e links para evidência bruta.
