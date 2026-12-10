# ================= ABONO =================
def ab0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['ABONO DE NATAL','R$ 1 MIL'],72)
    coins(d,360,860,4,t-.8)
    P(d,360,1030,560,70,t,1.8,CREAM,'servidores do ES',34,DARK)
def ab1(d,t):
    BG(d,CREAM);head(d,t,'Assembleia aprovou','na quarta (9/12)',DARK,RED2)
    bank(d,360,620,pop((t-.4)/.5),PUR)
    P(d,360,900,640,80,t,1.8,YEL,'segundo Café com Política ES',28,DARK)
def ab2(d,t):
    BG(d,PUR);head(d,t,'Pagamento único','',WHITE,YEL)
    P(d,360,420,560,100,t,.7,YEL,'folha de dezembro',42,DARK)
    P(d,360,590,620,100,t,2.0,RED2,'não entra no salário',40,WHITE)
    k=pop((t-2.8)/.4)
    if k>0:xmark(d,360,800,60*k,18,YEL)
def ab3(d,t):
    BG(d,DK2);tb(d,360,230,'Segundo o governo,',40,CREAM,t,0)
    n=int(94808*eo((t-.4)/1.8));s=f'{n:,}'.replace(',','.')
    txt(d,360,430,s,150,YEL);tb(d,360,570,'pessoas só no Executivo',40,WHITE,t,1.6)
    for i,(l,c) in enumerate((('ativos',RED2),('aposentados',PUR),('pensionistas',CREAM))):P(d,360,720+i*115,520,90,t,3.4+i*1.2,c,l,40,DARK if c==CREAM else WHITE)
def ab4(d,t):
    BG(d,YEL);head(d,t,'Depósito','até 24 de dezembro',DARK,RED2)
    cal(d,360,600,'DEZ','24','2026',pop((t-.5)/.5),RED2)
def ab5(d,t):
    BG(d,CREAM);head(d,t,'No ano passado','foi mais',DARK,RED2)
    k=pop((t-.5)/.45);card(d,[60,330,660,520],k,PUR)
    if k>.8:txt(d,360,425,'R$ 1.200',88,YEL)
    arrow_down(d,360,640,pop((t-2.0)/.4)*.45)
    j=pop((t-2.8)/.45);card(d,[60,780,660,970],j,RED2)
    if j>.8:txt(d,300,875,'agora',30,CREAM);txt(d,440,875,'R$ 1.000',64,WHITE)
def ab6(d,t):
    BG(d,NIGHT);head(d,t,'Na votação,','deputados criticaram o valor',WHITE,YEL)
    person(d,200,430,t,1,(t-.3)/.5);person(d,520,430,t,2,(t-.8)/.5)
    P(d,200,720,310,64,t,1.2,YEL,'Camila Valadão',26,DARK);P(d,520,720,310,64,t,1.7,YEL,'Coronel Weliton',26,DARK)
    k=pop((t-4.6)/.5);card(d,[60,850,660,1060],k,GREEN)
    if k>.8:txt(d,360,920,'as contas do Estado',36,WHITE);txt(d,360,990,'fecham no azul',56,YEL)
def ab7(d,t):
    BG(d,RED);tb(d,360,270,'Abono ajuda,',68,WHITE,t,0);tb(d,360,380,'mas encolheu',80,YEL,t,.6);tb(d,360,490,'e não dura',68,WHITE,t,1.4)
    coins(d,360,900,2,t-1.8)
AB=dict(starts=[0,5.24,10.04,14.48,22.24,25.44,30.0,37.2,40.32],scenes=[ab0,ab1,ab2,ab3,ab4,ab5,ab6,ab7,likecard],
  audio='/mnt/user-data/uploads/292d35fe-Abono.m4a',dur=43.0,out='out/abono-servidores-es.mp4',foot='Fonte: Café com Política ES · 09/12/2026',music='musica_ab.wav')

# ================= CONTA DE AGUA =================
def bucket(d,cx,cy,k):
    if k<=0:return
    poly(d,[(cx-70*k,cy-60*k),(cx+70*k,cy-60*k),(cx+50*k,cy+60*k),(cx-50*k,cy+60*k)],(150,155,170))
    d.arc(sc([cx-70*k,cy-110*k,cx+70*k,cy+10*k]),180,360,fill=(90,95,110),width=6*S)
    rr(d,[cx-70*k,cy-66*k,cx+70*k,cy-50*k],6,fill=(110,115,130))
def ca0(d,t):
    BG(d,NIGHT);oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['CONTA DE ÁGUA','SOBE 6,34%'],66)
    drop(d,360,760,pop((t-.6)/.5)*1.4)
    P(d,360,1030,560,70,t,1.6,CREAM,'Linhares · a partir de hoje',30,DARK)
def ca1(d,t):
    BG(d,CREAM);head(d,t,'Água e esgoto do SAAE','sobem',DARK,RED2)
    n=6.34*eo((t-.4)/1.2);txt(d,360,520,f'{n:.2f}%'.replace('.',','),190,RED2)
    P(d,360,740,640,80,t,2.0,PUR,'agência reguladora do Estado',28,WHITE);P(d,360,850,420,70,t,3.6,YEL,'segundo o ES Fala',32,DARK)
def ca2(d,t):
    BG(d,PUR);tb(d,360,330,'O aumento chega',56,WHITE,t,0);tb(d,360,420,'junto com',56,WHITE,t,.3);tb(d,360,570,'RECLAMAÇÃO',78,YEL,t,.8)
    person(d,360,760,t,2,(t-1.3)/.5)
def ca3(d,t):
    BG(d,CREAM);head(d,t,'Bairro Aviso,','em novembro',DARK,RED2)
    clock(d,360,560,150,t*2.4,3)
    P(d,360,860,620,80,t,1.0,PUR,'a água só chegava',36,WHITE);P(d,360,970,420,90,t,2.4,RED2,'à noite',54,WHITE)
def ca4(d,t):
    BG(d,YEL);head(d,t,'No Canivete,','um vereador em plenário',DARK,RED2)
    person(d,230,470,t,1,(t-.4)/.5);bucket(d,520,640,pop((t-1.2)/.5)*1.3)
    P(d,360,900,640,90,t,2.0,DARK,'tomou banho de balde',38,CREAM)
def ca5(d,t):
    BG(d,NIGHT);head(d,t,'Vereador Roque Chile','pediu uma',WHITE,YEL)
    tb(d,360,500,'CPI',230,YEL,t,.8);P(d,360,700,600,80,t,1.8,CREAM,'para investigar o SAAE',34,DARK)
    P(d,360,830,560,80,t,4.2,RED2,'falta de água',40,WHITE);P(d,360,940,620,80,t,5.1,PUR,'esgoto a céu aberto',38,WHITE)
def ca6(d,t):
    BG(d,DK2);k=pop(t/.4)
    txt(d,360,330,'A matéria não traz',max(1,int(52*k)),WHITE);txt(d,360,410,'resposta do SAAE',max(1,int(56*k)),YEL)
    c=pop((t-.8)/.5)
    if c>0:el(d,360,780,130*c,YEL);txt(d,360,780,'?',max(1,int(190*c)),DARK)
def ca7(d,t):
    BG(d,RED);tb(d,360,260,'Pagar mais caro',64,WHITE,t,0);tb(d,360,350,'por torneira seca',64,YEL,t,.5)
    drop(d,360,680,pop((t-1.0)/.5)*1.3);xmark(d,360,700,80*pop((t-1.6)/.4),22,WHITE)
    tb(d,360,960,'não dá',130,WHITE,t,2.0)
CA2=dict(starts=[0,6.36,13.72,16.3,22.3,26.3,33.2,35.6,38.8],scenes=[ca0,ca1,ca2,ca3,ca4,ca5,ca6,ca7,likecard],
  audio='/mnt/user-data/uploads/d1fadf08-ContaDeAgua.m4a',dur=41.47,out='out/conta-agua-linhares.mp4',foot='Fonte: ES Fala · 08/12/2026',music='musica_ca2.wav')
