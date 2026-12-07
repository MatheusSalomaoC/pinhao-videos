import math, subprocess, sys, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
base=open('s2d2.py').read()
exec(base[:base.index('def s1')])   # cores, helpers, person, skyline
FPS=24
GREEN=(30,110,80)

def head(d,t,a,b,ca,cb):
    for i,(s,c) in enumerate(((a,ca),(b,cb))):
        if not s: continue
        k=eo((t-i*.3)/.35)
        if k>0:txt(d,360,170+i*70+30*(1-k),s,46,c)
def sign(d,x0,y0,x1,y1,t,lines,size):
    rr(d,[x0-10,y0-10,x1+10,y1+10],40,fill=(20,20,25),outline=YEL,width=6)
    rr(d,[x0,y0,x1,y1],32,fill=(12,8,14))
    for q in range(14):
        c=YEL if (q+int(t*3))%2 else (120,90,0)
        el(d,x0+32+q*(x1-x0-64)/13,y0+24,6,c);el(d,x0+32+q*(x1-x0-64)/13,y1-24,6,c)
    for j,l in enumerate(lines):txt(d,(x0+x1)/2,(y0+y1)/2+(j-(len(lines)-1)/2)*size*1.18,l,size,(255,176,0))
def heart(d,cx,cy,k,c):
    el(d,cx-70*k,cy-30*k,85*k,c);el(d,cx+70*k,cy-30*k,85*k,c);poly(d,[(cx-150*k,cy+10*k),(cx+150*k,cy+10*k),(cx,cy+190*k)],c)
def likecard(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL)
    for i in range(16):
        a=i*math.tau/16+t*.3;poly(d,[(360,600),(360+1200*math.cos(a),600+1200*math.sin(a)),(360+1200*math.cos(a+.18),600+1200*math.sin(a+.18))],(250,208,40))
    txt(d,360,230,'Curtiu?',100,DARK)
    k=pop((t-.2)/.5)*(1+.06*math.sin(t*9));heart(d,360,560,k,RED2)
    txt(d,360,880,'Deixa o like e',58,DARK);txt(d,360,955,'segue o Pinhão Vermelho',50,RED)
    g=pop((t-1)/.4);rr(d,[360-210*g,1070-40*g,360+210*g,1070+40*g],40,fill=PUR);txt(d,360,1070,'@pinhaovermelho',max(1,int(32*g)),WHITE)
def card(d,box,k,fill,**kw):
    x0,y0,x1,y1=box;cx=(x0+x1)/2;cy=(y0+y1)/2;w=(x1-x0)/2*k;h=(y1-y0)/2*k
    if k>0:rr(d,[cx-w,cy-h,cx+w,cy+h],26,fill=fill,**kw)

# ---------------- SANTA TERESA ----------------
def prefeitura(d,x,y,k):
    # k 0..1 crescimento
    if k<=0:return
    h=lambda v:v*k
    rr(d,[x-190,y+160-h(30),x+190,y+160],6,fill=DARK)
    rr(d,[x-170,y+130-h(20),x+170,y+140],4,fill=(200,185,160))
    for i in range(5):rr(d,[x-140+i*70-14,y+20+(1-k)*110,x-140+i*70+14,y+130],4,fill=CREAM)
    poly(d,[(x-190,y+22+(1-k)*110),(x+190,y+22+(1-k)*110),(x,y-70+(1-k)*110)],RED2)
    rr(d,[x-30,y+70+(1-k)*60,x+30,y+130],6,fill=PUR)
def t1(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(28,12,52))
    oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,470+oy,t,['CONCURSO','SANTA TERESA'],72)
    prefeitura(d,360,640,eo((t-.5)/.6))
    if t>1.2:
        k=pop((t-1.2)/.4);rr(d,[360-250*k,1010-60*k,360+250*k,1010+60*k],30,fill=YEL);txt(d,360,1010,'356 VAGAS',max(1,int(70*k)),DARK)
def t2(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Concurso aberto','para todos os níveis',DARK,RED2)
    n=int(356*eo((t-.3)/2.2));txt(d,360,470,str(n),250,RED2);txt(d,360,620,'vagas',50,PUR)
    k=pop((t-3.2)/.4)
    if k>0:rr(d,[360-210*k,730-45*k,360+210*k,730+45*k],28,fill=DARK);txt(d,360,730,'57 cargos',max(1,int(44*k)),YEL)
    for i,(l,c) in enumerate((('Fundamental',PUR),('Médio',RED2),('Superior',DARK))):
        g=pop((t-[4.8,6.2,7.4][i])/.4)
        card(d,[40+i*225,840,225+i*225,960],g,c)
        if g>.5:txt(d,132+i*225,900,l,max(1,int(25*g)),WHITE)
    txt(d,360,1050,'em 57 cargos diferentes',28,PUR) if t>8 else None
def t3(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'Salários','de R$ 1.621 a R$ 7.280',WHITE,YEL)
    g1=eo((t-.6)/.7);g2=eo((t-1.6)/.9)
    h1=1621/7280*520*g1;h2=520*g2
    rr(d,[120,900-h1,300,900],12,fill=LIL);rr(d,[420,900-h2,600,900],12,fill=YEL)
    d.rectangle(sc([80,900,640,910]),fill=CREAM)
    if g1>.9:txt(d,210,860-h1,'R$ 1.621',32,WHITE)
    if g2>.9:txt(d,510,860-h2,'R$ 7.280',32,DARK if False else WHITE)
    if t>2.9:
        k=pop((t-2.9)/.4);card(d,[110,980,610,1100],k,CREAM)
        if k>.5:txt(d,360,1015,'+ auxílio-alimentação',max(1,int(28*k)),PUR);txt(d,360,1062,'R$ 800',max(1,int(46*k)),RED2)
def cal(d,x,y,mes,dia,ano,k,col=RED2):
    if k<=0:return
    card(d,[x-130,y-110,x+130,y+120],k,CREAM)
    if k>.6:
        rr(d,[x-130,y-110,x+130,y-50],26,fill=col);txt(d,x,y-80,mes,34,WHITE);txt(d,x,y+25,dia,130,DARK);txt(d,x,y+90,ano,26,PUR)
def t4(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL);head(d,t,'Inscrições','pelo Instituto Access',DARK,RED)
    cal(d,190,500,'DEZEMBRO','09','2026',pop((t-.5)/.5))
    if t>1.4:
        g=eo((t-1.4)/.4);line(d,[(325,500),(325+70*g,500)],DARK,10);poly(d,[(395*g+325*(1-g),480),(395*g+325*(1-g),520),(425*g+325*(1-g),500)],DARK) if g>.9 else None
    cal(d,530,500,'JANEIRO','14','2027',pop((t-1.8)/.5),PUR)
    if t>3.0:
        k=pop((t-3.0)/.45);card(d,[100,740,620,940],k,DARK)
        if k>.5:txt(d,360,800,'Taxa de inscrição',max(1,int(34*k)),CREAM);txt(d,360,880,'R$ 42 a R$ 57',max(1,int(62*k)),YEL)
def t5(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Tem cota','nas vagas',DARK,RED2)
    for i,(l,p,c,t0) in enumerate((('Pessoas negras',20,RED2,1.9),('Indígenas',5,PUR,5.6),('Pessoas com deficiência',5,DARK,9.3))):
        y=380+i*230;g=eo((t-t0)/.7)
        if g>0:
            txt(d,360,y,l,36,c);rr(d,[80,y+40,640,y+140],34,fill=(222,208,182))
            rr(d,[80,y+40,80+560*p/20*g,y+140],34,fill=c);txt(d,80+max(70,560*p/20*g)/2 if p>5 else 150,y+90,f'{int(p*g)}%',54,WHITE)
def t6(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'A prova será em','',WHITE,YEL)
    cal(d,360,640,'FEVEREIRO','14','2027',pop((t-.4)/.5))
def t7(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(40,10,22));head(d,t,'Concurso','x contrato temporário',WHITE,YEL)
    k=pop((t-.7)/.5)
    card(d,[60,380,660,700],k,CREAM)
    if k>.5:
        el(d,170,540,56,GREEN);line(d,[(145,540),(165,562),(200,515)],WHITE,12)
        txt(d,420,490,'Vaga estável',max(1,int(40*k)),DARK);txt(d,420,550,'e com direitos',max(1,int(36*k)),PUR);txt(d,420,610,'(concurso)',max(1,int(28*k)),RED2)
    g=pop((t-3.6)/.5)
    card(d,[60,780,660,1060],g,(70,60,80))
    if g>.5:
        el(d,170,920,56,RED2);line(d,[(145,895),(195,945)],WHITE,12);line(d,[(195,895),(145,945)],WHITE,12)
        txt(d,420,880,'Contrato',max(1,int(40*g)),WHITE);txt(d,420,935,'temporário',max(1,int(40*g)),WHITE);txt(d,420,995,'sem estabilidade',max(1,int(28*g)),YEL)
ST=dict(starts=[0,3.0,12.2,16.8,24.2,37.1,39.8,46.5],scenes=[t1,t2,t3,t4,t5,t6,t7,likecard],
  audio='/mnt/user-data/uploads/536ccc64-Video_Project_2_1.m4a',dur=52.63,out='out/concurso-santa-teresa.mp4',
  foot='Fonte: A Gazeta · 03/12/2026',music='musica_st.wav')

# ---------------- CACHOEIRO ----------------
def bag(d,x,y,r,c=(38,92,66)):
    el(d,x,y,r,c);el(d,x-r*.25,y+r*.15,r*.8,c)
    poly(d,[(x-r*.18,y-r*.75),(x-r*.62,y-r*1.25),(x-r*.05,y-r*.95)],c);poly(d,[(x+r*.18,y-r*.75),(x+r*.62,y-r*1.25),(x+r*.05,y-r*.95)],c)
    rr(d,[x-r*.14,y-r*.9,x+r*.14,y-r*.7],3,fill=(24,60,44));d.arc(sc([x-r*.6,y-r*.5,x+r*.2,y+r*.4]),200,260,fill=(120,170,140),width=max(1,int(r*.12))*S)
def truck(d,x,y,s=1,c=GREEN):
    rr(d,[x,y,x+170*s,y+90*s],14*s,fill=c);rr(d,[x+170*s,y+25*s,x+230*s,y+90*s],12*s,fill=YEL)
    rr(d,[x+185*s,y+35*s,x+220*s,y+60*s],5*s,fill=DARK)
    for wx in(40,190):el(d,x+wx*s,y+96*s,22*s,DARK);el(d,x+wx*s,y+96*s,9*s,CREAM)
def c1(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(28,12,52))
    oy=-450*(1-eo(t/.5))
    sign(d,40,140+oy,680,470+oy,t,['LIXO','ACUMULADO'],86)
    d.rectangle(sc([0,900,W,H]),fill=(45,35,60))
    pts=[(120,860,60),(230,880,54),(330,850,66),(450,875,56),(560,855,62),(180,790,48),(400,780,52),(520,770,46),(300,720,44)]
    for i,(x,y,r) in enumerate(pts):
        k=pop((t-.6-i*.25)/.4)
        if k>0:bag(d,x,y+(1-k)*-200,r*k)
    if t>2.6:
        k=pop((t-2.6)/.4);rr(d,[360-260*k,1040-45*k,360+260*k,1040+45*k],30,fill=CREAM);txt(d,360,1040,'Cachoeiro de Itapemirim',max(1,int(32*k)),DARK)
def wk(d,x,y,col):
    rr(d,[x-16,y,x+16,y+60],8,fill=col);el(d,x,y-16,14,(198,134,98))
def c2(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'A empresa CTA','cortou gente e caminhões',DARK,RED2)
    k=pop((t-.6)/.5)
    if k>0:rr(d,[360-280*k,390-34*k,360+280*k,390+34*k],26,fill=PUR);txt(d,360,390,'coleta desde julho de 2025',max(1,int(26*k)),WHITE)
    for i in range(4):
        gone=t>[3.4,3.9,4.4,4.9][i] and i>=2
        if gone:continue
        a=pop((t-1.2-i*.2)/.4)
        if a>0:truck(d,40+(i%2)*330,520+(i//2)*170,.62*a)
    for i in range(8):
        if i>=4 and t>5.6+0.15*(i-4):continue
        a=pop((t-2.0-i*.1)/.3)
        if a>0:wk(d,70+i*80,850,[RED2,PUR,DARK,YEL][i%4])
    if t>3.4:
        g=pop((t-3.4)/.4);txt(d,360,970,'menos caminhões',max(1,int(36*g)),RED2)
    if t>5.6:
        g=pop((t-5.6)/.4);txt(d,360,1030,'menos trabalhadores',max(1,int(36*g)),RED2)
def c3(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'Prefeitura','encerra o contrato',WHITE,YEL)
    k=pop((t-.5)/.5)
    card(d,[130,360,590,720],k,CREAM)
    if k>.6:
        for i in range(6):rr(d,[170,400+i*30,550-(i%3)*60,412+i*30],5,fill=(170,150,160))
        s=pop((t-1.0)/.4)
        if s>0:rr(d,[360-170*s,620-40*s,360+170*s,620+40*s],14,fill=RED2);txt(d,360,620,'ENCERRADO',max(1,int(40*s)),WHITE)
    if t>2.0:
        g=eo((t-2.0)/.4)
        line(d,[(360,830),(360,1000)],YEL,10);line(d,[(210,860),(510,860)],YEL,10);poly(d,[(320,1000),(400,1000),(360,960)],YEL)
        for sx in(210,510):
            line(d,[(sx,860),(sx-50,940)],YEL,5);line(d,[(sx,860),(sx+50,940)],YEL,5);d.pieslice(sc([sx-60,910,sx+60,980]),0,180,fill=YEL)
        txt(d,360,1090,'Levou a empresa à Justiça',34,WHITE)
def bubble(d,box,k,fill,tail):
    x0,y0,x1,y1=box
    card(d,box,k,fill)
    if k>.6:poly(d,[(tail,y1-10),(tail+50,y1-10),(tail+10,y1+60)],fill)
def c4(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL);head(d,t,'A prefeitura diz:','',DARK,RED)
    k=pop((t-.5)/.5);bubble(d,[60,330,660,570],k,CREAM,130)
    if k>.6:txt(d,360,415,'Os pagamentos',max(1,int(46*k)),DARK);txt(d,360,490,'estavam em dia',max(1,int(46*k)),RED2)
    g=pop((t-2.6)/.5);bubble(d,[60,680,660,940],g,PUR,500)
    if g>.6:txt(d,360,740,'O problema é financeiro',max(1,int(36*g)),WHITE);txt(d,360,800,'da própria empresa',max(1,int(36*g)),YEL)
    if t>4.2:txt(d,360,1060,'(versão da prefeitura)',30,DARK)
def c5(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(40,10,22))
    k=pop(t/.4)
    txt(d,360,470,'Quem paga',max(1,int(96*k)),WHITE);txt(d,360,600,'a conta?',max(1,int(120*k)),YEL)
def c6(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Quem paga é','quem trabalha',DARK,RED2)
    d.rectangle(sc([0,980,W,1280]),fill=(222,208,182))
    # casa do morador
    rr(d,[40,560,330,980],10,fill=PUR);poly(d,[(20,560),(350,560),(185,430)],RED2);rr(d,[140,760,230,980],8,fill=DARK)
    for i,(x,y,r) in enumerate([(260,940,44),(330,950,40),(240,880,36),(310,895,34)]):
        k=pop((t-.8-i*.4)/.4)
        if k>0:bag(d,x,y,r*k)
    txt(d,185,1050,'morador',30,DARK)
    # gari
    if t>2.2:
        k=eo((t-2.2)/.5);x=560;y=720
        rr(d,[x-40,y,x+40,y+160],20,fill=(235,110,20));rr(d,[x-40,y+60,x+40,y+75],4,fill=(235,240,150))
        for dx in(-22,6):rr(d,[x+dx,y+150,x+dx+16,y+240],8,fill=DARK)
        el(d,x,y-36,36,(141,85,54));d.pieslice(sc([x-38,y-76,x+38,y-12]),180,360,fill=(235,110,20))
        line(d,[(x+36,y+30),(x+90,y+160)],(110,70,40),8);txt(d,x,1050,'gari',30,DARK)
    if t>3.8:
        g=pop((t-3.8)/.5)
        if g>0:rr(d,[360-270*g,1135-50*g,360+270*g,1135+50*g],28,fill=DARK);txt(d,360,1135,'e os direitos dele?',max(1,int(34*g)),YEL)
def c7(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'Vale cobrar:','',WHITE,YEL)
    k=pop((t-.6)/.5);card(d,[50,420,670,820],k,YEL)
    if k>.6:
        txt(d,360,530,'o que acontece',max(1,int(44*k)),DARK);txt(d,360,600,'com os direitos dos',max(1,int(44*k)),DARK);txt(d,360,690,'trabalhadores',max(1,int(66*k)),RED2);txt(d,360,770,'da CTA',max(1,int(66*k)),RED2)
CA=dict(starts=[0,4.0,12.08,16.0,21.69,23.17,29.11,32.86],scenes=[c1,c2,c3,c4,c5,c6,c7,likecard],
  audio='/mnt/user-data/uploads/26b248b9-Video_Project_3.m4a',dur=34.85,out='out/lixo-cachoeiro.mp4',
  foot='Fonte: Aqui Notícias · 03/12/2026',music='musica_ca.wav')

def build(cfg,check):
    st=cfg['starts'];sc_=cfg['scenes'];EXTRA=2.5;DUR=cfg['dur']+EXTRA
    def render(f):
        t=f/FPS;im=Image.new('RGB',(W*S,H*S));d=ImageDraw.Draw(im)
        i=max(j for j in range(len(st)) if t>=st[j]);sc_[i](d,t-st[i])
        for c in st[1:]:
            u=(t-c)/.18
            if -1<u<1:
                x=u*W*1.1;d.rectangle(sc([x-20,0,x+W+20,H]) if u<0 else sc([x,0,x+W,H]),fill=RED)
        rr(d,[90,1212,630,1268],20,fill=DARK);txt(d,360,1229,cfg['foot'],17,CREAM);txt(d,360,1252,'Conteúdo gerado com IA',17,CREAM)
        return im.resize((W,H),Image.LANCZOS)
    if check:
        sheet=Image.new('RGB',(1440,1280))
        times=check
        for k,tt in enumerate(times[:8]):sheet.paste(render(int(tt*FPS)).resize((360,640)),((k%4)*360,(k//4)*640))
        sheet.save(cfg['out'].replace('.mp4','-check.jpg'));return
    sr=48000;m=np.zeros(int(sr*DUR))
    ch=[(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(164.8,196,246.9)]
    for b in range(int(DUR/1.94)+1):
        c=ch[b%4]
        for k,idx in enumerate((0,1,2,1,0,2,1,2)):
            for fr,v,dd in ((c[idx]*2,.18,.5),(c[0]/2,.35 if k==0 else 0,1.9)):
                i0=int((b*1.94+k*.2425)*sr);n=min(int(dd*sr),len(m)-i0)
                if n>0 and v:tt=np.arange(n)/sr;m[i0:i0+n]+=v*np.minimum(tt/.01,1)*np.exp(-3*tt/dd)*(np.sin(2*np.pi*fr*tt)+.25*np.sin(4*np.pi*fr*tt))
    m*=np.clip((DUR-np.arange(len(m))/sr)/1.5,0,1)
    with wave.open(cfg['music'],'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m/np.abs(m).max()*20000).astype(np.int16).tobytes())
    FILT=f'[2:a]loudnorm=I=-16:TP=-1.5,aresample=48000,apad=pad_dur={EXTRA}[v];[1:a]volume=0.10[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(FPS),'-i','-','-i',cfg['music'],'-i',cfg['audio'],'-filter_complex',FILT,'-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','21','-c:a','aac','-b:a','128k','-t',str(DUR),cfg['out']],stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)):p.stdin.write(render(f).tobytes())
    p.stdin.close();assert p.wait()==0

which=sys.argv[1];mode=sys.argv[2]
cfg,chk={'st':(ST,[1.5,7,14.5,22,30,38,43,48]),'ca':(CA,[2,8,14.5,18,22,26,31,34])}[which]
build(cfg,chk if mode=='check' else None)
