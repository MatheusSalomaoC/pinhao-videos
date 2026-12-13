import math, subprocess, sys, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
src4=open('noticias4.py').read()
exec(src4[:src4.index('# ================= GREVE (hoje)')])          # helpers + build + likecard etc
exec(src4[src4.index('def PV'):src4.index('def pv0')])        # PV, capsule
exec(src4[src4.index('def factory'):src4.index('def pv3')])    # factory, field, gear, ship
src3=open('noticias3.py').read()
exec(src3[src3.index('def likecard'):src3.index('def cal')].replace('def likecard','def likecard_pl').replace('A notícia completa está em','Mais conteúdo em'))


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

# ================= PILULA VERMELHA 2: MEIOS DE PRODUCAO =================
def pa0(d,t):
    BG(d,INK);capsule(d,360,480,500,200,pop(t/.5))
    k=pop((t-.7)/.4);txt(d,360,740,'PÍLULA',max(1,int(120*k)),YEL);txt(d,360,870,'VERMELHA',max(1,int(112*k)),WHITE)
    P(d,360,1030,560,80,t,1.9,RED2,'meios de produção',38,WHITE)
def pa1(d,t):
    BG(d,RED);head(d,t,'Para Marx,','em O Capital',WHITE,YEL)
    k=pop((t-.5)/.5)
    if k>0:
        card(d,[250,340,470,560],k,DARK)
        if k>.8:
            rr(d,[250,400,470,450],4,fill=YEL);txt(d,360,425,'O CAPITAL',24,DARK);txt(d,360,490,'MARX',30,CREAM)
    P(d,360,640,560,76,t,1.4,CREAM,'meios de produção',34,DARK)
    tb(d,360,790,'são tudo o que',54,WHITE,t,2.6);tb(d,360,870,'se usa para',54,WHITE,t,3.0);tb(d,360,990,'PRODUZIR',110,YEL,t,3.6)
def pa2(d,t):
    BG(d,CREAM);head(d,t,'Meios de produção','são dois tipos',DARK,RED2)
    k=pop((t-.4)/.45);card(d,[40,340,350,700],k,PUR)
    if k>.8:
        gear(d,195,470,t);txt(d,195,590,'INSTRUMENTOS',24,WHITE);txt(d,195,622,'DE TRABALHO',24,YEL)
    for i,l in enumerate(('máquinas','ferramentas','prédios')):P(d,195,770+i*90,300,64,t,1.4+i*.8,PUR,l,30,WHITE)
    k2=pop((t-3.6)/.45);card(d,[370,340,680,700],k2,RED2)
    if k2>.8:
        field(d,525,480);txt(d,525,590,'OBJETOS',24,WHITE);txt(d,525,622,'DE TRABALHO',24,YEL)
    for i,l in enumerate(('a terra','matéria-prima')):P(d,525,770+i*90,300,64,t,4.4+i*.9,RED2,l,30,WHITE)
def pa3(d,t):
    BG(d,NIGHT);head(d,t,'Pensa no','Espírito Santo',WHITE,YEL);skyline(d,t,1000)
def pa4(d,t):
    BG(d,PUR);head(d,t,'Porto de Tubarão','Vitória',WHITE,YEL)
    rr(d,[0,700,W,H],0,fill=(40,90,170));ship(d,360,640+math.sin(t*2)*6)
    P(d,360,880,420,90,t,1.4,YEL,'é da Vale',50,DARK)
def pa5(d,t):
    BG(d,DK2);head(d,t,'Usina de aço da ArcelorMittal','na Serra',WHITE,YEL)
    factory(d,360,640)
    for q in range(4):
        y=520-((t*60+q*45)%180);r=14+((t*60+q*45)%180)/6;el(d,445,y,r,(120,110,120))
    P(d,360,900,520,90,t,1.6,YEL,'também tem dono',46,DARK)
def pa6(d,t):
    BG(d,CREAM);head(d,t,'Quem opera o guindaste','e o alto-forno',DARK,RED2)
    person(d,360,540,t,0,(t-.3)/.5)
    P(d,360,860,560,80,t,1.6,PUR,'trabalha lá',42,WHITE)
    P(d,360,980,640,90,t,2.8,RED2,'mas não é dono de nada',38,WHITE)
def pa7(d,t):
    BG(d,YEL);head(d,t,'Na roça,','muito café é colhido',DARK,RED2)
    field(d,200,600);person(d,500,500,t,3,(t-.4)/.5)
    P(d,360,860,560,80,t,1.4,DARK,'por quem não tem',40,CREAM)
    tb(d,360,1000,'um pé de terra',70,RED2,t,2.2)
def pa8(d,t):
    BG(d,RED);tb(d,360,230,'Segundo Marx,',54,WHITE,t,0);tb(d,360,320,'quem controla os',50,WHITE,t,.5);tb(d,360,400,'meios de produção',62,YEL,t,.9)
    tb(d,360,510,'fica com',50,WHITE,t,2.4)
    k=pop((t-2.8)/.5)
    if k>0:card(d,[60,570,660,860],k,CREAM)
    if k>.8:txt(d,360,650,'o que o trabalhador',38,DARK);txt(d,360,720,'PRODUZ',100,RED2)
    P(d,360,1000,520,80,t,3.8,DARK,'de quem é o lucro?',34,CREAM)
def pa9(d,t):
    BG(d,INK);tb(d,360,230,'A pergunta',58,WHITE,t,0);tb(d,360,310,'é sempre:',58,WHITE,t,.2)
    gear(d,360,620,t);tb(d,360,880,'DE QUEM É',90,YEL,t,.9);tb(d,360,990,'A MÁQUINA?',100,WHITE,t,1.2)
PVA=[PV(f) for f in (pa1,pa2,pa3,pa4,pa5,pa6,pa7,pa8,pa9)]
PA=dict(starts=[0,3.0,8.14,15.52,17.52,20.8,25.5,30.0,34.0,39.34,42.56],scenes=[pa0]+PVA+[likecard_pl],
  audio='/mnt/user-data/uploads/aacc8300-PilulaVermelha2.m4a',dur=45.43,out='out/pilula-meios-de-producao.mp4',foot='Marx · O Capital, Livro I, cap. 5',music='musica_pa.wav')

# ================= JUROS =================
def ju0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['BC MANTÉM','JUROS EM 13,75%'],64)
    bank(d,360,760,pop((t-.6)/.5))
    P(d,360,1030,480,70,t,1.4,CREAM,'ao ano · Copom',32,DARK)
def ju1(d,t):
    BG(d,CREAM);head(d,t,'Decisão do Copom','na quarta (9/12)',DARK,RED2)
    cal(d,360,560,'DEZ','9','2026',pop((t-.4)/.5))
    P(d,360,800,480,80,t,1.4,PUR,'por unanimidade',38,WHITE)
    P(d,360,920,600,70,t,3.6,YEL,'segundo a Agência Brasil',30,DARK)
def ju2(d,t):
    BG(d,PUR);k=pop(t/.4)
    txt(d,360,430,'2ª',max(1,int(330*k)),YEL);txt(d,360,700,'vez seguida',max(1,int(78*k)),WHITE)
    P(d,360,880,560,80,t,1.3,RED2,'a taxa fica parada',38,WHITE)
def ju3(d,t):
    BG(d,DK2);head(d,t,'O banco diz:','inflação acima da meta',WHITE,YEL)
    a=eo((t-.5)/.7);b=eo((t-1.3)/.8)
    rr(d,[120,950-300*a,320,950],14,fill=PUR);rr(d,[400,950-430*b,600,950],14,fill=RED2)
    d.rectangle(sc([80,950,640,958]),fill=CREAM);txt(d,220,990,'meta',30,CREAM);txt(d,500,990,'inflação',30,CREAM)
def ju4(d,t):
    BG(d,NIGHT);head(d,t,'Mas a economia','já freou',WHITE,YEL)
    arrow_down(d,360,560,pop((t-.6)/.5))
    P(d,360,860,640,80,t,1.8,CREAM,'PIB do 3º trimestre',40,DARK);P(d,360,980,420,90,t,2.6,RED2,'encolheu',52,WHITE)
def ju5(d,t):
    BG(d,YEL);head(d,t,'Centrais sindicais','criticaram',DARK,RED2)
    for i,x in enumerate((100,280,450,620)):person(d,x,520,t,i,(t-.3-i*.2)/.45)
    P(d,360,880,420,90,t,1.2,RED2,'CUT · Força',40,WHITE)
def ju6(d,t):
    BG(d,CREAM);head(d,t,'Para o Dieese,','a inflação vem de',DARK,RED2)
    for i,(l,c) in enumerate((('alimentos',GREEN),('combustíveis',PUR))):
        k=pop((t-.8-i*.7)/.45);card(d,[60+i*310,380,350+i*310,560],k,c)
        if k>.8:txt(d,205+i*310,470,l,30,WHITE)
    k2=pop((t-3.2)/.5)
    if k2>0:card(d,[60,680,660,900],k2,DARK)
    if k2>.8:txt(d,360,760,'preços que os juros',36,CREAM);txt(d,360,830,'NÃO derrubam',54,YEL)
def ju7(d,t):
    BG(d,PUR);head(d,t,'No ES e no Brasil,','juro alto encarece',WHITE,YEL)
    for i,l in enumerate(('o crediário','o cartão','o financiamento da casa')):P(d,360,400+i*130,600,92,t,.8+i*1.4,[CREAM,YEL,RED2][i],l,38,[DARK,DARK,WHITE][i])
    house(d,360,830,pop((t-4.0)/.5)*.8)
def ju8(d,t):
    BG(d,RED);tb(d,360,250,'E quem ganha é',56,WHITE,t,0);tb(d,360,340,'quem vive de',56,WHITE,t,.4);tb(d,360,430,'aplicar dinheiro',64,YEL,t,.8)
    coins(d,360,900,7,t-1.2)
JU=dict(starts=[0,4.76,10.2,13.4,16.52,20.96,23.48,30.0,36.82,39.74],scenes=[ju0,ju1,ju2,ju3,ju4,ju5,ju6,ju7,ju8,likecard],
  audio='/mnt/user-data/uploads/62dadf72-Juros.m4a',dur=42.33,out='out/juros-13-75.mp4',foot='Fonte: Agência Brasil · 09/12/2026',music='musica_ju.wav')

# ================= INDUSTRIA =================
def in0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['EMPREGO NA','INDÚSTRIA CAI'],70)
    factory(d,360,720)
    P(d,360,1030,520,70,t,1.4,CREAM,'3º mês seguido',34,DARK)
def in1(d,t):
    BG(d,CREAM);head(d,t,'Segundo a CNI,','em outubro',DARK,RED2)
    k=pop((t-.5)/.5)
    if k>0:txt(d,360,520,'-0,5%',max(1,int(210*k)),RED2)
    P(d,360,740,600,80,t,1.8,PUR,'menor nível de emprego',34,WHITE)
    P(d,360,850,520,80,t,3.0,YEL,'desde julho de 2024',34,DARK)
def in2(d,t):
    BG(d,PUR);head(d,t,'O bolso também','sentiu',WHITE,YEL)
    k=pop((t-2.2)/.5);card(d,[50,390,670,640],k,CREAM)
    if k>.8:txt(d,360,450,'soma dos salários',32,DARK);txt(d,360,550,'-0,9%',100,RED2)
    j=pop((t-5.8)/.5);card(d,[50,690,670,940],j,CREAM)
    if j>.8:txt(d,360,750,'rendimento médio',32,DARK);txt(d,360,850,'-0,4%',100,RED2)
def in3(d,t):
    BG(d,INK);head(d,t,'Dados da Agência Brasil','',WHITE,YEL)
    P(d,360,420,560,90,t,.6,CREAM,'sem recorte',44,DARK);P(d,360,540,600,90,t,1.4,YEL,'do Espírito Santo',44,DARK)
    for i,x in enumerate((140,260,380,500,620)):
        k=pop((t-2.4-i*.15)/.4)
        if k>0:rr(d,[x-40,900-120*k,x+40,900],8,fill=(90,80,100))
    txt(d,360,960,'?',100,YEL) if t>3.4 else None
def in4(d,t):
    BG(d,NIGHT);head(d,t,'Mas aqui a indústria pesa','da siderurgia à pelotização',WHITE,YEL)
    factory(d,200,640);gear(d,520,650,t);P(d,360,900,560,80,t,1.8,RED2,'siderurgia',40,WHITE);P(d,360,1000,640,80,t,2.6,PUR,'pelotização de minério',34,WHITE)
def in5(d,t):
    BG(d,RED);tb(d,360,230,'Quando a fábrica',54,WHITE,t,0);tb(d,360,310,'desacelera,',54,WHITE,t,.4)
    person(d,360,500,t,0,(t-1.2)/.5)
    tb(d,360,850,'quem perde primeiro',50,WHITE,t,2.0);tb(d,360,940,'é o trabalhador',60,YEL,t,2.5)
def in6(d,t):
    BG(d,YEL);head(d,t,'Resultado:','',DARK,RED2)
    for i,(l,c,tc) in enumerate((('menos vaga',RED2,WHITE),('menos hora',PUR,WHITE),('salário menor',DARK,CREAM))):P(d,360,430+i*170,600,120,t,.6+i*1.1,c,l,52,tc)
IN=dict(starts=[0,5.24,11.44,19.44,25.84,30.0,34.0,37.0],scenes=[in0,in1,in2,in3,in4,in5,in6,likecard],
  audio='/mnt/user-data/uploads/bd57049c-Industria.m4a',dur=39.98,out='out/industria-emprego.mp4',foot='Fonte: Agência Brasil · 09/12/2026',music='musica_in.wav')

# ================= SAMARCO =================
def sa0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['ATO HOJE','EM MARILÂNDIA'],76)
    house(d,360,730,pop((t-.6)/.5))
    P(d,360,1030,520,70,t,1.4,CREAM,'14h · Prefeitura',34,DARK)
def sa1(d,t):
    BG(d,CREAM);head(d,t,'Movimento dos Atingidos','por Barragens (MAB)',DARK,RED2)
    for i,x in enumerate((140,260,380,500,620)):person(d,x,520,t,i%4,(t-.3-i*.15)/.45)
    P(d,360,860,560,80,t,1.6,PUR,'entrega ao prefeito',40,WHITE)
    P(d,360,970,520,70,t,3.0,YEL,'Gutim Astori',34,DARK)
def sa2(d,t):
    BG(d,PUR);k=pop(t/.4)
    txt(d,360,330,'a pauta de',max(1,int(50*k)),WHITE);txt(d,360,490,'5',max(1,int(220*k)),YEL);txt(d,360,650,'comunidades rurais',max(1,int(52*k)),WHITE)
    for i in range(5):mini(d,130+i*115,820,[CREAM,YEL,LIL,RED2,CREAM][i],pop((t-1.0-i*.2)/.4)*1.4)
    P(d,360,980,600,70,t,2.8,RED2,'segundo o Século Diário',30,WHITE)
def sa3(d,t):
    BG(d,(24,40,90));tb(d,360,260,'O principal',60,WHITE,t,0);tb(d,360,340,'problema é a',60,WHITE,t,.3)
    drop(d,360,640,pop((t-.9)/.5)*1.5);tb(d,360,900,'ÁGUA',130,YEL,t,1.2)
def sa4(d,t):
    BG(d,CREAM);head(d,t,'Fazenda Batista','',DARK,RED2)
    P(d,190,420,300,70,t,.6,PUR,'uma estação',32,WHITE);P(d,530,420,300,70,t,1.3,PUR,'e um poço',32,WHITE)
    tb(d,360,590,'atendem cerca de',44,DARK,t,2.0);tb(d,360,720,'55',210,RED2,t,2.4);tb(d,360,860,'famílias',60,PUR,t,2.9)
    for i in range(11):mini(d,80+i*56,990,[RED2,PUR,YEL][i%3],pop((t-3.2-i*.08)/.4)*.9)
def sa5(d,t):
    BG(d,DK2);head(d,t,'Mas a rede de distribuição','ainda não foi construída',WHITE,YEL)
    pipe(d,360,640,t);k=pop((t-1.0)/.4)
    if k>0:xmark(d,360,640,50*k,16,YEL)
    P(d,360,900,560,70,t,2.8,RED2,'Em Papagaio:',34,WHITE);P(d,360,990,560,80,t,3.6,YEL,'obras inacabadas',40,DARK)
def sa6(d,t):
    BG(d,YEL);head(d,t,'Pelo Novo Acordo','do Rio Doce',DARK,RED2)
    tb(d,360,460,'Marilândia recebe',50,DARK,t,1.4);tb(d,360,640,'R$ 39 mi',150,RED2,t,1.9)
    coins(d,360,1000,5,t-2.6)
def sa7(d,t):
    BG(d,DK2);tb(d,360,230,'11 anos depois',64,YEL,t,0);tb(d,360,310,'do rompimento da barragem',40,WHITE,t,.4)
    P(d,360,420,600,70,t,1.0,CREAM,'Samarco · Vale · BHP',34,DARK)
    for q in range(3):
        y=700+q*50;rr(d,[0,y+math.sin(t*2+q)*10,W,H],0,fill=[(110,70,40),(90,55,30),(70,40,25)][q])
    drop(d,360,600,pop((t-3.0)/.5)*1.1);xmark(d,360,620,50*pop((t-3.6)/.4),14,WHITE)
    P(d,360,1090,640,70,t,4.2,RED2,'família sem água tratada',32,WHITE)
def sa8(d,t):
    BG(d,RED);tb(d,360,430,'O dinheiro',90,WHITE,t,0);tb(d,360,530,'existe.',90,YEL,t,.4)
    tb(d,360,760,'Falta chegar.',92,WHITE,t,1.4)
SA=dict(starts=[0,6.0,10.88,15.0,16.96,22.08,28.3,33.2,40.3,43.3],scenes=[sa0,sa1,sa2,sa3,sa4,sa5,sa6,sa7,sa8,likecard],
  audio='/mnt/user-data/uploads/8e0377c3-Samarco.m4a',dur=46.27,out='out/samarco-marilandia.mp4',foot='Fonte: Século Diário · 09/12/2026',music='musica_sa.wav')

# ================= ABONO / CONTA: preenchidos abaixo =================
exec(open('noticias5b.py').read()) if __import__('os').path.exists('noticias5b.py') else None

which=sys.argv[1];mode=sys.argv[2]
cfg,chk={'pa':(PA,[1,5,11,16.5,19,23,28,32,37,41]),'ju':(JU,[2,7,11.5,15,19,22,26,33,38,41]),
 'in':(IN,[2,8,15,22,28,32,35.5,38,0.2,0.2]),'sa':(SA,[2,8,13,16,19,25,31,37,42,44]),
 'ab':(globals().get('AB'),[2,7,12,18,23,27,33,38,41,0.2]),'ca':(globals().get('CA2'),[2,9,15,19,24,29,34.5,37,40,0.2])}[which]
build(cfg,chk if mode=='check' else None)
