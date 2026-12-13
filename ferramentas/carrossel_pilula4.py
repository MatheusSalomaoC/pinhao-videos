"""Carrossel da Pílula nº 4 (exploração). Uso: python3 carrossel_p4.py"""
src=open('/tmp/v/carrossel.py').read().split("slides = []")[0]
exec(src)
NUM=4
OUT='/tmp/v/car4'; os.makedirs(OUT,exist_ok=True)
slides=[]; TOTAL=9
def tit(d,txt,y,cor,size=100): return bloco(d,60,y,txt,anton(size),cor,960,gap=1.12)+36

im,d=base(AMARELO); d.rectangle([0,H-40,W,H],fill=ROXO)
nome(im,60,60,520); logo(im,W-260,36,270)
d.text((60,330),'PÍLULA VERMELHA',font=anton(70),fill=VERM); d.text((60,420),'Nº 4',font=anton(70),fill=ROXO)
y=tit(d,'EXPLORAÇÃO',520,ROXO,150)
y=bloco(d,60,y+10,'O patrão paga tudo certinho. Ainda assim existe exploração?',gel(54,'Bold'),VINHO,940)
d.rounded_rectangle([60,y+40,760,y+130],20,fill=VERM); d.text((90,y+56),'DESLIZE E ENTENDA  →',font=anton(46),fill=CREME_CL)
bloco(d,60,H-210,'Versão em vídeo (45 s) no nosso perfil.\nAqui você vê a conta completa, com as fontes.',gel(32,'Medium'),VINHO,900,gap=1.35)
slides.append(im)

im,d=base(CREME); faixa_topo(im,d,ROXO)
y=tit(d,'UMA PALAVRA, DOIS SENTIDOS',170,ROXO,96)
y=bloco(d,60,y+10,'No dia a dia, exploração lembra abuso: calote, humilhação, hora extra sem pagar. Tudo isso é grave e é ilegal.',gel(48),VINHO,960)
d.rounded_rectangle([60,y+40,W-60,y+330],24,fill=CREME_CL,outline=OCRE,width=4)
bloco(d,90,y+70,'Marx fala de algo mais amplo, que acontece mesmo quando o salário é pago corretamente e em dia.',gel(44,'Bold'),VERM,900)
rodape(im,d,2,TOTAL); slides.append(im)

im,d=base(NOITE); faixa_topo(im,d,AMARELO,True)
y=tit(d,'A CONTA DE MARX',170,ROSA,100)
y=bloco(d,60,y+10,'Jornada de 12 horas. Em 6, o trabalhador repõe o próprio salário. Nas outras 6, trabalha para o capitalista.',gel(44),ROSA,960)
bx,by,bw,bh=60,y+50,960,180
d.rounded_rectangle([bx,by,bx+bw//2,by+bh],18,fill=LILAS); d.rounded_rectangle([bx+bw//2,by,bx+bw,by+bh],18,fill=AMARELO)
d.text((bx+40,by+18),'6 HORAS',font=anton(66),fill=NOITE); d.text((bx+40,by+100),'trabalho necessário',font=gel(32,'Bold'),fill=NOITE)
d.text((bx+bw//2+40,by+18),'6 HORAS',font=anton(66),fill=VINHO); d.text((bx+bw//2+40,by+100),'sobretrabalho',font=gel(32,'Bold'),fill=VINHO)
d.text((60,by+bh+50),'6 ÷ 6 = 100%',font=anton(130),fill=AMARELO)
bloco(d,60,by+bh+220,'Essa é a taxa de exploração: o tempo que fica com o capitalista dividido pelo tempo que paga o salário.',gel(38),ROSA,960)
rodape(im,d,3,TOTAL,True); slides.append(im)

im,d=base(VERM); d.text((60,56),'PÍLULA VERMELHA · Nº 4',font=anton(34),fill=AMARELO); d.rectangle([60,108,260,114],fill=AMARELO)
y=tit(d,'O GRAU DE EXPLORAÇÃO',170,CREME_CL,104)
y=bloco(d,60,y+10,'Para Marx, a taxa de mais-valia é a medida exata do grau de exploração da força de trabalho pelo capital.',gel(52,'Medium'),CREME_CL,960)
d.rounded_rectangle([60,y+50,W-60,y+380],28,fill=NOITE)
bloco(d,100,y+90,'Não depende de o patrão ser bom ou mau: é uma relação de trabalho, e dá para medir.',gel(42),ROSA,880)
d.text((100,y+270),'O Capital, Livro 1, cap. 7',font=anton(46),fill=AMARELO)
rodape(im,d,4,TOTAL,True); slides.append(im)

im,d=base(CREME); faixa_topo(im,d,ROXO)
y=tit(d,'18% OU 100%?',170,ROXO,120)
y=bloco(d,60,y,'No exemplo de Marx: 410 em máquinas e materiais, 90 em salários e 90 de mais-valia.',gel(44),VINHO,960)
d.rounded_rectangle([60,y+40,520,y+330],24,fill=CREME_CL,outline=OCRE,width=4)
d.text((90,y+60),'SOBRE TUDO',font=anton(40),fill=MARROM); d.text((90,y+110),'18%',font=anton(130),fill=MARROM); d.text((90,y+270),'90 ÷ 500',font=gel(30,'Medium'),fill=MARROM)
d.rounded_rectangle([560,y+40,W-60,y+330],24,fill=AMARELO)
d.text((590,y+60),'SOBRE OS SALÁRIOS',font=anton(40),fill=VINHO); d.text((590,y+110),'100%',font=anton(130),fill=VERM); d.text((590,y+270),'90 ÷ 90',font=gel(30,'Medium'),fill=VINHO)
bloco(d,60,y+380,'A conta certa da exploração é a segunda: compara o tempo não pago com o tempo pago.',gel(40,'Bold'),VERM,960)
rodape(im,d,5,TOTAL); slides.append(im)

im,d=base(NOITE); faixa_topo(im,d,AMARELO,True)
y=tit(d,'COMO A EXPLORAÇÃO AUMENTA',170,ROSA,92)
cards=[('ESTICAR A JORNADA','Mais horas por dia, com o mesmo salário: cresce o tempo não pago.'),
       ('APERTAR O RITMO','Metas e máquinas: produzir mais no mesmo tempo.'),
       ('BARATEAR O QUE VOCÊ CONSOME','Se comida e moradia custam menos, o salário "repõe" em menos horas e sobra mais tempo para o patrão.')]
for tt,tx in cards:
    d.rounded_rectangle([60,y,W-60,y+235],26,fill=CARTAO,outline=LILAS,width=3)
    d.text((100,y+22),tt,font=anton(44),fill=AMARELO); bloco(d,100,y+84,tx,gel(36),ROSA,880,gap=1.25)
    y+=262
rodape(im,d,6,TOTAL,True); slides.append(im)

im,d=base(CREME); faixa_topo(im,d,ROXO)
y=tit(d,'AQUI: A DISPUTA PELA JORNADA',170,ROXO,92)
y=bloco(d,60,y,'No país, o teto semanal de trabalho cai de 44 para 42 horas em 16/12 (e para 40 em 2027), sem corte de salário para quem ganha por hora ou peça.',gel(44),VINHO,960)
d.rounded_rectangle([60,y+40,W-60,y+380],28,fill=AMARELO)
bloco(d,100,y+80,'Pela lógica de Marx, com o resto igual, menos horas pelo mesmo salário reduz o tempo não pago.',gel(44,'Bold'),VINHO,880)
bloco(d,100,y+270,'O STF julga a transição entre segunda (14) e terça (15).',gel(34,'Medium'),VINHO,880)
rodape(im,d,7,TOTAL); slides.append(im)

im,d=base(CREME_CL); faixa_topo(im,d,ROXO)
y=tit(d,'BIBLIOGRAFIA',170,ROXO,100)
refs=[('MARX, Karl. O Capital, Livro 1 (1867), cap. 7.','Seção 1: "O grau de exploração da força de trabalho". Seção 2: o exemplo de 410 + 90 + 90. marxists.org/portugues/marx/1867/capital/livro1'),
      ('MARX, Karl. O Capital, Livro 1 (1867), cap. 9.','A taxa e a massa da mais-valia. marxists.org/portugues/marx/1867/capital/livro1'),
      ('MARX, Karl. Salário, Preço e Lucro (1865).','Capítulo sobre a produção da mais-valia. marxists.org/portugues/marx/1865/salario'),
      ('MARX, Karl. Trabalho Assalariado e Capital (1849).','Leitura curta para começar.'),
      ('Escala 5x2: 4oito, 14/12/2026; TV Sim Brasil, 12/12/2026.','Datas e horas do teto semanal.')]
y+=20
for a,b in refs:
    y=bloco(d,60,y,a,gel(36,'Bold'),VERM,960,gap=1.2); y=bloco(d,60,y+2,b,gel(30),VINHO,960,gap=1.25); y+=26
rodape(im,d,8,TOTAL); slides.append(im)

im,d=base(AMARELO); d.rectangle([0,H-40,W,H],fill=ROXO)
logo(im,W//2-150,70,400)
y=470; y=bloco(d,60,y,'AGORA VEJA O VÍDEO',anton(120),ROXO,960,gap=1.05,anchor_center=True)
y=bloco(d,60,y+70,'A Pílula nº 4 em 45 segundos está aqui no nosso perfil. Assista, compartilhe e mande para quem trabalha com você.',gel(44,'Medium'),VINHO,960,anchor_center=True)
d.rounded_rectangle([160,y+40,W-160,y+140],24,fill=VERM); t='SEGUE @pinhaovermelho'
d.text(((W-d.textlength(t,font=anton(52)))/2,y+60),t,font=anton(52),fill=CREME_CL)
bloco(d,60,y+180,'pinhaovermelho.com.br\nPix: pinhaovermelho@gmail.com\nConteúdo gerado com IA.',gel(30,'Medium'),VINHO,960,gap=1.4,anchor_center=True)
slides.append(im)

for i,s in enumerate(slides,1):
    s.convert('RGB').save(f'{OUT}/pilula4-{i:02d}.jpg',quality=93)
cs=Image.new('RGB',(3*540,3*675))
for i,s in enumerate(slides): cs.paste(s.resize((540,675)),((i%3)*540,(i//3)*675))
cs.save(f'{OUT}/contato.jpg',quality=85)
st=Image.new('RGB',(1080,1920),NOITE); d=ImageDraw.Draw(st)
d.text((60,150),'NOVO NO FEED',font=anton(110),fill=AMARELO); d.rectangle([60,290,360,298],fill=ROSA_VIVO)
st.paste(slides[0].convert('RGB').resize((900,1125),Image.LANCZOS),(90,380))
d.rounded_rectangle([90,1600,990,1740],28,fill=VERM); t='DESLIZE O CARROSSEL  →'
d.text(((1080-d.textlength(t,font=anton(64)))/2,1630),t,font=anton(64),fill=CREME_CL)
t2='explicação completa, com bibliografia'; d.text(((1080-d.textlength(t2,font=gel(36,'Medium')))/2,1780),t2,font=gel(36,'Medium'),fill=ROSA)
st.save(f'{OUT}/story-carrossel-pilula4.jpg',quality=93)
print('ok')
