# Wiggle 2 (original) — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-042` |
| Nome | Wiggle 2 (original) |
| Tipo | repositorio |
| Fonte oficial | https://github.com/shteeve3d/blender-wiggle-2/releases |
| Repositório/página | https://github.com/shteeve3d/blender-wiggle-2 |
| Responsável | Steve Miller / shteeve3d |
| Versão analisada | Versão histórica indeterminada; substituído por Wiggle Bones no inventário |
| SHA completo | b95c560f5713a3c66b3edf786a1470b4d86cd4c3 |
| HEAD atual | 02c4f0f1175cff5a6798229e0a5383dfe00f1221 |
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
| Licença | GPLv3 do projeto; exato binário histórico não identificado |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: Versão histórica indeterminada; substituído por Wiggle Bones no inventário.
- Atual observada: 2.2.3 release mais recente encontrada.
- Aquisição: Grátis, GitHub.

## 2. Funcionalidades

Simulação de mola por osso e bake para keyframes.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Release 2023; suporte moderno não estabelecido. Não assumir compatibilidade com 4.2+ ou Windows atual.

## 5. Automação e integração

Script Blender e UI, sem contrato/API estável provada.

## 6. Dependências e processamento

bpy, local; rig e assets independentes.

## 7. Direitos de uso, modificação e redistribuição

Código GPL permite C/M/R com fonte e créditos conforme GPL. Modelos mantêm seus próprios termos.

C/M/R significa uso comercial, modificação e redistribuição, sempre no escopo de código, asset, dependência e versão descritos. Fonte instalável e direitos do resultado são verificações independentes.

## 8. Opções de integração

| Via | Parecer |
|---|---|
| A · Incorporar | — |
| B · Instalador | — |
| C · Origem oficial | sim |
| D · Licença do usuário | — |
| E · Somente pesquisa | sim |
| F · Alternativa aberta | sim |
| G · Escopo bloqueado | — |
| H · Pendente | compatibilidade atual |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Wiggle Bones ou Wiggle 2 RTX. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://github.com/shteeve3d/blender-wiggle-2/releases). [Upstream e licença](https://github.com/shteeve3d/blender-wiggle-2).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
