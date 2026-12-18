from PIL import Image, ImageDraw, ImageFont
L = [("@FluidoMagico","tinta e fumaça com física de fluido real"),("@MundoGaussiano","800 mil splats 3D renderizados no navegador"),
("@Particulas","VFX de partículas: uma fênix de fogo"),("@Desmonte","máquina 3D que funciona, explode e se monta"),
("@RaioX","anatomia de um objeto, peça por peça"),("@FotoPara3D","de uma imagem para um modelo 3D editável"),
("@CenarioAnime","paisagem anime viva, toda em código"),("@ArteViva","pincel sumi-e que vira animação"),
("@Rabisco","desenho traço a traço que ganha vida"),("@BocaSincronizada","a boca segue a fala, sílaba por sílaba"),
("@SuperNitidez","4× mais resolução com Real-ESRGAN"),("@AnimadorExplicativo","matemática que desenha sozinha (Manim)"),
("@QuadroAnimado","o código muda, a animação responde"),("@PrincipiosDeMovimento","os princípios da animação num só pulo"),
("@GSAP","linha do tempo: stagger, morph e trajetória"),("@15EstilosMG","a mesma cena em 5 estilos de motion"),
("@Cinetico","tipografia com peso e ritmo"),("@FilmeDeLancamento","filme de lançamento de um app"),
("@Polimento","do cru ao profissional, lado a lado"),("@DesmontaVideo","descobre como um vídeo foi feito"),
("@Montador","edição cortada no ritmo da música"),("@DiretorDeFilme","um curta em 6 etapas, só com código")]
B = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
R = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
M = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 26)
for i,(n,d) in enumerate(L):
    im = Image.new("RGBA",(1080,1920),(0,0,0,0)); dr = ImageDraw.Draw(im)
    dr.rectangle([0,1806,1080,1920], fill=(8,8,12,215)); dr.rectangle([0,1806,1080,1810], fill=(255,190,110,255))
    dr.text((48,1826), n, font=B, fill=(255,255,255,255)); dr.text((48,1876), d, font=R, fill=(205,205,215,255))
    dr.text((1032,1834), f"{i+1:02d}/22", font=M, fill=(255,190,110,255), anchor="ra")
    im.save(f"legendas/l{i+1:02d}.png")
print("ok")
