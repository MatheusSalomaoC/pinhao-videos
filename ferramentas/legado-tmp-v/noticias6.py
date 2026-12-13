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


# ================= 11/12 =================
def vs(d,t,t0,box,fill,l1,l2,size2=100,col2=YEL):
    k=pop((t-t0)/.45);card(d,box,k,fill)
    if k>.8:
        cx=(box[0]+box[2])/2;txt(d,cx,box[1]+60,l1,28,WHITE);txt(d,cx,box[1]+150,l2,size2,col2)

# ---- TRANSCOL
def t0_(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['TRT JULGA','HOJE A GREVE'],70)
    d.rectangle(sc([0,880,W,925]),fill=(45,35,60))
    for q in range(8):d.rectangle(sc([(q*110-(t*60)%110),900,(q*110-(t*60)%110)+50,906]),fill=CREAM)
    bus(d,-320+(t*160)%1100,740,RED2)
    P(d,360,1030,560,70,t,1.2,CREAM,'hoje · 17h · Transcol',32,DARK)
def t1_(d,t):
    BG(d,CREAM);head(d,t,'Desembargadora do TRT','antecipou o julgamento',DARK,RED2)
    suit(d,200,650,t,(t-.3)/.5)
    k=pop((t-2.8)/.5);card(d,[60,820,660,1060],k,PUR)
    if k>.8:txt(d,360,880,'multa ao sindicato',34,WHITE);txt(d,360,970,'R$ 100 mil',96,YEL);txt(d,360,1030,'por dia',30,CREAM)
    P(d,520,520,300,70,t,5.4,YEL,'Folha Vitória',30,DARK)
def t2_(d,t):
    BG(d,DK2);head(d,t,'Os ônibus voltaram','a rodar em parte',WHITE,YEL)
    bus(d,-320+(t*140)%1100,520,YEL,.9)
    P(d,360,800,600,80,t,1.8,CREAM,'mas o sindicato avisa',36,DARK)
    P(d,360,920,600,90,t,3.0,RED2,'pode parar tudo',48,WHITE)
def t3_(d,t):
    BG(d,PUR);head(d,t,'Empresas ofereceram','de reajuste',WHITE,YEL)
    k=pop((t-.5)/.45)
    if k>0:txt(d,360,560,'1%',max(1,int(300*k)),YEL)
    P(d,360,820,560,80,t,1.8,RED2,'abaixo da inflação',40,WHITE)
    P(d,360,940,560,80,t,3.4,CREAM,'a categoria recusou',38,DARK);xmark(d,360,1090,40*pop((t-4.0)/.4),12,YEL)
def t4_(d,t):
    BG(d,YEL);head(d,t,'A briga maior','é a jornada',DARK,RED2)
    for i,l in enumerate(('SEG','TER','QUA','QUI','SEX')):
        k=pop((t-.6-i*.2)/.4)
        if k>0:card(d,[40+i*128,360,150+i*128,520],k,DARK);txt(d,95+i*128,440,l,26,CREAM) if k>.8 else None
    P(d,360,640,560,80,t,2.0,RED2,'escala 5 por 2',44,WHITE)
    clock(d,360,900,120*pop((t-2.6)/.5),t)
def t5_(d,t):
    BG(d,DK2);head(d,t,'Quantas horas por dia?','',WHITE,YEL)
    vs(d,t,.3,[40,330,350,700],PUR,'EMPRESAS','8h24',104)
    vs(d,t,3.2,[370,330,680,700],RED2,'RODOVIÁRIOS','até 7h',92)
    P(d,360,860,620,80,t,4.4,CREAM,'sem corte de salário',36,DARK)
def t6_(d,t):
    BG(d,RED);tb(d,360,300,'Sem acordo,',80,WHITE,t,0);tb(d,360,420,'o Tribunal',90,YEL,t,.5);tb(d,360,540,'decide',110,WHITE,t,.9)
    bus(d,200,800,YEL,1.2)
TR=dict(starts=[0,6.2,14.9,20.7,26.5,30.3,35.4,39.0],scenes=[t0_,t1_,t2_,t3_,t4_,t5_,t6_,likecard],
  audio='/mnt/user-data/uploads/cb9a90f7-transcol.m4a',dur=42.0,out='out/11-transcol-trt.mp4',foot='Fonte: Folha Vitória · 11/12/2026',music='musica_tr.wav')

# ---- BIG TECHS
def b0_(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['CONGRESSO','TAXA BIG TECHS'],62)
    bank(d,360,760,pop((t-.6)/.5))
    P(d,360,1030,560,70,t,1.4,CREAM,'e mais imposto p/ bancos',30,DARK)
def b1_(d,t):
    BG(d,CREAM);head(d,t,'O texto vai','à sanção de Lula',DARK,RED2)
    suit(d,360,560,t,(t-.3)/.5)
    P(d,360,880,560,70,t,1.6,YEL,'segundo O Tempo',34,DARK)
def b2_(d,t):
    BG(d,PUR);head(d,t,'Big techs vão pagar','contribuição de',WHITE,YEL)
    k=pop((t-.5)/.45)
    if k>0:txt(d,360,560,'5%',max(1,int(320*k)),YEL)
    P(d,360,860,560,80,t,1.8,RED2,'sobre a receita',44,WHITE)
def b3_(d,t):
    BG(d,DK2);head(d,t,'Imposto sobre','o lucro dos bancos',WHITE,YEL)
    a=pop((t-.4)/.45);card(d,[60,380,330,640],a,CREAM)
    if a>.8:txt(d,195,450,'antes',28,DARK);txt(d,195,540,'20%',100,PUR)
    b=pop((t-1.6)/.45);card(d,[390,380,660,640],b,RED2)
    if b>.8:txt(d,525,450,'agora',28,CREAM);txt(d,525,540,'25%',100,YEL)
    bank(d,360,900,pop((t-2.4)/.5)*.8)
def b4_(d,t):
    BG(d,YEL);tb(d,360,260,'Mas ficou',70,DARK,t,0);tb(d,360,380,'BRECHA',136,RED2,t,.4)
    P(d,360,640,620,80,t,1.8,DARK,'desconto p/ aplicativos',38,CREAM)
    P(d,190,800,300,90,t,2.6,PUR,'Uber',50,WHITE);P(d,530,800,300,90,t,3.1,PUR,'iFood',50,WHITE)
def b5_(d,t):
    BG(d,CREAM);head(d,t,'Saiu do texto','a cobrança mínima de IR',DARK,RED2)
    field(d,360,560);k=pop((t-1.0)/.4)
    if k>0:xmark(d,360,560,90*k,22,RED2)
    P(d,360,830,600,80,t,1.8,PUR,'produtor rural',42,WHITE);P(d,360,950,640,80,t,3.0,YEL,'renda acima de R$ 600 mil',32,DARK)
def b6_(d,t):
    BG(d,NIGHT);head(d,t,'Bancada do ES','na votação',WHITE,YEL)
    for i in range(9):mini(d,100+(i%5)*130 if i<5 else 165+(i-5)*130,520 if i<5 else 700,GREEN if i<6 else RED2,pop((t-.5-i*.2)/.4)*1.8)
    P(d,190,900,300,90,t,3.0,GREEN,'6 a favor',40,WHITE);P(d,530,900,300,90,t,3.6,RED2,'3 contra',40,WHITE)
BT=dict(starts=[0,4.9,9.2,13.7,18.2,22.9,29.6,34.0],scenes=[b0_,b1_,b2_,b3_,b4_,b5_,b6_,likecard],
  audio='/mnt/user-data/uploads/1602d955-big_techs.m4a',dur=36.8,out='out/11-big-techs.mp4',foot='Fonte: O Tempo · 11/12/2026',music='musica_bt.wav')

# ---- ABONO CACHOEIRO
def c0_(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['SEM ABONO','DE NATAL'],76)
    house(d,360,730,pop((t-.6)/.5))
    P(d,360,1030,600,70,t,1.4,CREAM,'Cachoeiro de Itapemirim',32,DARK)
def c1_(d,t):
    BG(d,CREAM);head(d,t,'Prefeitura avisou','na quinta',DARK,RED2)
    cal(d,360,520,'DEZ','10','2026',pop((t-.4)/.5))
    P(d,360,770,640,80,t,1.4,PUR,'não paga abono no tíquete',34,WHITE);P(d,360,880,420,70,t,3.2,YEL,'Aqui Notícias',32,DARK)
def c2_(d,t):
    BG(d,DK2);head(d,t,'Prefeito Theodorico Ferraço','diz que',WHITE,YEL)
    suit(d,200,640,t,(t-.3)/.5);bub(d,[330,440,690,640],pop((t-1.0)/.45),RED2,270,600)
    if t>1.3:txt(d,510,500,'não há',44,WHITE);txt(d,510,570,'dinheiro',60,YEL)
def c3_(d,t):
    BG(d,PUR);head(d,t,'Ele cita','o aumento de',WHITE,YEL)
    for i,l in enumerate(('despesas obrigatórias','pagamentos judiciais','previdência','custo dos serviços')):P(d,360,420+i*130,600,92,t,.8+i*1.3,[CREAM,YEL,RED2,CREAM][i],l,34,[DARK,DARK,WHITE,DARK][i])
def c4_(d,t):
    BG(d,YEL);head(d,t,'Secretaria de Fazenda','recomendou priorizar',DARK,RED2)
    k=pop((t-1.0)/.5);card(d,[60,420,660,760],k,DARK)
    if k>.8:txt(d,360,520,'a folha de',40,CREAM);txt(d,360,620,'SALÁRIOS',100,YEL)
def c5_(d,t):
    BG(d,NIGHT);head(d,t,'Reconhece a expectativa','dos servidores',WHITE,YEL)
    for i,x in enumerate((140,260,380,500,620)):person(d,x,500,t,i%4,(t-.3-i*.15)/.45)
    P(d,360,860,620,80,t,2.4,RED2,'mas nenhuma medida',40,WHITE)
def c6_(d,t):
    BG(d,DK2);k=pop(t/.4)
    txt(d,360,330,'A nota não mostra',max(1,int(52*k)),WHITE);txt(d,360,410,'os números do aperto',max(1,int(46*k)),YEL)
    c=pop((t-.8)/.5)
    if c>0:el(d,360,780,130*c,YEL);txt(d,360,780,'?',max(1,int(190*c)),DARK)
    P(d,360,1020,640,70,t,2.6,CREAM,'nem o custo do abono',32,DARK)
def c7_(d,t):
    BG(d,RED);tb(d,360,300,'Quem mantém',72,WHITE,t,0);tb(d,360,400,'a cidade funcionando',52,WHITE,t,.4);tb(d,360,560,'merece',90,YEL,t,1.2);tb(d,360,680,'explicação',100,WHITE,t,1.6)
CAB=dict(starts=[0,5.6,12.6,16.5,23.2,27.6,33.0,37.6,40.8],scenes=[c0_,c1_,c2_,c3_,c4_,c5_,c6_,c7_,likecard],
  audio='/mnt/user-data/uploads/0ccc60c9-abono_natal.m4a',dur=43.8,out='out/11-abono-cachoeiro.mp4',foot='Fonte: Aqui Notícias · 11/12/2026',music='musica_cb.wav')

# ---- VALE VILA VELHA
def v0_(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['+ R$ 2.500','NO VALE'],78)
    coins(d,360,880,5,t-.8)
    P(d,360,1030,600,70,t,1.6,CREAM,'Câmara de Vila Velha',32,DARK)
def v1_(d,t):
    BG(d,PUR);tb(d,360,300,'E os vereadores',66,WHITE,t,0);tb(d,360,420,'se incluíram',80,YEL,t,.5)
    for i,x in enumerate((150,290,430,570)):person(d,x,640,t,i,(t-1.0-i*.2)/.45)
def v2_(d,t):
    BG(d,CREAM);head(d,t,'Diário Oficial','na quinta',DARK,RED2)
    cal(d,360,540,'DEZ','10','2026',pop((t-.4)/.5))
    P(d,360,800,420,80,t,1.8,YEL,'segundo A Gazeta',34,DARK)
def v3_(d,t):
    BG(d,DK2);head(d,t,'Quem recebe','',WHITE,YEL)
    for i,(l,c) in enumerate((('servidores efetivos',CREAM),('comissionados',YEL),('cedidos',LIL),('os próprios vereadores',RED2))):P(d,360,360+i*130,600,92,t,.6+i*1.2,c,l,36,WHITE if c==RED2 else DARK)
def v4_(d,t):
    BG(d,YEL);head(d,t,'Aposentados e pensionistas','da Câmara',DARK,RED2)
    for i,x in enumerate((200,360,520)):person(d,x,520,t,i,(t-.3-i*.2)/.45)
    P(d,360,860,620,80,t,1.8,PUR,'abono do mesmo valor',38,WHITE)
def v5_(d,t):
    BG(d,CREAM);head(d,t,'Vale só','para este mês',DARK,RED2)
    bank(d,360,540,pop((t-.4)/.5),PUR)
    P(d,360,830,640,80,t,1.6,RED2,'sai do orçamento',40,WHITE);P(d,360,940,560,80,t,2.6,DARK,'da própria Câmara',40,CREAM)
def v6_(d,t):
    BG(d,DK2);tb(d,360,260,'A reportagem não diz',50,WHITE,t,0)
    P(d,360,420,600,80,t,1.0,PUR,'quantas pessoas recebem',34,WHITE);P(d,360,540,560,80,t,2.2,RED2,'nem o custo total',38,WHITE)
    c=pop((t-3.0)/.5)
    if c>0:el(d,360,880,130*c,YEL);txt(d,360,880,'?',max(1,int(190*c)),DARK)
def v7_(d,t):
    BG(d,PUR);head(d,t,'Enquanto isso,','em Cachoeiro',WHITE,YEL)
    house(d,360,520,pop((t-.4)/.5)*.9)
    P(d,360,840,620,90,t,1.6,RED2,'servidor fica sem',42,WHITE);tb(d,360,990,'abono nenhum',80,YEL,t,2.4)
def v8_(d,t):
    BG(d,RED);tb(d,360,330,'Dinheiro público',72,WHITE,t,0);tb(d,360,440,'precisa de',66,WHITE,t,.4);tb(d,360,590,'transparência',78,YEL,t,.9)
VV=dict(starts=[0,5.4,7.8,12.0,17.5,21.9,27.4,31.6,36.8,39.7],scenes=[v0_,v1_,v2_,v3_,v4_,v5_,v6_,v7_,v8_,likecard],
  audio='/mnt/user-data/uploads/8fa42a8f-vale_alimenta__o.m4a',dur=42.4,out='out/11-vale-vila-velha.mp4',foot='Fonte: A Gazeta · 11/12/2026',music='musica_vv.wav')

# ---- GUARAPARI
def g0_(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['ORÇAMENTO','SEM VOTAÇÃO'],70)
    coins(d,360,880,6,t-.8)
    P(d,360,1030,640,70,t,1.6,CREAM,'Guarapari · 2027 · R$ 900 mi',30,DARK)
def g1_(d,t):
    BG(d,CREAM);head(d,t,'As comissões','pediram mais tempo',DARK,RED2)
    clock(d,360,560,150*pop((t-.4)/.5),t*2)
    P(d,360,860,520,70,t,1.6,YEL,'segundo a TV Guarapari',30,DARK)
def g2_(d,t):
    BG(d,PUR);head(d,t,'Mas na sessão de quinta','os vereadores aprovaram',WHITE,YEL)
    k=pop((t-.5)/.45)
    if k>0:txt(d,360,560,'4',max(1,int(380*k)),YEL)
    P(d,360,860,620,80,t,1.8,RED2,'projetos da prefeitura',40,WHITE)
def g3_(d,t):
    BG(d,DK2);head(d,t,'Um deles deixa','o prefeito remanejar',WHITE,YEL)
    k=pop((t-.5)/.45)
    if k>0:txt(d,360,560,'10%',max(1,int(280*k)),YEL)
    P(d,360,830,640,80,t,1.8,CREAM,'da despesa deste ano',38,DARK);P(d,360,940,560,80,t,3.4,RED2,'entre as áreas',40,WHITE)
def g4_(d,t):
    BG(d,YEL);head(d,t,'Outros projetos','tratam de',DARK,RED2)
    P(d,360,480,420,100,t,.8,PUR,'saúde',56,WHITE);P(d,360,640,600,100,t,1.8,RED2,'professores',50,WHITE);P(d,360,780,560,80,t,2.6,DARK,'temporários',44,CREAM)
def g5_(d,t):
    BG(d,NIGHT);head(d,t,'Na sessão, alerta:','',WHITE,YEL)
    person(d,360,500,t,2,(t-.3)/.5)
    P(d,360,800,640,90,t,1.4,RED2,'servidor não pode ficar',38,WHITE);P(d,360,920,560,90,t,2.4,YEL,'sem salário',50,DARK)
def g6_(d,t):
    BG(d,CREAM);head(d,t,'O orçamento decide','quanto vai para',DARK,RED2)
    for i,(l,c) in enumerate((('saúde',RED2),('escola',PUR),('salário',GREEN))):
        k=pop((t-.8-i*.8)/.45);card(d,[40+i*220,420,240+i*220,640],k,c)
        if k>.8:txt(d,140+i*220,530,l,32,WHITE)
def g7_(d,t):
    BG(d,RED);tb(d,360,330,'Volta em',70,WHITE,t,0);tb(d,360,440,'sessão extra',90,YEL,t,.4);tb(d,360,620,'sem data',100,WHITE,t,1.2)
GU=dict(starts=[0,6.3,10.7,16.4,21.9,26.0,31.0,36.0,38.6],scenes=[g0_,g1_,g2_,g3_,g4_,g5_,g6_,g7_,likecard],
  audio='/mnt/user-data/uploads/8f379dee-guarapari.m4a',dur=41.4,out='out/11-guarapari-orcamento.mp4',foot='Fonte: TV Guarapari · 11/12/2026',music='musica_gu.wav')

# ---- PILULA SALARIO
def s0_(d,t):
    BG(d,INK);capsule(d,360,480,500,200,pop(t/.5))
    k=pop((t-.7)/.4);txt(d,360,740,'PÍLULA',max(1,int(120*k)),YEL);txt(d,360,870,'VERMELHA',max(1,int(112*k)),WHITE)
    P(d,360,1030,640,80,t,1.9,RED2,'salário e força de trabalho',34,WHITE)
def s1_(d,t):
    BG(d,DK2);head(d,t,'No porto, na usina','ou no ônibus',WHITE,YEL)
    ship(d,200,560);factory(d,520,580);bus(d,210,780,YEL,.9)
    P(d,360,980,620,80,t,2.2,PUR,'o que você vende?',40,WHITE)
def s2_(d,t):
    BG(d,RED);tb(d,360,250,'Segundo Marx,',60,WHITE,t,0);tb(d,360,360,'o trabalhador',60,WHITE,t,.4)
    tb(d,360,480,'não vende',70,YEL,t,.9);tb(d,360,640,'o trabalho',110,WHITE,t,1.4)
    xmark(d,360,880,70*pop((t-2.2)/.4),20,YEL)
def s3_(d,t):
    BG(d,PUR);head(d,t,'Vende a','FORÇA DE TRABALHO',WHITE,YEL)
    person(d,360,500,t,1,(t-.3)/.5)
    P(d,360,780,640,80,t,1.8,YEL,'capacidade de trabalhar',36,DARK);P(d,360,900,560,80,t,3.2,RED2,'por um tempo combinado',32,WHITE)
def s4_(d,t):
    BG(d,CREAM);head(d,t,'O salário','é o preço dessa força',DARK,RED2)
    coins(d,360,780,5,t-.6);P(d,360,900,520,80,t,1.8,PUR,'preço',50,WHITE)
def s5_(d,t):
    BG(d,DK2);head(d,t,'O valor dela é o que','você precisa para',WHITE,YEL)
    for i,(l,c) in enumerate((('viver',YEL),('criar a família',RED2),('voltar no dia seguinte',CREAM))):P(d,360,420+i*140,620,100,t,.8+i*1.7,c,l,38,WHITE if c==RED2 else DARK)
def s6_(d,t):
    BG(d,YEL);head(d,t,'Por isso o salário','é sempre disputa',DARK,RED2)
    vs(d,t,.6,[40,380,350,700],PUR,'PATRÃO','paga menos',44)
    vs(d,t,1.6,[370,380,680,700],RED2,'TRABALHADOR','quer mais',44)
def s7_(d,t):
    BG(d,NIGHT);head(d,t,'No Transcol,','as empresas ofereceram',WHITE,YEL)
    k=pop((t-.6)/.45)
    if k>0:txt(d,360,560,'1%',max(1,int(300*k)),YEL)
    bus(d,200,800,RED2,1.2)
def s8_(d,t):
    BG(d,RED);tb(d,360,300,'Mas você produz',64,WHITE,t,0);tb(d,360,450,'MAIS',150,YEL,t,.5)
    tb(d,360,640,'do que recebe',64,WHITE,t,1.0)
    a=eo((t-1.2)/.8);b=eo((t-1.8)/.8)
    rr(d,[160,1060-300*a,320,1060],12,fill=PUR);rr(d,[400,1060-460*b,560,1060],12,fill=YEL)
def s9_(d,t):
    BG(d,INK);capsule(d,360,420,400,160,pop(t/.5))
    tb(d,360,640,'Essa diferença',64,WHITE,t,.5);tb(d,360,740,'fica para a',64,WHITE,t,.9);tb(d,360,880,'próxima pílula',76,YEL,t,1.3)
SP=dict(starts=[0,3.84,8.7,12.1,17.4,19.9,26.5,29.8,32.4,34.8,38.0],scenes=[s0_]+[PV(f) for f in (s1_,s2_,s3_,s4_,s5_,s6_,s7_,s8_,s9_)]+[likecard_pl],
  audio='/mnt/user-data/uploads/0d4b2db7-pilula_vermelha_3.m4a',dur=40.5,out='out/11-pilula-salario.mp4',foot='Marx · O Capital, Livro I',music='musica_sp.wav')

which=sys.argv[1];mode=sys.argv[2]
cfg,chk={'tr':(TR,[2,9,17,23,28,32,37,40]),'bt':(BT,[2,7,11,16,20,26,32,35]),
 'cb':(CAB,[2,8,14,20,25,30,35,39,42]),'vv':(VV,[2,6.5,10,15,19,24,29,34,38,41]),
 'gu':(GU,[2,8,13,19,24,28,33,37,40]),'sp':(SP,[1,5,10,15,18.5,23,28,31,33.5,36.5])}[which]
build(cfg,chk if mode=='check' else None)
