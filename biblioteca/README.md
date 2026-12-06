# Biblioteca de produção audiovisual e animação

Base de conhecimento para produzir vídeos curtos verticais (9:16, ~60 s) com personagens 2D estilo Gacha Life 2 / Gacha Club, cenários 3D ilustrados, câmera cinematográfica e motion graphics.

Construída a partir do estudo do código e da documentação de 14 repositórios abertos (um dos 15 pedidos não existe) e de 4 repositórios complementares de retenção. Relatório completo: **[RELATORIO.md](RELATORIO.md)**.

## Índice
| Pasta | Conteúdo |
|---|---|
| [00_FERRAMENTAS](00_FERRAMENTAS/INVENTARIO.md) | Inventário: plataforma (Android/navegador/PC), requisitos, custos, licenças, o que foi testado, reutilizar × adaptar |
| [01_CAMERA_E_DIRECAO](01_CAMERA_E_DIRECAO/README.md) | 28 movimentos com valores numéricos, presets por emoção, regra dos 180°, câmera 2.5D para Gacha |
| [02_MOTION_GRAPHICS](02_MOTION_GRAPHICS/README.md) | Opus Motion Library (616 motions), legenda cinética medida, animadores de texto, princípios de movimento |
| [03_EFEITOS_VISUAIS](03_EFEITOS_VISUAIS/README.md) | Impact frame, glitch, olho gigante, glow, rim light, partículas |
| [04_TRAÇOS_E_LINE_ART](04_TRAÇOS_E_LINE_ART/README.md) | Linhas de velocidade (algoritmo), boil, smear, estilos de traço, "em 2s" |
| [05_ANIMACAO](05_ANIMACAO/README.md) | Easings, estrutura de keyframes, rigs, AutoRig, molas para cabelo e roupa |
| [06_MOVIMENTOS_CORPORAIS](06_MOVIMENTOS_CORPORAIS/README.md) | 56 ações com duração, gestos prontos, atuação, movimentos Gacha que não deformam |
| [07_EXPRESSOES_FACIAIS](07_EXPRESSOES_FACIAIS/README.md) | Piscada e sacada em quadros, 9 bocas do lipsync, emotes, microexpressões |
| [08_STORYBOARD](08_STORYBOARD/README.md) | Shot list, decupagem, prompts de imagem e de movimento (i2v), template Gacha 9:16 |
| [09_ROTEIROS](09_ROTEIROS/README.md) | Estrutura "portanto/mas", Truby, cena em triângulo, diálogo e subtexto, revelações |
| [10_RETENCAO_E_NARRATIVA](10_RETENCAO_E_NARRATIVA/README.md) | Psicologia da atenção, scorecard de gancho, zonas seguras 9:16 · **[Método de abertura em 5 s](10_RETENCAO_E_NARRATIVA/METODO_ABERTURA_5S.md)** |
| [11_TRANSICOES_E_EDICAO](11_TRANSICOES_E_EDICAO/README.md) | Transições com duração, mapa SFX→movimento em dB, ritmo, sincronia |
| [exemplos](exemplos/) | Clipes 9:16 renderizados aqui com a Opus Motion Library + captura do Stick Figure Studio |

## Processo de produção (como vou trabalhar em cada vídeo)
1. **Roteirista** (09 + 10): premissa → espinha (pergunta, desejo × necessidade) → batidas "portanto/mas" → **abertura de 5 s pelo método** → revelações crescentes → final que reabre. Checklist de gancho ≥ 10/12.
2. **Diretor cinematográfico** (01 + 08 + 11): decupagem em planos de 2–8 s (1 personagem por plano quando possível) → plano, ângulo e movimento motivado → transições e mapa de som → animatic.
3. **Diretor de animação** (05 + 06 + 07): para cada plano, a "forma no tempo" da ação principal (partida → pico → assentamento), expressões e olhar, animação secundária. Só movimentos que **não deformam** o personagem Gacha.
4. **Motion graphics e VFX** (02 + 03 + 04): camadas de efeito por cima do personagem (overlay com transparência), cartelas e textos na zona segura, efeitos só nos pontos de virada.
5. **Revisão:** teste sem som · zonas seguras · eixo de 180° · promessa = entrega · consistência do personagem (roupa da parte, pulseira, lado do cabelo).

## Regras permanentes
- **Câmera fluida** (preferência do projeto): movimentos contínuos, suaves e motivados. **No máximo 1–2 zooms de impacto por vídeo inteiro**, e **nenhum impacto na abertura**. Detalhes em [01_CAMERA §7](01_CAMERA_E_DIRECAO/README.md#7-estilo-do-projeto-câmera-fluida).
- Identidade visual do personagem **não muda**: efeitos ficam em camadas separadas.
- Efeito forte só em **ponto de virada**.
- **Promessa = entrega:** curiosidade honesta, sem clickbait enganoso.
- Repositórios originais **nunca** são modificados; testes só em cópias.
