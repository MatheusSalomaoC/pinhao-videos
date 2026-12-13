import math, subprocess, sys, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
src3=open('noticias3.py').read()
exec(src3[:src3.index('# ================= GREVE')])      # helpers, cores, likecard, bus, cal, pill...
exec(src3[src3.index('def build'):src3.index('which=sys.argv')])   # funcao build
DK2=(40,10,22);NIGHT=(28,12,52);INK=(28,6,14)

def house(d,x,y,k):
    if k<=0:return
    rr(d,[x-110*k,y-20*k,x+110*k,y+130*k],10,fill=CREAM);poly(d,[(x-130*k,y-20*k),(x+130*k,y-20*k),(x,y-130*k)],RED2);rr(d,[x-25*k,y+50*k,x+25*k,y+130*k],6,fill=DARK)
    rr(d,[x+45*k,y+10*k,x+85*k,y+50*k],4,fill=YEL)
def P(d,cx,cy,w,h,t,t0,fill,s,size,col):pill(d,cx,cy,w,h,pop((t-t0)/.4),fill,s,size,col)
def BG(d,c):d.rectangle(sc([0,0,W,H]),fill=c)
def mini(d,x,y,c,k=1):
    if k<=0:return
    el(d,x,y-26*k,13*k,c);rr(d,[x-15*k,y-10*k,x+15*k,y+30*k],10*k,fill=c)
def clock(d,cx,cy,r,t,spin=3):
    el(d,cx,cy,r,DARK);el(d,cx,cy,r*.9,WHITE)
    for q in range(12):
        a=q*math.pi/6;line(d,[(cx+r*.74*math.sin(a),cy-r*.74*math.cos(a)),(cx+r*.84*math.sin(a),cy-r*.84*math.cos(a))],DARK,4)
    a=t*spin;line(d,[(cx,cy),(cx+r*.7*math.sin(a),cy-r*.7*math.cos(a))],RED2,6)
    b=a/12;line(d,[(cx,cy),(cx+r*.45*math.sin(b),cy-r*.45*math.cos(b))],DARK,8);el(d,cx,cy,7,DARK)
def bub(d,box,k,fill,tx,ty):
    if k<=0:return
    x0,y0,x1,y1=box;cx=(x0+x1)/2;cy=(y0+y1)/2;w=(x1-x0)/2*k;h=(y1-y0)/2*k
    rr(d,[cx-w,cy-h,cx+w,cy+h],28,fill=fill)
    if k>.8:poly(d,[(x0+6,cy-22),(x0+6,cy+22),(tx,ty)],fill)
def sprout(d,x,y,k,c=GREEN):
    if k<=0:return
    line(d,[(x,y),(x,y-110*k)],c,10)
    poly(d,[(x,y-60*k),(x-80*k,y-100*k),(x-60*k,y-40*k)],c);poly(d,[(x,y-90*k),(x+85*k,y-135*k),(x+62*k,y-70*k)],c)
def xmark(d,cx,cy,r,w=14,c=WHITE):
    line(d,[(cx-r,cy-r),(cx+r,cy+r)],c,w);line(d,[(cx+r,cy-r),(cx-r,cy+r)],c,w)
def lines3(d,t,rows,t0=0,gap=.35):
    for i,(s,size,c,y) in enumerate(rows):
        k=pop((t-t0-i*gap)/.4)
        if k>0:txt(d,360,y,s,max(1,int(size*k)),c)

# ================= GREVE (hoje) =================
def gv0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,170+oy,680,520+oy,t,['GREVE','NO TRANSCOL'],88)
    d.rectangle(sc([0,880,W,925]),fill=(45,35,60))
    for q in range(8):d.rectangle(sc([(q*110-(t*60)%110),900,(q*110-(t*60)%110)+50,906]),fill=CREAM)
    bus(d,-320+(t*160)%1100,740,RED2)
    P(d,360,1030,470,70,t,1.0,CREAM,'terça-feira, 8/12',32,DARK)
def suit(d,x,y,t,k):
    if k<=0:return
    y+=500*(1-eo(k));b=abs(math.sin(t*3))*5;y-=b;skin=(198,134,98);jk=(60,70,95)
    for dx in(-24,6):
        rr(d,[x+dx,y+95,x+dx+18,y+172+b],8,fill=DARK);rr(d,[x+dx-4,y+160+b,x+dx+22,y+178+b],8,fill=(30,20,20))
    for s in(-1,1):line(d,[(x+s*34,y+25),(x+s*54,y+78)],jk,20);el(d,x+s*54,y+84,11,skin)
    rr(d,[x-42,y,x+42,y+118],28,fill=jk);poly(d,[(x-15,y),(x+15,y),(x,y+44)],WHITE)
    poly(d,[(x-5,y+8),(x+5,y+8),(x+8,y+55),(x,y+66),(x-8,y+55)],RED2)
    el(d,x,y-36,36,skin);d.pieslice(sc([x-38,y-76,x+38,y-12]),185,355,fill=DARK)
    for s in(-1,1):el(d,x+s*13,y-34,5,DARK)
    d.arc(sc([x-13,y-34,x+13,y-12]),20,160,fill=DARK,width=3*S)
def gv1(d,t):
    BG(d,CREAM);head(d,t,'Secretário de Mobilidade','Fábio Damasceno',DARK,RED2)
    suit(d,190,700,t,(t-.3)/.5)
    bub(d,[310,420,690,570],pop((t-1.0)/.45),PUR,262,640)
    bub(d,[310,610,690,760],pop((t-2.9)/.45),RED2,262,700)
    if t>1.3:txt(d,500,468,'Reajuste pela',38,WHITE);txt(d,500,520,'inflação',44,YEL)
    if t>3.2:txt(d,500,658,'Nenhum benefício',36,WHITE);txt(d,500,710,'será tirado',44,YEL)
    bus(d,-320+(t*120)%1100,960,YEL,.8)
def gv2(d,t):
    BG(d,DK2);k=pop(t/.4)
    txt(d,360,330,'Mas o impasse',max(1,int(78*k)),WHITE);txt(d,360,440,'continua',max(1,int(98*k)),WHITE)
    txt(d,360,570,'na jornada',max(1,int(92*k)),YEL);clock(d,360,880,150*pop((t-.8)/.5),t)
def gv3(d,t):
    BG(d,CREAM);head(d,t,'Empresas propõem','(segundo o GVBus)',DARK,RED2)
    P(d,360,420,560,80,t,2.2,DARK,'42 horas por semana',34,YEL)
    for i,l in enumerate(('SEG','TER','QUA','QUI','SEX')):
        k=pop((t-4.2-i*.25)/.4)
        if k>0:
            card(d,[40+i*128,500,148+i*128,620],k,PUR)
            if k>.6:txt(d,94+i*128,560,l,max(1,int(28*k)),WHITE)
    if t>4.4:txt(d,360,690,'em 5 dias',40,DARK)
    k=pop((t-6.0)/.5)
    if k>0:txt(d,360,830,'= 8h24',max(1,int(150*k)),RED2)
    P(d,360,980,360,80,t,6.6,DARK,'por dia',44,YEL)
def gv4(d,t):
    BG(d,PUR);head(d,t,'O sindicato','defende',WHITE,YEL)
    k=pop((t-.5)/.5);txt(d,360,640,'7h',max(1,int(260*k)),YEL)
    P(d,360,860,420,80,t,1.4,CREAM,'por dia',44,DARK)
def gv5(d,t):
    BG(d,DK2);head(d,t,'Tribunal Regional','do Trabalho (TRT)',WHITE,YEL)
    cal(d,360,570,'DEZEMBRO','11','sexta-feira',pop((t-2.0)/.5))
    P(d,360,850,420,100,t,3.8,YEL,'às 17h',64,DARK)
def gv6(d,t):
    BG(d,YEL);head(d,t,'Reajuste pela inflação','só repõe o que',DARK,RED2)
    k=pop((t-.4)/.5);cx,cy,r=360,640,170*k
    el(d,cx,cy,r,DARK);el(d,cx,cy,r*.88,(255,214,64))
    if k>.8:
        txt(d,cx,cy,'R$',110,DARK)
        m=eo((t-1.2)/.8)*55
        if m>6:poly(d,[(cx,cy)]+[(cx+(r+30)*math.cos(math.radians(a)),cy+(r+30)*math.sin(math.radians(a))) for a in range(-int(m),int(m)+1,4)],YEL)
    P(d,360,960,520,90,t,2.0,DARK,'o preço comeu',44,YEL)
def gv7(d,t):
    BG(d,PUR);k=pop(t/.4)
    txt(d,360,330,'A briga é por',max(1,int(70*k)),WHITE)
    txt(d,360,450,'tempo',max(1,int(120*k)),YEL);txt(d,360,580,'de vida',max(1,int(120*k)),YEL)
    clock(d,360,880,130*pop((t-.5)/.5),t)
GV=dict(starts=[0,6.0,11.2,13.8,22.3,25.3,31.0,34.5,36.8],scenes=[gv0,gv1,gv2,gv3,gv4,gv5,gv6,gv7,likecard],
  audio='aud/gv.wav',dur=39.43,out='out/greve-transcol-dia3.mp4',foot='Fonte: A Gazeta · 08/12/2026',music='musica_gv.wav')

# ================= CASA DO ADUBO =================
def ca0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,170+oy,680,520+oy,t,['CASA DO ADUBO','VAI FECHAR'],64)
    rr(d,[60,900,660,960],20,fill=(70,40,30))
    for i,x in enumerate((130,260,390,520,610)):sprout(d,x,900,pop((t-.8-i*.15)/.45))
    P(d,360,1060,470,70,t,1.6,CREAM,'no Espírito Santo',32,DARK)
def ca1(d,t):
    BG(d,CREAM);head(d,t,'A rede nasceu','em Afonso Cláudio',DARK,RED2)
    P(d,360,400,520,70,t,.8,PUR,'insumos agrícolas',32,WHITE)
    sprout(d,360,760,pop((t-1.4)/.7)*1.5)
    k=pop((t-3.4)/.5)
    if k>0:txt(d,360,930,'1937',max(1,int(200*k)),RED2)
def ca2(d,t):
    BG(d,PUR);head(d,t,'Segundo o deputado','Evair de Melo',WHITE,YEL)
    k=pop((t-2.6)/.5)
    if k>0:txt(d,360,520,'+300',max(1,int(230*k)),YEL)
    P(d,360,690,600,70,t,3.4,CREAM,'trabalhadores no estado',32,DARK)
    P(d,360,780,420,70,t,4.6,RED2,'serão atingidos',32,WHITE)
    for q in range(30):mini(d,70+(q%10)*64,900+(q//10)*80,CREAM if q%3 else YEL,pop((t-3.6-q*.03)/.3))
def ca3(d,t):
    BG(d,DK2);head(d,t,'Lojas fechadas','na terça (8/12)',WHITE,YEL)
    for i in range(8):d.rectangle(sc([100+i*65,430,165+i*65,490]),fill=RED2 if i%2 else CREAM)
    rr(d,[100,490,620,830],8,fill=CREAM);rr(d,[150,540,570,810],6,fill=DARK)
    h=270*eo((t-.4)/.8)
    if h>2:
        d.rectangle(sc([150,540,570,540+h]),fill=(120,125,135))
        for y in range(0,int(h),24):d.rectangle(sc([150,540+y,570,543+y]),fill=(90,95,105))
    P(d,360,930,420,90,t,1.4,RED2,'FECHADA',52,WHITE)
def ca4(d,t):
    BG(d,CREAM);head(d,t,'Desde 2022,','a rede é da',DARK,RED2)
    P(d,360,470,520,110,t,.9,PUR,'NUTRIEN',70,WHITE)
    P(d,360,600,560,70,t,1.8,YEL,'multinacional canadense',30,DARK)
    k=pop((t-2.4)/.5);cx,cy,r=360,860,120*k
    el(d,cx,cy,r,PUR);el(d,cx,cy,r*.94,(70,140,200))
    if k>.8:
        for e in (.4,.75,1):d.ellipse(sc([cx-r*e,cy-r*.94,cx+r*e,cy+r*.94]),outline=CREAM,width=3*S)
        d.line(sc([cx-r*.94,cy,cx+r*.94,cy]),fill=CREAM,width=3*S);d.line(sc([cx,cy-r*.94,cx,cy+r*.94]),fill=CREAM,width=3*S)
def ca5(d,t):
    BG(d,NIGHT);head(d,t,'A Nutrien está saindo','do varejo no Brasil',WHITE,YEL)
    k=pop((t-.5)/.5);card(d,[70,430,400,720],k,GREEN)
    if k>.6:txt(d,235,575,'BRASIL',max(1,int(54*k)),WHITE)
    a=eo((t-1.4)/.9)
    if a>0:
        x=420+150*a;poly(d,[(x,540),(x+90,540),(x+90,500),(x+170,580),(x+90,660),(x+90,620),(x,620)],YEL)
    P(d,360,880,560,70,t,2.6,CREAM,'segundo o Dia a Dia ES',28,DARK)
def ca6(d,t):
    BG(d,CREAM);head(d,t,'Até agora,','sem comunicado oficial',DARK,RED2)
    k=pop((t-.5)/.5)
    if k>0:
        cx,cy=360,640;w=170*k;h=110*k
        rr(d,[cx-w,cy-h,cx+w,cy+h],12,fill=WHITE,outline=DARK,width=5)
        line(d,[(cx-w,cy-h),(cx,cy+10*k),(cx+w,cy-h)],DARK,5)
    g=pop((t-1.4)/.4)
    if g>0:el(d,360,640,80*g,RED2);xmark(d,360,640,34*g,14,WHITE)
def ca7(d,t):
    BG(d,PUR);k=pop(t/.4)
    txt(d,360,330,'E as verbas',max(1,int(74*k)),WHITE);txt(d,360,440,'rescisórias?',max(1,int(84*k)),YEL)
    c=pop((t-1.0)/.5)
    if c>0:
        el(d,360,780,140*c,YEL);el(d,360,780,120*c,(255,214,64));txt(d,360,780,'?',max(1,int(190*c)),DARK)
def ca8(d,t):
    BG(d,DK2);head(d,t,'Mais de 300 famílias','dependem de uma decisão',WHITE,YEL)
    for i,x in enumerate((140,360,580)):house(d,x,600,.8*pop((t-.8-i*.25)/.5))
    P(d,360,900,620,100,t,2.6,RED2,'tomada por uma multinacional',30,WHITE)
CA=dict(starts=[0,3.3,8.78,14.5,17.7,22.1,26.6,30.45,34.1,39.0],scenes=[ca0,ca1,ca2,ca3,ca4,ca5,ca6,ca7,ca8,likecard],
  audio='/mnt/user-data/uploads/02227385-CASA_ADULBO.m4a',dur=41.78,out='out/casa-do-adubo.mp4',foot='Fonte: Dia a Dia ES · 08/12/2026',music='musica_ca.wav')

# ================= CARIACICA =================
def cr0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,170+oy,680,520+oy,t,['ABONO DE','R$ 4 MIL'],92)
    for i,(x0,x1,c) in enumerate(((190,530,RED2),(210,510,PUR),(180,520,YEL))):
        k=pop((t-.7-i*.25)/.4)
        if k>0:rr(d,[x0,860-i*70,x0+(x1-x0)*k,920-i*70],8,fill=c);d.rectangle(sc([x0+16,865-i*70,x0+26,915-i*70]),fill=DARK) if k>.9 else None
    P(d,360,1050,560,70,t,1.8,CREAM,'Educação de Cariacica',32,DARK)
def cr1(d,t):
    BG(d,CREAM);head(d,t,'Euclério Sampaio','prefeito de Cariacica',DARK,RED2)
    P(d,360,400,600,70,t,2.8,PUR,'anunciou na segunda (7/12)',30,WHITE)
    P(d,360,520,520,70,t,5.0,RED2,'na folha de dezembro',32,WHITE)
    if t>6.6:txt(d,360,650,'quase',48,DARK)
    k=pop((t-6.8)/.5)
    if k>0:txt(d,360,790,'6 mil',max(1,int(200*k)),RED2)
    P(d,360,960,520,80,t,7.4,YEL,'servidores',48,DARK)
def cr2(d,t):
    BG(d,PUR);head(d,t,'Quem recebe','',WHITE,YEL)
    for i,(x,pi,l,c,tc) in enumerate(((130,3,'professores',YEL,DARK),(360,1,'pedagogos',CREAM,DARK),(590,2,'assistentes',RED2,WHITE))):
        person(d,x,520,t,pi,(t-.3-i*.35)/.45);P(d,x,800,230,64,t,1.0+i*.5,c,l,24,tc)
def cr3(d,t):
    BG(d,YEL);k=pop(t/.4)
    txt(d,360,480,'2º',max(1,int(320*k)),RED2);txt(d,360,740,'abono do ano',max(1,int(70*k)),DARK)
def cr4(d,t):
    BG(d,CREAM);head(d,t,'Setembro + dezembro','somam no ano',DARK,RED2)
    card(d,[50,380,350,560],pop((t-.4)/.45),PUR)
    card(d,[370,380,670,560],pop((t-1.4)/.45),RED2)
    if t>.8:txt(d,200,425,'setembro',28,WHITE);txt(d,200,500,'R$ 3.500',46,YEL)
    if t>1.8:txt(d,520,425,'dezembro',28,WHITE);txt(d,520,500,'R$ 4.000',46,YEL)
    k=pop((t-2.8)/.5)
    if k>0:txt(d,360,720,'R$ 7.500',max(1,int(130*k)),DARK)
    P(d,360,860,420,70,t,3.5,YEL,'em 2026',36,DARK)
def cr5(d,t):
    BG(d,PUR);head(d,t,'Contratos temporários','renovados para',WHITE,YEL)
    k=pop((t-1.5)/.5)
    if k>0:txt(d,360,520,'2027',max(1,int(210*k)),YEL)
    j=pop((t-2.4)/.5)
    if j>0:
        card(d,[240,700,480,1040],j,CREAM)
        if j>.8:
            for q in range(5):rr(d,[270,740+q*34,450-(q%2)*50,756+q*34],6,fill=(160,140,150))
            el(d,420,980,36,GREEN);line(d,[(402,980),(416,994),(440,962)],WHITE,9)
def cr6(d,t):
    BG(d,DK2);head(d,t,'Mas atenção:','abono é',WHITE,YEL)
    P(d,360,400,560,90,t,.8,YEL,'pagamento pontual',44,DARK)
    c=pop((t-1.0)/.5)
    if c>0:el(d,360,590,75*c,YEL);txt(d,360,590,'R$',max(1,int(60*c)),DARK)
    P(d,360,760,600,100,t,2.6,RED2,'NÃO é reajuste',56,WHITE)
    k=pop((t-3.8)/.45)
    if k>0:card(d,[110,880,610,1060],k,CREAM)
    if k>.8:txt(d,360,935,'salário-base',36,DARK);txt(d,360,1000,'continua igual',44,RED2)
def cr7(d,t):
    BG(d,NIGHT);k=pop(t/.4)
    txt(d,360,300,'A matéria',max(1,int(62*k)),WHITE);txt(d,360,375,'não diz que',max(1,int(62*k)),WHITE)
    txt(d,360,480,'os temporários',max(1,int(70*k)),YEL);txt(d,360,560,'serão efetivados',max(1,int(66*k)),YEL)
    c=pop((t-.9)/.5)
    if c>0:el(d,360,880,130*c,YEL);txt(d,360,880,'?',max(1,int(190*c)),DARK)
CR=dict(starts=[0,4.9,13.15,16.15,18.1,22.9,27.9,32.9,36.5],scenes=[cr0,cr1,cr2,cr3,cr4,cr5,cr6,cr7,likecard],
  audio='/mnt/user-data/uploads/64060814-CARIACICA_ABONO.m4a',dur=39.13,out='out/cariacica-abono.mp4',foot='Fonte: A Gazeta · 07/12/2026',music='musica_cr.wav')

# ================= ESCALA 6x1 =================
def es0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,490+oy,t,['FIM DA','ESCALA 6x1'],90)
    person(d,360,800,t,0,(t-.7)/.5)
    P(d,360,1070,470,70,t,1.4,CREAM,'começa a valer',34,DARK)
def es1(d,t):
    BG(d,YEL);head(d,t,'A partir de','16 de dezembro',DARK,RED)
    P(d,360,375,470,56,t,.2,PUR,'segundo o Brasil de Fato',26,WHITE)
    cal(d,360,560,'DEZEMBRO','16','2026',pop((t-1.6)/.5))
    k=pop((t-4.2)/.5)
    if k>0:
        txt(d,170,850,'44h',max(1,int(120*k)),PUR);poly(d,[(285,850),(380,800),(380,900)],DARK);txt(d,545,850,'42h',max(1,int(120*k)),RED2)
    P(d,360,980,420,70,t,5.4,DARK,'por semana',38,YEL)
def es2(d,t):
    BG(d,PUR);head(d,t,'com duas folgas','por semana',WHITE,YEL)
    for i,x in enumerate((220,500)):
        k=pop((t-.5-i*.4)/.45)
        if k>0:el(d,x,620,120*k,YEL);txt(d,x,620,str(i+1),max(1,int(150*k)),DARK)
def es3(d,t):
    BG(d,CREAM);head(d,t,'Em dezembro de 2027','cai para',DARK,RED2)
    k=pop((t-1.3)/.5)
    if k>0:txt(d,360,600,'40h',max(1,int(280*k)),RED2)
    P(d,360,830,420,80,t,2.2,PUR,'por semana',44,WHITE)
def es4(d,t):
    BG(d,YEL);head(d,t,'A emenda proíbe','reduzir salário',DARK,RED)
    k=pop((t-.8)/.5)
    if k>0:
        card(d,[150,420,570,700],k,GREEN)
        if k>.8:el(d,360,560,70,(60,150,110));txt(d,360,560,'R$',70,WHITE);rr(d,[170,440,230,480],8,fill=(60,150,110));rr(d,[490,640,550,680],8,fill=(60,150,110))
    P(d,360,830,520,100,t,2.4,RED2,'SEM CORTE',60,WHITE)
def es5(d,t):
    BG(d,DK2);head(d,t,'A CNI pediu','o adiamento na Justiça',WHITE,YEL)
    k=pop((t-.7)/.5)
    if k>0:
        rr(d,[140,520,580,760],10,fill=CREAM);rr(d,[170,430,215,520],6,fill=CREAM);rr(d,[260,400,305,520],6,fill=CREAM)
        for q in range(5):rr(d,[170+q*80,560,220+q*80,610],4,fill=YEL)
    P(d,360,860,660,70,t,2.2,PUR,'Confederação Nacional da Indústria',24,WHITE)
    g=pop((t-3.0)/.4)
    if g>0:rr(d,[170,930,550,1030],20,fill=None,outline=RED2,width=8);txt(d,360,980,'ADIAR?',max(1,int(64*g)),RED2)
def es6(d,t):
    BG(d,NIGHT);head(d,t,'No Espírito Santo,','a regra já aparece',WHITE,YEL)
    P(d,360,520,520,100,t,1.8,RED2,'greve do Transcol',44,WHITE)
    d.rectangle(sc([0,880,W,925]),fill=(45,35,60))
    for q in range(8):d.rectangle(sc([(q*110-(t*60)%110),900,(q*110-(t*60)%110)+50,906]),fill=CREAM)
    bus(d,-320+(t*160)%1100,740,YEL)
def bars2(d,t,sin):
    a=eo(t/.7)
    rr(d,[80,420,80+560*a,540],30,fill=RED2)
    if a>.9:txt(d,360,480,'empresas: 8h24',40,WHITE)
    if sin:
        b=eo((t-.2)/.7);rr(d,[80,620,80+560*7/8.4*b,740],30,fill=PUR)
        if b>.9:txt(d,80+560*7/8.4/2,680,'sindicato: 7h',38,WHITE)
def es7(d,t):
    BG(d,CREAM);head(d,t,'As empresas querem','8h24 por dia',DARK,RED2);bars2(d,t,False)
def es8(d,t):
    BG(d,CREAM);head(d,t,'O sindicato quer','7h por dia',DARK,PUR);bars2(d,t+5,True)
def es9(d,t):
    BG(d,YEL);head(d,t,'A lei dá menos horas,','mas a escala depende',DARK,RED)
    for i,(x,pi) in enumerate(((170,1),(550,2))):person(d,x,720,t,pi,(t-1.8-i*.3)/.45)
    P(d,360,980,560,100,t,3.4,PUR,'NEGOCIAÇÃO',56,WHITE)
ES=dict(starts=[0,3.1,10.1,12.0,15.7,19.85,24.13,27.82,30.76,32.56,37.66],scenes=[es0,es1,es2,es3,es4,es5,es6,es7,es8,es9,likecard],
  audio='aud/es.wav',dur=40.41,out='out/escala-6x1.mp4',foot='Fonte: Brasil de Fato · 08/12/2026',music='musica_es.wav')

# ================= PILULA VERMELHA =================
def PV(f):
    def g(d,t):
        f(d,t)
        rr(d,[40,40,340,94],27,fill=YEL);txt(d,190,67,'PÍLULA VERMELHA',24,DARK)
    return g
def capsule(d,cx,cy,w,h,k):
    if k<=0:return
    w*=k;h*=k;r=h/2
    rr(d,[cx-w/2,cy-h/2,cx+w/2,cy+h/2],r,fill=WHITE)
    rr(d,[cx-w/2,cy-h/2,cx+r*.6,cy+h/2],r,fill=RED2)
    d.rectangle(sc([cx,cy-h/2,cx+r*.6+1,cy+h/2]),fill=WHITE)
    rr(d,[cx-w/2+h*.18,cy-h/2+h*.14,cx-h*.05,cy-h/2+h*.26],h*.06,fill=(235,110,125))
def pv0(d,t):
    BG(d,INK);capsule(d,360,480,500,200,pop(t/.5))
    k=pop((t-.7)/.4);txt(d,360,740,'PÍLULA',max(1,int(120*k)),YEL);txt(d,360,870,'VERMELHA',max(1,int(112*k)),WHITE)
    P(d,360,1030,560,80,t,1.9,RED2,'classe trabalhadora',38,WHITE)
def pv1(d,t):
    BG(d,RED);head(d,t,'Segundo Marx e Engels','no Manifesto Comunista',WHITE,YEL)
    k=pop((t-.5)/.5)
    if k>0:
        card(d,[250,380,470,590],k,DARK)
        if k>.8:
            rr(d,[250,440,470,490],4,fill=YEL);txt(d,360,465,'MANIFESTO',22,DARK);txt(d,360,525,'COMUNISTA',22,YEL);txt(d,360,565,'1848',26,CREAM)
    P(d,170,680,270,64,t,1.4,CREAM,'MARX',32,DARK);P(d,550,680,270,64,t,1.9,CREAM,'ENGELS',32,DARK)
    P(d,360,790,520,70,t,3.8,YEL,'a classe trabalhadora',32,DARK)
    P(d,360,880,420,70,t,4.6,PUR,'o proletariado',34,WHITE)
    k2=pop((t-6.0)/.5)
    if k2>0:card(d,[60,960,660,1160],k2,CREAM)
    if k2>.8:txt(d,360,1030,'NÃO tem meios',46,RED2);txt(d,360,1100,'de produção',46,DARK)
def pv2(d,t):
    BG(d,PUR);k=pop(t/.4)
    txt(d,360,260,'e precisa',max(1,int(54*k)),WHITE);txt(d,360,360,'VENDER',max(1,int(120*k)),YEL)
    person(d,360,640,t,0,(t-.3)/.5)
    P(d,360,960,600,80,t,1.0,CREAM,'a força de trabalho',34,DARK);P(d,360,1060,420,80,t,2.0,RED2,'para viver',40,WHITE)
def factory(d,cx,cy):
    rr(d,[cx-85,cy-30,cx+85,cy+50],6,fill=CREAM);rr(d,[cx-62,cy-85,cx-34,cy-30],4,fill=CREAM);rr(d,[cx-10,cy-105,cx+18,cy-30],4,fill=CREAM)
    for q in range(4):rr(d,[cx-68+q*40,cy-10,cx-44+q*40,cy+12],3,fill=YEL)
def field(d,cx,cy):
    rr(d,[cx-105,cy-10,cx+105,cy+55],8,fill=GREEN);el(d,cx+65,cy-50,30,YEL)
    for q in range(5):line(d,[(cx-80+q*40,cy+50),(cx-60+q*40,cy-5)],(60,150,110),5)
def gear(d,cx,cy,t):
    for q in range(8):
        a=q*math.pi/4+t*.8;ux,uy=math.cos(a),math.sin(a);vx,vy=-uy,ux
        poly(d,[(cx+ux*60+vx*14,cy+uy*60+vy*14),(cx+ux*88+vx*14,cy+uy*88+vy*14),(cx+ux*88-vx*14,cy+uy*88-vy*14),(cx+ux*60-vx*14,cy+uy*60-vy*14)],CREAM)
    el(d,cx,cy,68,CREAM);el(d,cx,cy,26,PUR)
def ship(d,cx,cy):
    poly(d,[(cx-110,cy),(cx+110,cy),(cx+75,cy+50),(cx-75,cy+50)],DARK)
    rr(d,[cx-30,cy-45,cx+45,cy],4,fill=CREAM);rr(d,[cx+10,cy-75,cx+32,cy-45],4,fill=RED2)
    for q,c in enumerate((YEL,RED2,CREAM)):rr(d,[cx-100+q*22,cy-30,cx-82+q*22,cy],2,fill=c)
def pv3(d,t):
    BG(d,CREAM);head(d,t,'Meios de produção','',DARK,RED2)
    boxes=[(60,330,350,620),(370,330,660,620),(60,650,350,940),(370,650,660,940)]
    cols=(PUR,RED2,RED2,PUR);labs=('fábrica','terra','máquina','navio');tt=(1.7,2.4,3.1,3.9)
    for i,(b,c,l,t0) in enumerate(zip(boxes,cols,labs,tt)):
        k=pop((t-t0)/.45)
        if k>0:
            card(d,list(b),k,c);cx=(b[0]+b[2])/2;cy=(b[1]+b[3])/2-20
            if k>.8:
                [lambda:factory(d,cx,cy),lambda:field(d,cx,cy),lambda:gear(d,cx,cy,t),lambda:ship(d,cx,cy)][i]();txt(d,cx,b[3]-34,l,34,WHITE)
def pv4(d,t):
    BG(d,YEL);head(d,t,'Uniforme ou','camisa social?',DARK,RED2)
    person(d,180,640,t,0,(t-.7)/.45);person(d,540,640,t,1,(t-1.6)/.45)
    P(d,180,900,300,70,t,1.4,PUR,'uniforme',34,WHITE);P(d,540,900,300,70,t,2.2,PUR,'camisa social',28,WHITE)
def pv5(d,t):
    BG(d,RED);k=pop(t/.4)
    txt(d,360,400,'Se vive de salário,',max(1,int(54*k)),WHITE);txt(d,360,490,'está nessa classe',max(1,int(54*k)),YEL)
    P(d,360,720,640,110,t,1.2,WHITE,'CLASSE TRABALHADORA',40,DARK)
def pv6(d,t):
    BG(d,PUR);head(d,t,'É quem','',WHITE,YEL)
    for i,(l,t0,c,tc) in enumerate((('Motorista do Transcol',.5,YEL,DARK),('Trabalhador do porto',2.3,CREAM,DARK),('Operário da indústria',3.6,RED2,WHITE),('Professora',5.0,CREAM,DARK),('Servidor público',5.9,YEL,DARK))):
        P(d,360,360+i*150,600,100,t,t0,c,l,36,tc)
def pv7(d,t):
    BG(d,INK);head(d,t,'Na Casa do Adubo','',WHITE,YEL)
    k=pop((t-1.4)/.5)
    if k>0:txt(d,360,500,'+300',max(1,int(230*k)),YEL)
    P(d,360,680,560,70,t,2.6,CREAM,'empregos no estado',32,DARK)
    P(d,360,810,640,80,t,4.4,RED2,'dependem de uma decisão',34,WHITE)
    P(d,360,910,640,80,t,4.9,PUR,'de uma multinacional',34,WHITE)
    P(d,360,1040,520,64,t,6.0,CREAM,'segundo um deputado',28,DARK)
def pv8(d,t):
    BG(d,YEL);head(d,t,'Quem vive do','próprio trabalho',DARK,RED2)
    for i,(x,pi) in enumerate(((100,0),(280,1),(450,2),(620,3))):person(d,x,640,t,pi,(t-.7-i*.25)/.45)
    P(d,360,960,600,100,t,1.8,RED2,'interesses em comum',36,WHITE)
def pv9(d,t):
    BG(d,RED);k=pop(t/.4)
    txt(d,360,280,'Entender isso é o',max(1,int(52*k)),WHITE);txt(d,360,380,'primeiro passo',max(1,int(80*k)),YEL);txt(d,360,470,'para se organizar',max(1,int(52*k)),WHITE)
    for i,(x0,x1,y0,c) in enumerate(((100,300,900,CREAM),(300,500,800,YEL),(500,700,700,CREAM))):
        g=pop((t-.8-i*.4)/.4)
        if g>0:rr(d,[x0,y0+(1000-y0)*(1-g),x1,1000],8,fill=c)
    f=pop((t-2.3)/.4)
    if f>0:
        line(d,[(600,700),(600,700-150*f)],DARK,8);w=math.sin(t*5)*8
        poly(d,[(602,550),(690,562+w),(682,614+w),(602,606)],YEL if False else DARK)
PVS=[PV(f) for f in (pv0,pv1,pv2,pv3,pv4,pv5,pv6,pv7,pv8,pv9)]
exec(src3[src3.index('def likecard'):src3.index('def cal')].replace('def likecard','def likecard_pl').replace('A notícia completa está em','Mais conteúdo em'))
PL=dict(starts=[0,3.46,12.0,15.0,19.6,23.0,25.6,32.45,39.7,43.1,46.5],scenes=PVS+[likecard_pl],
  audio='/mnt/user-data/uploads/d47adab2-PILULA_VERMELHA_1.m4a',dur=49.32,out='out/pilula-classe-trabalhadora.mp4',foot='Marx e Engels · Manifesto Comunista, 1848',music='musica_pl.wav')

which=sys.argv[1];mode=sys.argv[2]
cfg,chk={'gv':(GV,[3,9,12.5,17,24,28,33,35.5,38,0.2]),
 'ca':(CA,[1.5,6,12,16,20,24,28.5,32,37,40]),
 'cr':(CR,[2,9,14.5,17,21,25,30,34.5,38,0.2]),
 'es':(ES,[2,6,11,14,17.5,22,26,29,31.5,35]),
 'pl':(PL,[1.5,8,13.5,18,21.5,24.5,30,36,41,45])}[which]
build(cfg,chk if mode=='check' else None)
