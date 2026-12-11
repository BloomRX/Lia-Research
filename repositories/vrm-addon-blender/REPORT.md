# VRM Add-on for Blender — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-029` |
| Nome | VRM Add-on for Blender |
| Tipo | repositorio |
| Fonte oficial | https://vrm-addon-for-blender.info/ |
| Repositório/página | https://github.com/saturday06/VRM-Addon-for-Blender |
| Responsável | Isamu Mogi (saturday06), iCyP e contribuidores |
| Versão analisada | 4.10.2, empacotamento Extension documentado |
| SHA completo | 51aef7c86295d9d98e75511875a27f20f83926d4 |
| HEAD atual | df30f92bf0b7933b201fa66f4160d27aa686433c |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · release vinculada por tags/commits; cópia histórica não comparada byte a byte |
| Proveniência | [3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) + fonte oficial. Datas, versão e preço são da consulta. |
| Categoria | ferramenta de produção de personagem e licenciamento |
| Projetos beneficiados | Lia Forge, Lia Research |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **DIRECT_INTEGRATION_CANDIDATE** · ver vias e restrições abaixo |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-11-29 |
| Última verificação | 2026-11-29 |
| Próxima revisão | 2027-02-25 (antes de homologar ou distribuir qualquer versão) |
| Licença | MIT ou GPL-3.0-or-later no manifesto fixado, com avisos de componentes |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 4.10.2, empacotamento Extension documentado.
- Atual observada: 4.10.5 oficial em 11 nov; HEAD posterior.
- Aquisição: Grátis, Blender Extensions e releases oficiais; opção PyPI documentada.

## 2. Funcionalidades

Import/export VRM e VRMA, humanoide, expressões, MToon e spring bones. Verificar VRM 0.x e 1.0 pelo consumidor.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Extensão 4.2.0–5.3 declarada no manifesto 4.10.2. Instalação Windows documentada; desempenho RX 580 não medido.

## 5. Automação e integração

Operadores de importação/exportação dentro do Blender e distribuição Python bpy-vrm-format. Pinar release e validar VRMA e VRM 1.0 usando fixtures da R06.

## 6. Dependências e processamento

bpy/arquivos locais; ler NOTICE e licenças transitivas por distribuição. Manifesto pede acesso a arquivos.

## 7. Direitos de uso, modificação e redistribuição

C/M/R do código sob opção escolhida, preservar avisos MIT ou cumprir GPL. Termos e metadados do conteúdo VRM permanecem específicos por asset.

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
| H · Pendente | bake Windows e BOM final |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

glTF nativo para GLB; three-vrm para leitura/validação no runtime. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://vrm-addon-for-blender.info/). [Manifesto da tag](https://github.com/saturday06/VRM-Addon-for-Blender/blob/51aef7c86295d9d98e75511875a27f20f83926d4/src/io_scene_vrm/blender_manifest.toml) · [NOTICE da tag](https://github.com/saturday06/VRM-Addon-for-Blender/blob/51aef7c86295d9d98e75511875a27f20f83926d4/Notice.txt) · [Releases](https://github.com/saturday06/VRM-Addon-for-Blender/releases).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
