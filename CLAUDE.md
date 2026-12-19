# Projeto: vídeos curtos 9:16

Responda sempre em português.

## Como funciona
- O usuário manda um roteiro. Leia, analise o tom, o público e o ritmo, e proponha o estilo que melhor serve a ele, usando as 22 @habilidades (ver `habilidades/`). Cada vídeo tem um estilo diferente.
- Formato: 1080×1920, 30 fps, vertical, para TikTok, Reels e Shorts.
- Os vídeos são entregues direto no chat (SendUserFile). Não é preciso subir vídeos para o GitHub.

## Legendas (padrão para histórias)
- Sincronizadas com a fala: aparecem frase a frase ou palavra a palavra, de acordo com o tempo real do áudio.
- Ficam no meio-baixo da tela, na faixa y 1130–1370, centralizadas dentro da área segura. Assim leem quem quiser, sem cobrir o rosto nem a ação principal.
- Área segura: x 60–930, y 220–1500.
  - Topo (0–220): abas e status.
  - Direita (x > 930, y 700–1500): botões de curtir, comentar e compartilhar.
  - Base (y > 1500): @perfil, descrição e música.
- No máximo 2 linhas, cerca de 30 caracteres por linha.
- Estilo aprovado: fonte Poppins SemiBold (600), 50 px, branca, entrelinha de 1,25, centralizada.
  - Sem contorno grosso. Sombra suave: `0 2px 0 rgba(0,0,0,.55), 0 0 14px rgba(0,0,0,.6), 0 0 3px rgba(0,0,0,.9)`.
  - Palavra de destaque em amarelo `#ffd65a`.
  - Fonte vem do pacote npm `@fontsource/poppins`. Exemplo: `projeto/fontes_legenda.png`, painel 1.
- Guia visual: `projeto/zona_segura_9x16.png`.

## Regras fixas
- Câmera fluida. Zooms de impacto nunca logo na abertura.
  - Histórias calmas: no máximo 1 ou 2 zooms de impacto.
  - Ação e luta (estilo traço grosso): zooms liberados, quantos servirem ao ritmo dos golpes.
- Não usar a história "A Guardiã".
- Não modifique os repositórios originais. Não presuma que todos os projetos são compatíveis entre si. Não instale serviços pagos nem faça compras. Não execute comandos destrutivos.
