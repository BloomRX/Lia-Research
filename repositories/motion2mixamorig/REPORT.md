# Motion2MixamoRig — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-041` |
| Nome | Motion2MixamoRig |
| Tipo | repositorio |
| Fonte oficial | https://github.com/MaxLiu22/Motion2MixamoRig/releases/tag/v0.1.8 |
| Repositório/página | https://github.com/MaxLiu22/Motion2MixamoRig |
| Responsável | MaxLiu22 e colaboradores |
| Versão analisada | 0.1.8, inventário cita tag. ZIP histórico não conferido. |
| SHA completo | f05a718188026b06e7ee64b47bab077970444b19 |
| HEAD atual | f05a718188026b06e7ee64b47bab077970444b19 |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · release vinculada por tags/commits; cópia histórica não comparada byte a byte |
| Proveniência | [3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) + fonte oficial. Datas, versão e preço são da consulta. |
| Categoria | ferramenta de produção de personagem e licenciamento |
| Projetos beneficiados | Lia Forge, Lia Research |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **REFERENCE_ONLY** · ver vias e restrições abaixo |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-11-29 |
| Última verificação | 2026-11-29 |
| Próxima revisão | 2027-02-25 (antes de homologar ou distribuir qualquer versão) |
| Licença | Apache-2.0 próprio. GVHMR e SMPL-X para pesquisa não comercial. YOLOv8 AGPL-3.0 no NOTICE; demais pesos e Adobe Mixamo têm termos próprios. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 0.1.8, inventário cita tag. ZIP histórico não conferido..
- Atual observada: 0.1.8; release oficial oferece build macOS Apple Silicon e diz Windows em preparação.
- Aquisição: Código disponível. Assets/contas/registro e eventual contrato comercial separado. Build Windows oficial não disponível para a release lida..

## 2. Funcionalidades

Extração de pose de vídeo/foto, retarget, export e diagnóstico de interseção. Manter retarget como capacidade independente do provedor de recuperação de pose.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Blender 4.2+ para extensão, Python 3.11+ nos metadados; Apple Silicon só no binário oficial 0.1.8. RX 580/PyTorch/ROCm e CPU sem piloto.

## 5. Automação e integração

CLI m2mr via pyproject e add-on próprio. Avaliar apenas interfaces/reuso de código isolável respeitando dependências e direitos.

## 6. Dependências e processamento

GVHMR, SMPL-X, HMR2/RTMPose, YOLOv8 e arquivos Adobe. Inferência local anunciada, com downloads externos de pesos. Não colocar upload no perfil local.

## 7. Direitos de uso, modificação e redistribuição

C/M/R do código Apache com LICENSE/NOTICE e declaração de alterações. Fluxo completo restrito comercialmente. Saídas e FBX Mixamo não recebem direitos do código.

C/M/R significa uso comercial, modificação e redistribuição, sempre no escopo de código, asset, dependência e versão descritos. Fonte instalável e direitos do resultado são verificações independentes.

## 8. Opções de integração

| Via | Parecer |
|---|---|
| A · Incorporar | H |
| B · Instalador | G |
| C · Origem oficial | cond |
| D · Licença do usuário | H |
| E · Somente pesquisa | sim |
| F · Alternativa aberta | sim |
| G · Escopo bloqueado | pipeline completo comercial e build Windows |
| H · Pendente | perfis separados ou licenças comerciais dos pesos |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Conversor/retarget de BVH próprio com movimentos autorizados. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://github.com/MaxLiu22/Motion2MixamoRig/releases/tag/v0.1.8). [NOTICE fixado](https://github.com/MaxLiu22/Motion2MixamoRig/blob/f05a718188026b06e7ee64b47bab077970444b19/NOTICE.md) · [Licença original fixada](https://github.com/MaxLiu22/Motion2MixamoRig/blob/f05a718188026b06e7ee64b47bab077970444b19/LICENSE) · [GVHMR](https://github.com/zju3dv/GVHMR) · [SMPL-X](https://smpl-x.is.tue.mpg.de/).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
