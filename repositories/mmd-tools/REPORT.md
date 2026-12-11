# MMD Tools (mmd_tools) — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-028` |
| Nome | MMD Tools (mmd_tools) |
| Tipo | repositorio |
| Fonte oficial | https://extensions.blender.org/add-ons/mmd-tools/ |
| Repositório/página | https://github.com/MMD-Blender/blender_mmd_tools |
| Responsável | MMD & Blender Team, UuuNyaa, powroupi, sugiany e colaboradores |
| Versão analisada | 4.5.14 no inventário; 2.10.3 aparece em receita mais antiga |
| SHA completo | f1d8a98db5e185cfa73c9b8a8a67fa42d9eb4b14 |
| HEAD atual | b0ba6ae12fcf4e827f679f2a858875f0a0a4905a |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · release vinculada por tags/commits; cópia histórica não comparada byte a byte |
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
| Licença | GPL-3.0-or-later em mmd_tools/blender_manifest.toml de 4.5.14 |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 4.5.14 no inventário; 2.10.3 aparece em receita mais antiga.
- Atual observada: 4.5.14 release, HEAD posterior.
- Aquisição: Grátis, release e Blender Extensions.

## 2. Funcionalidades

Importa e exporta PMX, VMD e VPD. Suporta morphs e dinâmica MMD, com mapeamento explícito de eixos.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

4.2+ na extensão; Windows x64 candidato. Sem homologação RX 580.

## 5. Automação e integração

Operadores públicos identificados no código fixado: mmd_tools.import_model, mmd_tools.import_vmd e mmd_tools.export_pmx. Testar contexto e importação sem rede.

## 6. Dependências e processamento

bpy, leitura e escrita local de modelos, movimentos e texturas referenciadas. Direitos de modelos PMX independentes.

## 7. Direitos de uso, modificação e redistribuição

C/M/R GPL do programa, avisos e fonte correspondente. Não estende direitos a personagem, textura, movimento ou música MMD. Ativos oficiais de jogo exigem termos próprios.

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
| G · Escopo bloqueado | G para ativos sem direitos |
| H · Pendente | regressão de importação PMX/VMD |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Blender e formatos GLB/VRM para entradas próprias. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://extensions.blender.org/add-ons/mmd-tools/). [Manifesto da tag](https://github.com/MMD-Blender/blender_mmd_tools/blob/f1d8a98db5e185cfa73c9b8a8a67fa42d9eb4b14/mmd_tools/blender_manifest.toml) · [Operadores](https://github.com/MMD-Blender/blender_mmd_tools/blob/f1d8a98db5e185cfa73c9b8a8a67fa42d9eb4b14/mmd_tools/operators/fileio.py).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
