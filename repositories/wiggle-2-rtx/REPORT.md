# Wiggle 2 RTX Edition — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-043` |
| Nome | Wiggle 2 RTX Edition |
| Tipo | outro |
| Fonte oficial | https://extensions.blender.org/add-ons/wiggle-2/ |
| Repositório/página | https://mayalhc.github.io/Wiggle2-RTX |
| Responsável | mayalhc e colaboradores |
| Versão analisada | Alternativa sugerida, sem versão usada no 3d-create |
| SHA completo | — |
| HEAD atual | — |
| Proveniência do SHA | **INCOMPLETA_ORGANIZACAO** · ficha de fornecedor ou extensão, sem SHA de distribuição verificado |
| Proveniência | [3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) + fonte oficial. Datas, versão e preço são da consulta. |
| Categoria | ferramenta de produção de personagem e licenciamento |
| Projetos beneficiados | Lia Forge, Lia Research |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **ADAPT** · ver vias e restrições abaixo |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-11-29 |
| Última verificação | 2026-11-29 |
| Próxima revisão | 2027-02-25 (antes de homologar ou distribuir qualquer versão) |
| Licença | GPL-3.0-or-later indicada na plataforma Blender |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: Alternativa sugerida, sem versão usada no 3d-create.
- Atual observada: A página de versões deve ser lida no ambiente final; v2.2.2 aparece no changelog oficial..
- Aquisição: Grátis, Blender Extensions.

## 2. Funcionalidades

Fork de física e bake por osso, loops e manutenção da interface.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Plataforma 4.2+, manutenção Blender 5.x. Validar no Windows e RX 580. Nome RTX não comprova dependência NVIDIA.

## 5. Automação e integração

Uso por extensão e bake. A integração headless exige confirmação no pacote autoral e fixtures próprias.

## 6. Dependências e processamento

Blender; exigências binárias e dependências exatas da versão não auditadas.

## 7. Direitos de uso, modificação e redistribuição

C/M/R do código GPL com avisos e fonte correspondente, respeitada a licença das entradas de rig e animação.

C/M/R significa uso comercial, modificação e redistribuição, sempre no escopo de código, asset, dependência e versão descritos. Fonte instalável e direitos do resultado são verificações independentes.

## 8. Opções de integração

| Via | Parecer |
|---|---|
| A · Incorporar | cond |
| B · Instalador | cond |
| C · Origem oficial | sim |
| D · Licença do usuário | — |
| E · Somente pesquisa | — |
| F · Alternativa aberta | sim |
| G · Escopo bloqueado | — |
| H · Pendente | versão final e benchmark |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Wiggle Bones e Jiggle Physics. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://extensions.blender.org/add-ons/wiggle-2/). [Histórico de versões da extensão](https://extensions.blender.org/add-ons/wiggle-2/versions/).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
