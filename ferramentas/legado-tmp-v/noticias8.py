import math, subprocess, sys, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
src4=open('noticias4.py').read()
exec(src4[:src4.index('# ================= GREVE (hoje)')])          # helpers + build + likecard etc
exec(src4[src4.index('def PV'):src4.index('def pv0')])        # PV, capsule
exec(src4[src4.index('def factory'):src4.index('def pv3')])    # factory, field, gear, ship
src3=open('noticias3.py').read()
exec(src3[src3.index('def likecard'):src3.index('def cal')].replace('def likecard','def likecard_pl').replace('A notícia completa está em','Veja o carrossel').replace('1052,SITE,',"1052,'logo depois no perfil',"))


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

# ---- SALARIO MINIMO
def n0_(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['SALÁRIO MÍNIMO','DE 2027'],64)
    tb(d,360,720,'R$ 1.743',118,YEL,t,.8)
def n1_(d,t):
    BG(d,YEL);head(d,t,'São 122 reais','a mais por mês',DARK,RED2)
    vs(d,t,.4,[40,360,350,720],DK2,'HOJE','R$ 1.621',52)
    vs(d,t,1.2,[370,360,680,720],RED2,'2027','R$ 1.743',52)
    P(d,360,830,600,80,t,2.2,PUR,'+ R$ 122',50,WHITE)
    P(d,360,950,640,70,t,3.2,DK2,'segundo o Ministério do Planejamento',26,CREAM)
def n2_(d,t):
    BG(d,DK2);head(d,t,'Parece bom,','mas faça a conta',WHITE,YEL)
    tb(d,360,520,'R$ 79',170,YEL,t,.6)
    P(d,360,780,600,90,t,2.0,RED2,'só repõem a inflação',40,WHITE)
def n3_(d,t):
    BG(d,CREAM);head(d,t,'O ganho real é de','',DARK,RED2)
    tb(d,360,470,'2,5%',220,PUR,t,.4)
    P(d,360,760,640,90,t,1.6,YEL,'o máximo que a regra permite',34,DARK)
def n4_(d,t):
    BG(d,DK2);head(d,t,'E a comida pesa','',WHITE,YEL)
    k=pop((t-.5)/.5)
    if k>0:
        rr(d,[250,330,470,430],50,fill=YEL);rr(d,[278,358,442,432],34,fill=DK2)
        rr(d,[170,420,550,660],30,fill=RED2)
        for i,c in enumerate(((255,225,90),(70,150,230),CREAM)):el(d,250+i*110,430,34*k,c)
    P(d,360,800,520,90,t,1.8,PUR,'cesta básica',46,WHITE)
def n5_(d,t):
    BG(d,YEL);head(d,t,'Em Vitória, em novembro','a cesta básica custou',DARK,RED2)
    tb(d,360,520,'R$ 917',160,PUR,t,.6)
    P(d,360,780,520,80,t,1.6,DK2,'segundo o Dieese',38,CREAM)
def n6_(d,t):
    BG(d,NIGHT);head(d,t,'Para sustentar','uma família de quatro',WHITE,YEL)
    for i,x in enumerate((150,290,430,570)):person(d,x,500,t,i%4,(t-.3-i*.15)/.45)
    P(d,360,760,640,80,t,1.8,PUR,'o mínimo teria que passar de',34,WHITE)
    tb(d,360,930,'R$ 8.500',118,YEL,t,2.8)
def n7_(d,t):
    BG(d,RED);tb(d,360,230,'O novo valor',70,WHITE,t,0);tb(d,360,330,'começa em janeiro',56,YEL,t,.4)
    cal(d,360,680,'JAN','1','2027',pop((t-1.0)/.5))
SM=dict(starts=[0,5.8,9.6,14.96,19.56,23.0,28.0,33.44,36.04],scenes=[n0_,n1_,n2_,n3_,n4_,n5_,n6_,n7_,likecard],
  audio='/mnt/user-data/uploads/732f2649-noticia.m4a',dur=38.85,out='out/13-salario-minimo.mp4',foot='Fonte: Money Times · DIEESE · 13/12/2026',music='musica_sm.wav')

# ---- PILULA 4
def p0_(d,t):
    BG(d,INK);capsule(d,360,440,500,200,pop(t/.5))
    k=pop((t-.5)/.4);txt(d,360,700,'PÍLULA',max(1,int(110*k)),YEL);txt(d,360,810,'VERMELHA nº 4',max(1,int(72*k)),WHITE)
    P(d,360,980,460,90,t,1.8,RED2,'exploração',50,WHITE)
def p1_(d,t):
    BG(d,CREAM);head(d,t,'Explorar não é só','patrão que humilha',DARK,RED2)
    suit(d,360,600,t,(t-.3)/.5)
    P(d,360,900,520,70,t,1.4,RED2,'ou descumpre a lei',38,WHITE)
def p2_(d,t):
    BG(d,RED);tb(d,360,280,'Para Marx,',80,WHITE,t,0);tb(d,360,420,'é uma relação',80,WHITE,t,.4);tb(d,360,560,'de trabalho',90,YEL,t,.8)
    P(d,360,780,520,90,t,2.4,DK2,'e dá para medir',44,WHITE)
def p3_(d,t):
    BG(d,DK2);head(d,t,'Numa jornada','de 12 horas',WHITE,YEL)
    hours(d,t,.4,6,6,400)
    P(d,360,640,560,80,t,2.0,YEL,'seis pagam o salário',38,DARK)
    P(d,360,760,560,80,t,3.6,RED2,'seis ficam com o patrão',38,WHITE)
def p4_(d,t):
    BG(d,PUR);tb(d,360,330,'A exploração é de',58,WHITE,t,0);tb(d,360,640,'100%',240,YEL,t,.4)
def p5_(d,t):
    BG(d,DK2);head(d,t,'Se a jornada aumenta','e o salário não',WHITE,YEL)
    hours(d,t,.3,6,7,380)
    P(d,360,640,560,80,t,2.0,RED2,'a exploração cresce',40,WHITE)
def p6_(d,t):
    BG(d,CREAM);head(d,t,'Vale aqui no','Espírito Santo',DARK,RED2)
    for i,(l,c) in enumerate((('no porto',PUR),('na mineração',RED2),('na siderurgia',DK2),('no café',YEL),('no ônibus',GREEN))):
        P(d,360,400+i*105,560,80,t,.5+i*1.3,c,l,38,DARK if c==YEL else WHITE)
def p7_(d,t):
    BG(d,NIGHT);head(d,t,'Jornada menor','sem corte de salário',WHITE,YEL)
    clock(d,360,640,110*pop((t-.4)/.5),t*3)
    P(d,360,900,560,80,t,1.8,YEL,'é disputar esse tempo',40,DARK)
def p8_(d,t):
    BG(d,YEL);tb(d,360,230,'A explicação completa',46,DARK,t,0);tb(d,360,300,'com as fontes está',46,DARK,t,.4)
    for i in range(3):
        k=pop((t-1.0-i*.3)/.4);x0=55+i*210
        card(d,[x0,420,x0+190,720],k,CREAM)
        if k>.8:rr(d,[x0+16,440,x0+174,472],8,fill=RED2);rr(d,[x0+16,490,x0+120,506],6,fill=DK2);rr(d,[x0+16,520,x0+150,536],6,fill=DK2)
    P(d,360,830,560,100,t,2.2,PUR,'NO CARROSSEL',56,WHITE)
    P(d,360,960,560,80,t,3.2,RED2,'logo depois no perfil',36,WHITE)
P4=dict(starts=[0,3.2,6.76,10.8,15.8,17.88,22.56,30.0,33.5,39.26],scenes=[p0_]+[PV(f) for f in (p1_,p2_,p3_,p4_,p5_,p6_,p7_,p8_)]+[likecard_pl],
  audio='/mnt/user-data/uploads/44fbd1e8-pilula4.m4a',dur=42.1,out='out/13-pilula-4-exploracao.mp4',foot='Marx · O Capital, Livro 1, cap. 7',music='musica_p4.wav')

which=sys.argv[1];mode=sys.argv[2]
cfg,chk={'sm':(SM,[2,5,8,12,17,21,26,31,35,38]),'p4':(P4,[1,3,5,8,13,16,20,26,31,36,41])}[which]
build(cfg,chk if mode=='check' else None)
