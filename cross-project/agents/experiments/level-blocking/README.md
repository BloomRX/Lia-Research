# Prova da planta 2D ao blocking em Godot

Hipótese do vídeo, em 20:39–20:57. Uma planta 2D pode preceder a revisão de volume em 3D. A prova opõe **conectividade por célula** à **passagem física de uma cápsula** a partir do mesmo dado.

## Reprodução

Godot 4.7.2 estável, GodotPhysics3D e execução headless em Linux x86-64.

```bash
# nesta pasta, com `project.godot` e `prova.gd` juntos (no pacote era `--path provas-video`)
godot --headless --path . --script res://prova.gd
```

O log bruto da primeira falha ficou em `falha-fixture-inicial.json` — o `.log` original permanece no pacote porque `*.log` é
ignorado pelo `.gitignore` desta base, e o conteúdo vai inteiro no JSON para a evidência continuar legível na base pública.

O teste gera paredes de 1 m de largura como colisores estáticos 3D e usa uma cápsula de 1,16 m de diâmetro. O primeiro percurso usa busca em largura na grade. O segundo usa a mesma busca com interseção estática nos centros e varredura da cápsula nas arestas. O terceiro caso é o controle sem caminho. Nenhum asset externo foi usado.

| Fixture | Células na rota lógica | Células na rota física | Resultado |
|---|---:|---:|---|
| Área aberta com faixa de 3 m | 5 | 5 | Passa em ambos |
| Gargalo de 1 m | 5 | 0 | Interseção da cápsula em `4,2` e rota rejeitada |
| Barreira completa | 0 | 0 | Rejeitada nos dois modos |

O JSON repetiu byte a byte após novo ensaio. O primeiro desenho deixou spawn e meta a 0,5 m das paredes externas. A cápsula também intersectou nesses extremos e o controle positivo falhou, com status 1. O log inicial está preservado. O fixture final deslocou ambos um ladrilho em direção ao centro. O caso de gargalo continua falhando na física pela razão planejada.

**Gate candidato Studio.** Um artefato pode ter conectividade topológica e ainda falhar para o perfil físico da personagem. Registrar ID do perfil, diâmetro, células/fontes, causa de rejeição e distâncias físicas quando disponíveis. Acompanhar também regiões de spawn/meta. A prova mede colisores, interseção e varredura da forma no runtime headless. Movimento real, degraus, rampas, navmesh, IA, desempenho da GPU, experiência humana e Windows ainda precisam ser avaliados.
