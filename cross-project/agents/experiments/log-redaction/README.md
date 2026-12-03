# Verificação sintética de recibos antes de persistir

A hipótese é que ocultar por linha não cobre um bloco sensível que termina no fim abrupto do processo. Isso importa para recebimento de logs do executor, diagnósticos de exportação e resultados de CLI. Comparação independente com duas máscaras baseadas nas mesmas regras básicas. A segunda mantém o estado de bloco. Cinco casos originais incluem chave incompleta, query sintética, atribuições e diagnóstico Unicode. Nenhuma credencial, URL de serviço ativo ou saída de produto foi usada.

```sh
python3 -B recibos_sinteticos.py
```

No controle linha a linha, dois casos expuseram o marcador confidencial sintético. A variante com estado não expôs os marcadores e preservou os diagnósticos exigidos nos cinco casos. O bloco incompleto foi sinalizado. O teste não pretende reconhecer todos os formatos sensíveis. Para o DevKit ou Hub, testar leitura em chunks e concorrência, URLs codificadas, varredura antes de enviar e uma regra de falha fechada. Persistir exit code e identificadores de evidência no recibo estruturado, sem persistir corpo bruto em relatório publicável.
