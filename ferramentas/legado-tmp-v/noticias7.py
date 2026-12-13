import math, subprocess, sys, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
src4=open('noticias4.py').read()
exec(src4[:src4.index('# ================= GREVE (hoje)')])          # helpers + build + likecard etc
exec(src4[src4.index('def PV'):src4.index('def pv0')])        # PV, capsule
exec(src4[src4.index('def factory'):src4.index('def pv3')])    # factory, field, gear, ship
src3=open('noticias3.py').read()
exec(src3[src3.index('def likecard'):src3.index('def cal')].replace('def likecard','def likecard_pl').replace('A notícia completa está em','Mais conteúdo em'))


exec(src4[src4.index('def suit'):src4.index('def gv1')])
def tb(d,cx,cy,s,size,c,t,t0):
    k=pop((t-t0)/.4)
    if k>0:txt(d,cx,cy,s,max(1,int(size*k)),c)
def bank(d,cx,cy,k,c=CREAM):
    if k<=0:return
    poly(d,[(cx-150*k,cy-60*k),(cx+150*k,cy-60*k),(cx,cy-150*k)],c)
    for q in range(5):rr(d,[cx-120*k+q*60*k,cy-45*k,cx-100*k+q*60*k,cy+80*k],4,fill=c)
    rr(d,[cx-160*k,cy+85*k,cx+160*k,cy+115*k],6,fill=c)
def coins(d,cx,cy,n,k,c=YEL):
    for i in range(n):
        if pop(k-i*.12)>0:
            y=cy-i*30;rr(d,[cx-90,y-14,cx+90,y+14],14,fill=c);rr(d,[cx-90,y-14,cx+90,y-2],10,fill=(255,225,90))
def arrow_down(d,cx,cy,k,c=RED2):
    if k<=0:return
    rr(d,[cx-50*k,cy-150*k,cx+50*k,cy+10*k],8,fill=c);poly(d,[(cx-110*k,cy),(cx+110*k,cy),(cx,cy+130*k)],c)
def drop(d,cx,cy,k,c=(70,150,230)):
    if k<=0:return
    poly(d,[(cx,cy-110*k),(cx-62*k,cy+10*k),(cx+62*k,cy+10*k)],c);el(d,cx,cy+10*k,62*k,c)
    el(d,cx-24*k,cy+8*k,12*k,(190,225,255))
def pipe(d,cx,cy,t,gap=True):
    BLU=(70,150,230)
    rr(d,[40,cy-30,300,cy+30],12,fill=(120,125,140));rr(d,[420,cy-30,680,cy+30],12,fill=(120,125,140))
    if gap:
        for q in range(3):
            y=cy+40+((t*160+q*45)%160);el(d,360+(q-1)*30,y,8,BLU)



def vs(d,t,t0,box,fill,l1,l2,size2=100,col2=YEL):
    k=pop((t-t0)/.45);card(d,box,k,fill)
    if k>.8:
        cx=(box[0]+box[2])/2;txt(d,cx,box[1]+60,l1,28,WHITE);txt(d,cx,box[1]+150,l2,size2,col2)
def hours(d,t,t0,n1,n2,y):
    for i in range(n1+n2):
        k=pop((t-t0-i*.12)/.3)
        if k>0:
            x=48+i*50;c=YEL if i<n1 else RED2
            rr(d,[x,y,x+44,y+int(120*k)],8,fill=c)

# ---- GREVE ACABOU
def g0_(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['FIM DA GREVE','NO TRANSCOL'],64)
    bus(d,-320+(t*120)%1100,760,YEL)
    P(d,360,1030,600,70,t,1.2,CREAM,'mas a jornada vai mudar',32,DARK)
def g1_(d,t):
    BG(d,CREAM);head(d,t,'O Tribunal Regional','do Trabalho decidiu',DARK,RED2)
    suit(d,360,600,t,(t-.3)/.5)
    P(d,360,900,420,70,t,1.4,YEL,'TRT-ES',40,DARK)
def g2_(d,t):
    BG(d,DK2);head(d,t,'A partir do dia 16','5 dias por semana',WHITE,YEL)
    cal(d,200,520,'DEZ','16','2026',pop((t-.4)/.5))
    k=pop((t-1.8)/.45)
    if k>0:txt(d,500,500,'8h',max(1,int(220*k)),YEL)
    P(d,500,640,300,70,t,2.6,RED2,'por dia',38,WHITE)
def g3_(d,t):
    BG(d,YEL);head(d,t,'São duas folgas','mas o dia fica mais longo',DARK,RED2)
    for i,l in enumerate(('SEG','TER','QUA','QUI','SEX')):
        k=pop((t-.5-i*.2)/.4)
        if k>0:card(d,[40+i*128,360,150+i*128,520],k,DARK);txt(d,95+i*128,440,l,26,CREAM) if k>.8 else None
    for i,l in enumerate(('SÁB','DOM')):
        k=pop((t-1.8-i*.2)/.4)
        if k>0:card(d,[168+i*128,560,278+i*128,720],k,GREEN);txt(d,223+i*128,640,'folga',24,WHITE) if k>.8 else None
    clock(d,360,950,110*pop((t-2.6)/.5),t)
def g4_(d,t):
    BG(d,PUR);head(d,t,'Antes eram','7 horas em 6 dias',WHITE,YEL)
    vs(d,t,.5,[40,360,350,720],DK2,'ANTES','7h × 6',92)
    vs(d,t,1.6,[370,360,680,720],RED2,'AGORA','8h × 5',92)
    P(d,360,860,560,70,t,2.6,CREAM,'segundo a Folha Vitória',30,DARK)
def g5_(d,t):
    BG(d,NIGHT);head(d,t,'A categoria queria','manter as 7 horas',WHITE,YEL)
    for i,x in enumerate((140,260,380,500,620)):person(d,x,500,t,i%4,(t-.3-i*.15)/.45)
    P(d,360,860,640,90,t,2.2,RED2,'o sindicato vai recorrer',42,WHITE)
def g6_(d,t):
    BG(d,CREAM);head(d,t,'O salário sobe','',DARK,RED2)
    k=pop((t-.4)/.45)
    if k>0:txt(d,360,520,'5,49%',max(1,int(200*k)),PUR)
    P(d,360,780,600,80,t,1.8,YEL,'1 ponto acima da inflação',36,DARK)
    P(d,360,900,520,70,t,3.2,DK2,'segundo a Tribuna Online',30,CREAM)
def g7_(d,t):
    BG(d,RED);tb(d,360,250,'Paralisação dos',60,WHITE,t,0);tb(d,360,350,'dias 7 e 8',90,YEL,t,.4)
    P(d,360,560,520,80,t,1.4,DK2,'considerada ilegal',42,WHITE)
    k=pop((t-2.4)/.45)
    if k>0:txt(d,360,780,'R$ 150 mil',max(1,int(120*k)),YEL);txt(d,360,880,'de multa',40,WHITE)
GR=dict(starts=[0,3.8,6.1,11.9,15.5,19.9,24.1,30.0,36.4],scenes=[g0_,g1_,g2_,g3_,g4_,g5_,g6_,g7_,likecard],
  audio='/mnt/user-data/uploads/cfe205e4-Greve.m4a',dur=40.3,out='out/12-greve-acabou.mp4',foot='Fonte: Tribuna Online · Folha Vitória · 12/12/2026',music='musica_gr.wav')

# ---- PILULA 3
def m0_(d,t):
    BG(d,INK);capsule(d,360,440,500,200,pop(t/.5))
    k=pop((t-.5)/.4);txt(d,360,700,'PÍLULA',max(1,int(110*k)),YEL);txt(d,360,810,'VERMELHA nº 3',max(1,int(72*k)),WHITE)
    P(d,360,980,420,90,t,1.8,RED2,'mais-valia',50,WHITE)
def m1_(d,t):
    BG(d,CREAM);head(d,t,'Por que quem produz tanto','fica com tão pouco?',DARK,RED2)
    for i,x in enumerate((140,260,380,500,620)):person(d,x,520,t,i%4,(t-.4-i*.15)/.45)
    P(d,360,860,560,80,t,1.8,PUR,'quem produz...',40,WHITE)
def m2_(d,t):
    BG(d,RED);tb(d,360,330,'Marx',140,YEL,t,0);tb(d,360,480,'explica',90,WHITE,t,.5)
def m3_(d,t):
    BG(d,DK2);head(d,t,'Imagine uma jornada','de 12 horas',WHITE,YEL)
    hours(d,t,.4,6,6,400)
    for i in range(12):pass
    clock(d,360,800,110*pop((t-1.4)/.5),t*3)
    P(d,360,1000,520,70,t,1.6,CREAM,'12 horas de trabalho',34,DARK)
def m4_(d,t):
    BG(d,PUR);head(d,t,'Nas primeiras seis horas','o trabalhador cria',WHITE,YEL)
    hours(d,t,.3,6,0,380)
    P(d,360,640,600,80,t,2.0,YEL,'o valor do seu salário',38,DARK)
    coins(d,360,900,5,t-2.6)
def m5_(d,t):
    BG(d,DK2);head(d,t,'Nas outras seis horas','continua produzindo',WHITE,YEL)
    hours(d,t,0,6,0,380);hours(d,t,.2,0,0,380)
    for i in range(6,12):
        k=pop((t-.4-(i-6)*.2)/.3)
        if k>0:rr(d,[48+i*50,380,92+i*50,380+int(120*k)],8,fill=RED2)
    P(d,360,640,600,80,t,2.2,RED2,'esse valor fica com o patrão',34,WHITE)
    bank(d,360,900,pop((t-3.2)/.5)*.8)
def m6_(d,t):
    BG(d,RED);tb(d,360,250,'A parte que o',60,WHITE,t,0);tb(d,360,340,'trabalhador não recebe',56,WHITE,t,.4)
    tb(d,360,560,'é a',70,WHITE,t,1.2);tb(d,360,700,'MAIS-VALIA',110,YEL,t,1.6)
def m7_(d,t):
    BG(d,DK2);head(d,t,'É daí que sai','o lucro',WHITE,YEL)
    coins(d,360,600,6,t-.5);arrow_down(d,360,800,pop((t-1.0)/.5)) if 'arrow_down' in globals() else None
    P(d,360,950,420,90,t,1.2,PUR,'lucro',56,WHITE)
def m8_(d,t):
    BG(d,CREAM);head(d,t,'Vale para quem trabalha','aqui no Espírito Santo',DARK,RED2)
    for i,(l,c) in enumerate((('no porto',PUR),('na mineração',RED2),('na siderurgia',DK2),('na lavoura de café',YEL))):
        P(d,360,400+i*130,560,92,t,.5+i*1.6,c,l,38,DARK if c==YEL else WHITE)
def m9_(d,t):
    BG(d,NIGHT);head(d,t,'Por isso se briga','por salário e jornada',WHITE,YEL)
    vs(d,t,.5,[40,380,350,720],PUR,'SALÁRIO','e jornada',46)
    P(d,360,860,640,90,t,2.2,YEL,'disputa por quem fica',34,DARK);P(d,360,970,520,90,t,3.0,RED2,'com a riqueza',44,WHITE)
PM=dict(starts=[0,3.1,6.0,7.6,10.3,14.6,19.5,24.3,26.2,35.8,41.0],scenes=[m0_]+[PV(f) for f in (m1_,m2_,m3_,m4_,m5_,m6_,m7_,m8_,m9_)]+[likecard_pl],
  audio='/mnt/user-data/uploads/778c28c0-Pilula_Vermelha.m4a',dur=43.7,out='out/12-pilula-3-mais-valia.mp4',foot='Marx · Salário, Preço e Lucro (1865)',music='musica_pm.wav')

which=sys.argv[1];mode=sys.argv[2]
cfg,chk={'gr':(GR,[2,5,9,13,17,22,27,33,38]),'pm':(PM,[1,4,6.5,9,12,17,22,25,31,38,42])}[which]
build(cfg,chk if mode=='check' else None)
