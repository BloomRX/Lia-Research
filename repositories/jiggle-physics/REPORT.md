# Jiggle Physics — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-044` |
| Nome | Jiggle Physics |
| Tipo | repositorio |
| Fonte oficial | https://extensions.blender.org/add-ons/jiggle-physics/ |
| Repositório/página | https://github.com/naelstrof/blender-jiggle-physics |
| Responsável | naelstrof e colaboradores |
| Versão analisada | Citado como alternativa, versão de uso não informada |
| SHA completo | 792db09a22cd5c7dc5b5c1b4eb0ea12c4af3e6b1 |
| HEAD atual | 792db09a22cd5c7dc5b5c1b4eb0ea12c4af3e6b1 |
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
| Licença | GPLv3 do upstream, confirmar declaração exata do manifesto na homologação |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: Citado como alternativa, versão de uso não informada.
- Atual observada: 4.5.3 release oficial.
- Aquisição: Grátis, GitHub e Blender Extensions.

## 2. Funcionalidades

Física Verlet ao vivo em rig e bake. Visualização de sequências e comportamento secundário.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

4.2+ na página; validar performance na máquina Windows, sem requisito NVIDIA demonstrado.

## 5. Automação e integração

Add-on Python, interface de Blender. Pinar nome, versão e validade dos operadores antes de expor no Forge.

## 6. Dependências e processamento

bpy/Blender local, registro de presets e rigs separado. Rede não é requisito conhecido da física.

## 7. Direitos de uso, modificação e redistribuição

C/M/R de código GPL com fonte e avisos, outputs sujeitos aos ativos de origem.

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
| H · Pendente | headless e escape de movimento |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Blender nativo, Wiggle Bones. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://extensions.blender.org/add-ons/jiggle-physics/). [Releases oficiais](https://github.com/naelstrof/blender-jiggle-physics/releases).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
