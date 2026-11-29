# Voxel Heat Diffuse Skinning — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-031` |
| Nome | Voxel Heat Diffuse Skinning |
| Tipo | outro |
| Fonte oficial | https://www.mesh-online.net/voxel.html |
| Repositório/página | https://www.mesh-online.net/voxel.html |
| Responsável | Mesh Online |
| Versão analisada | 3.5.3, documentado e nome na árvore |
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
| Licença | Licença dividida: Python GPL, utilitário C++ externo explicitamente fora da GPL; EULA de 3.5.3 ainda não lida. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 3.5.3, documentado e nome na árvore.
- Atual observada: 5.1.1 no changelog do fornecedor.
- Aquisição: Compra por assento. Um usuário US$30 lista, US$19,50 observado na Superhive..

## 2. Funcionalidades

Gera pesos por difusão de calor em voxel e alinhamento. Revisar costuras, min/max de influência e malha não-manifold.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Vitrine atual 3.6–5.3; histórico 3.5.3 homologado até 4.2. Fornecedor descreve CPU multicore e executáveis por plataforma; Ryzen/16 GB sem benchmark.

## 5. Automação e integração

Formato textual intermediário e utilitário oficial; confirmar documentação, licença do binário e chamadas autorizadas antes de integrar conformidade.

## 6. Dependências e processamento

Python/bpy e binário C++ com bibliotecas externas não auditadas; executar localmente. BIN não recebe termos GPL do wrapper.

## 7. Direitos de uso, modificação e redistribuição

C/M/R da parte Python conforme GPL. Direitos do executável e redistribuição do pacote completo exigem licença explícita. Nativo usa insumos próprios e valida o resultado.

C/M/R significa uso comercial, modificação e redistribuição, sempre no escopo de código, asset, dependência e versão descritos. Fonte instalável e direitos do resultado são verificações independentes.

## 8. Opções de integração

| Via | Parecer |
|---|---|
| A · Incorporar | H |
| B · Instalador | G |
| C · Origem oficial | cond |
| D · Licença do usuário | cond |
| E · Somente pesquisa | — |
| F · Alternativa aberta | sim |
| G · Escopo bloqueado | utilitário no bundle sem licença expressa |
| H · Pendente | EULA exata e teste CPU |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Automatic Weights, Data Transfer + Corrective Smooth. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://www.mesh-online.net/voxel.html). [Vitrine e changelog, seção License](https://superhivemarket.com/products/voxel-heat-diffuse-skinning) · [Documentação](https://superhivemarket.com/products/voxel-heat-diffuse-skinning/docs).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
