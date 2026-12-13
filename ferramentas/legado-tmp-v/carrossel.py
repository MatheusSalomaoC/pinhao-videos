"""Carrossel Pílula Vermelha (1080x1350) na identidade visual do Pinhão Vermelho.
Uso: python3 carrossel.py  -> grava PNGs em /tmp/v/car/"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1350
OUT = '/tmp/v/car'
os.makedirs(OUT, exist_ok=True)
MARCA = '/tmp/zipm/molde/out/marca/'

AMARELO = (245, 196, 0); ROXO = (90, 31, 130); VERM = (155, 18, 40)
VINHO = (43, 10, 20); CREME = (255, 243, 189); CREME_CL = (255, 251, 230)
NOITE = (27, 10, 37); CARTAO = (42, 18, 55); LILAS = (210, 166, 255)
ROSA = (247, 237, 241); ROSA_VIVO = (255, 107, 128); OCRE = (227, 204, 114)
MARROM = (110, 74, 85)

FA = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
FG = '/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf'


def anton(s):
    return ImageFont.truetype(FA, s)


def gel(s, w='Regular'):
    f = ImageFont.truetype(FG, s)
    f.set_variation_by_name(w)
    return f


def wrap(d, txt, font, maxw):
    out = []
    for par in txt.split('\n'):
        words, cur = par.split(), ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=font) <= maxw:
                cur = t
            else:
                out.append(cur); cur = w
        out.append(cur)
    return out


def bloco(d, x, y, txt, font, cor, maxw, gap=1.28, anchor_center=False):
    lines = wrap(d, txt, font, maxw)
    lh = int(font.size * gap)
    for ln in lines:
        xx = x + (maxw - d.textlength(ln, font=font)) / 2 if anchor_center else x
        d.text((xx, y), ln, font=font, fill=cor)
        y += lh
    return y


def logo(im, x, y, h):
    lg = Image.open(MARCA + 'logo_800.png').convert('RGBA')
    r = h / lg.height
    lg = lg.resize((int(lg.width * r), h), Image.LANCZOS)
    im.paste(lg, (x, y), lg)
    return lg.width


def nome(im, x, y, w):
    n = Image.open(MARCA + 'nome_oficial.png').convert('RGBA')
    r = w / n.width
    n = n.resize((w, int(n.height * r)), Image.LANCZOS)
    im.paste(n, (x, y), n)


def rodape(im, d, n, total, escuro=False):
    cor = LILAS if escuro else MARROM
    d.text((60, H - 70), '@pinhaovermelho', font=gel(28, 'Medium'), fill=cor)
    t = f'{n}/{total}'
    d.text((W - 60 - d.textlength(t, font=gel(28, 'Medium')), H - 70), t, font=gel(28, 'Medium'), fill=cor)


def base(cor):
    im = Image.new('RGB', (W, H), cor)
    return im, ImageDraw.Draw(im)


def titulo(d, txt, y, cor, size=92, maxw=960, x=60):
    return bloco(d, x, y, txt, anton(size), cor, maxw, gap=1.12) + 36


NUM = 3


def faixa_topo(im, d, cor_texto, escuro=False):
    d.text((60, 56), f'PÍLULA VERMELHA · Nº {NUM}', font=anton(34), fill=cor_texto)
    d.rectangle([60, 108, 260, 114], fill=AMARELO if escuro else VERM)


slides = []
TOTAL = 9

# 1 CAPA
im, d = base(AMARELO)
d.rectangle([0, H - 40, W, H], fill=ROXO)
nome(im, 60, 60, 520)
logo(im, W - 60 - 200, 36, 270)
d.text((60, 330), 'PÍLULA VERMELHA', font=anton(70), fill=VERM)
d.text((60, 420), 'Nº 3', font=anton(70), fill=ROXO)
y = titulo(d, 'MAIS-VALIA', 520, ROXO, size=190)
y = bloco(d, 60, y + 30, 'Por que quem produz tanto fica com tão pouco?', gel(58, 'Bold'), VINHO, 940)
d.rounded_rectangle([60, y + 50, 760, y + 140], 20, fill=VERM)
d.text((90, y + 66), 'DESLIZE E ENTENDA  →', font=anton(46), fill=CREME_CL)
bloco(d, 60, H - 210, 'Versão em vídeo (45 s) no nosso perfil.\nAqui você vê o raciocínio completo, com as fontes.', gel(32, 'Medium'), VINHO, 900, gap=1.35)
slides.append(im)

# 2 PONTO DE PARTIDA
im, d = base(CREME)
faixa_topo(im, d, ROXO)
y = titulo(d, 'PRIMEIRO, O SALÁRIO', 170, ROXO, size=100)
y = bloco(d, 60, y + 30, 'Quem não tem fábrica, terra ou navio só tem uma coisa para vender: a sua capacidade de trabalhar. É o que Marx chama de força de trabalho.', gel(50), VINHO, 960)
y = bloco(d, 60, y + 30, 'Como toda mercadoria, ela tem um valor: o que custa para o trabalhador se manter vivo e voltar amanhã (comida, casa, transporte). É mais ou menos isso que aparece no salário.', gel(50), VINHO, 960)
d.rounded_rectangle([60, y + 40, W - 60, y + 230], 24, fill=CREME_CL, outline=OCRE, width=4)
bloco(d, 90, y + 66, 'Já falamos disso na Pílula nº 2: salário e força de trabalho.', gel(42, 'Bold'), VERM, 900)
rodape(im, d, 2, TOTAL)
slides.append(im)

# 3 O EXEMPLO DE MARX (gráfico)
im, d = base(NOITE)
faixa_topo(im, d, AMARELO, True)
y = titulo(d, 'O EXEMPLO DE MARX', 170, ROSA, size=100)
y = bloco(d, 60, y + 20, 'Imagine uma jornada de 12 horas. Nas primeiras 6, o trabalhador cria o valor do próprio salário. Nas outras 6, ele continua trabalhando.', gel(46), ROSA, 960)
bx, by, bw, bh = 60, y + 70, 960, 190
d.rounded_rectangle([bx, by, bx + bw // 2, by + bh], 18, fill=LILAS)
d.rounded_rectangle([bx + bw // 2, by, bx + bw, by + bh], 18, fill=AMARELO)
d.text((bx + 40, by + 20), '6 HORAS', font=anton(70), fill=NOITE)
d.text((bx + 40, by + 110), 'pagam o salário', font=gel(36, 'Bold'), fill=NOITE)
d.text((bx + bw // 2 + 40, by + 20), '6 HORAS', font=anton(70), fill=VINHO)
d.text((bx + bw // 2 + 40, by + 110), 'ficam com o patrão', font=gel(36, 'Bold'), fill=VINHO)
d.text((bx, by + bh + 20), '0h', font=gel(32, 'Medium'), fill=LILAS)
d.text((bx + bw // 2 - 20, by + bh + 20), '6h', font=gel(32, 'Medium'), fill=LILAS)
d.text((bx + bw - 60, by + bh + 20), '12h', font=gel(32, 'Medium'), fill=LILAS)
bloco(d, 60, by + bh + 110, 'Os números são do próprio Marx, em "Salário, Preço e Lucro" (1865): um exemplo para mostrar o mecanismo, não uma média de todos os empregos.', gel(38), ROSA, 960)
rodape(im, d, 3, TOTAL, True)
slides.append(im)

# 4 O QUE É MAIS-VALIA
im, d = base(VERM)
d.text((60, 56), f'PÍLULA VERMELHA · Nº {NUM}', font=anton(34), fill=AMARELO)
d.rectangle([60, 108, 260, 114], fill=AMARELO)
y = titulo(d, 'ISSO É A MAIS-VALIA', 170, CREME_CL, size=110)
y = bloco(d, 60, y + 30, 'É o valor que o trabalhador cria além do que recebe de salário. Ele produz, mas essa parte não é paga.', gel(54, 'Medium'), CREME_CL, 960)
d.rounded_rectangle([60, y + 50, W - 60, y + 440], 28, fill=NOITE)
bloco(d, 100, y + 90, 'Para o capitalista, esse trabalho a mais é de graça: ele vende o que foi produzido, recebe o valor inteiro e só pagou uma parte.', gel(42), ROSA, 880)
d.text((100, y + 340), 'Parte não paga = mais-valia', font=anton(52), fill=AMARELO)
rodape(im, d, 4, TOTAL, True)
slides.append(im)

# 5 DE ONDE SAI O LUCRO
im, d = base(CREME)
faixa_topo(im, d, ROXO)
y = titulo(d, 'DE ONDE SAI O LUCRO?', 170, ROXO, size=100)
y = bloco(d, 60, y + 30, 'Para Marx, o lucro não nasce de vender mais caro. Ele sai dessa parte do trabalho que não é paga.', gel(52), VINHO, 960)
etapas = [('1', 'O trabalhador produz mais valor do que custa o seu salário.'),
          ('2', 'A mercadoria é vendida pelo valor inteiro.'),
          ('3', 'Descontados os custos, o que sobra é o lucro.')]
y += 40
for n, t in etapas:
    d.ellipse([60, y, 140, y + 80], fill=VERM)
    d.text((88, y + 8), n, font=anton(56), fill=CREME_CL)
    bloco(d, 170, y + 4, t, gel(44, 'Medium'), VINHO, 850, gap=1.25)
    y += 170
bloco(d, 60, y + 10, 'Lucro e mais-valia não são a mesma coisa em todos os detalhes (o lucro é a mais-valia contada sobre todo o capital investido), mas a origem é essa.', gel(32), MARROM, 960)
rodape(im, d, 5, TOTAL)
slides.append(im)

# 6 COMO AUMENTAR
im, d = base(NOITE)
faixa_topo(im, d, AMARELO, True)
y = titulo(d, 'COMO O PATRÃO AUMENTA A MAIS-VALIA', 170, ROSA, size=84)
y += 20
cards = [('ALONGAR A JORNADA', 'Mais horas de trabalho no dia. Por isso a luta pela redução da jornada é tão antiga quanto o capitalismo.'),
         ('TRABALHAR MAIS INTENSO', 'Metas, ritmo, máquinas: produzir mais no mesmo tempo, ou o mesmo em menos tempo.')]
for tt, tx in cards:
    d.rounded_rectangle([60, y, W - 60, y + 320], 26, fill=CARTAO, outline=LILAS, width=3)
    d.text((100, y + 30), tt, font=anton(54), fill=AMARELO)
    bloco(d, 100, y + 115, tx, gel(42), ROSA, 880)
    y += 350
bloco(d, 60, y + 10, 'Marx trata disso no Livro 1 de "O Capital" (mais-valia absoluta e relativa).', gel(32), LILAS, 960)
rodape(im, d, 6, TOTAL, True)
slides.append(im)

# 7 AQUI NO ES
im, d = base(CREME)
faixa_topo(im, d, ROXO)
y = titulo(d, 'E AQUI NO ESPÍRITO SANTO?', 170, ROXO, size=100)
y = bloco(d, 60, y + 30, 'Vale para quem carrega navio no porto, trabalha na mineração, na siderurgia, no comércio ou na lavoura de café: sempre que alguém lucra com o seu trabalho, existe essa divisão.', gel(52), VINHO, 960)
d.rounded_rectangle([60, y + 50, W - 60, y + 440], 28, fill=AMARELO)
bloco(d, 100, y + 90, 'Por isso se briga tanto por salário e por jornada.', gel(56, 'Bold'), VINHO, 880)
bloco(d, 100, y + 250, 'É a disputa por quem fica com a riqueza que o trabalho produz.', gel(44, 'Medium'), VINHO, 880)
rodape(im, d, 7, TOTAL)
slides.append(im)

# 8 BIBLIOGRAFIA
im, d = base(CREME_CL)
faixa_topo(im, d, ROXO)
y = titulo(d, 'BIBLIOGRAFIA', 170, ROXO, size=100)
refs = [
    ('MARX, Karl. Salário, Preço e Lucro (1865).', 'Fonte do exemplo das 12 horas. Capítulo "Produção da mais-valia". Texto na íntegra: marxists.org/portugues/marx/1865/salario'),
    ('MARX, Karl. O Capital, Livro 1 (1867).', 'Seção III, sobre a produção da mais-valia absoluta, e Seção IV, sobre a mais-valia relativa. Edição da Boitempo.'),
    ('MARX, Karl. Trabalho Assalariado e Capital (1849).', 'Leitura curta para começar: como o salário e a força de trabalho se relacionam.'),
    ('ENGELS, Friedrich. Resumo de O Capital.', 'Versão resumida do Livro 1, boa porta de entrada.'),
]
y += 30
for a, b in refs:
    y = bloco(d, 60, y, a, gel(42, 'Bold'), VERM, 960, gap=1.22)
    y = bloco(d, 60, y + 4, b, gel(36), VINHO, 960, gap=1.28)
    y += 44
rodape(im, d, 8, TOTAL)
slides.append(im)

# 9 CTA
im, d = base(AMARELO)
d.rectangle([0, H - 40, W, H], fill=ROXO)
logo(im, W // 2 - 150, 70, 400)
y = 470
y = bloco(d, 60, y, 'AGORA VEJA O VÍDEO', anton(120), ROXO, 960, gap=1.05, anchor_center=True)
y = bloco(d, 60, y + 70, 'A Pílula nº 3 em 45 segundos está aqui no nosso perfil. Assista, compartilhe e mande para quem trabalha de sol a sol.', gel(44, 'Medium'), VINHO, 960, anchor_center=True)
d.rounded_rectangle([160, y + 40, W - 160, y + 140], 24, fill=VERM)
t = 'SEGUE @pinhaovermelho'
d.text(((W - d.textlength(t, font=anton(52))) / 2, y + 60), t, font=anton(52), fill=CREME_CL)
bloco(d, 60, y + 180, 'pinhaovermelho.com.br\nPix: pinhaovermelho@gmail.com\nConteúdo gerado com IA.', gel(30, 'Medium'), VINHO, 960, gap=1.4, anchor_center=True)
slides.append(im)

for i, s in enumerate(slides, 1):
    s.save(f'{OUT}/pilula3-{i:02d}.png')

# folha de contato
cs = Image.new('RGB', (3 * 540, 3 * 675), (0, 0, 0))
for i, s in enumerate(slides):
    cs.paste(s.resize((540, 675)), ((i % 3) * 540, (i // 3) * 675))
cs.save(f'{OUT}/contato.jpg', quality=85)
print('ok', len(slides))
