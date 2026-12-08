import math, subprocess, sys, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
src=open('noticias2.py').read()
exec(src[:src.index('# ---------------- SANTA TERESA')])   # helpers: cores, head, sign, heart, card
FPS=24
EXTRA=3.5
SITE='www.pinhaovermelho.com.br'

def likecard(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL)
    for i in range(16):
        a=i*math.tau/16+t*.3;poly(d,[(360,520),(360+1200*math.cos(a),520+1200*math.sin(a)),(360+1200*math.cos(a+.18),520+1200*math.sin(a+.18))],(250,208,40))
    txt(d,360,150,'Curtiu?',92,DARK)
    k=pop((t-.2)/.5)*(1+.06*math.sin(t*9));heart(d,360,430,k*.8,RED2)
    txt(d,360,740,'Deixa o like e',54,DARK);txt(d,360,805,'segue o Pinhão Vermelho',46,RED)
    g=pop((t-.8)/.4);rr(d,[360-200*g,880-36*g,360+200*g,880+36*g],36,fill=PUR);txt(d,360,880,'@pinhaovermelho',max(1,int(30*g)),WHITE)
    h=pop((t-1.6)/.45)
    if h>0:
        rr(d,[360-300*h,1030-80*h,360+300*h,1030+80*h],30,fill=DARK)
        txt(d,360,998,'A notícia completa está em',max(1,int(27*h)),CREAM);txt(d,360,1052,SITE,max(1,int(33*h)),YEL)
def cal(d,x,y,mes,dia,ano,k,col=RED2):
    if k<=0:return
    card(d,[x-130,y-110,x+130,y+120],k,CREAM)
    if k>.6:
        rr(d,[x-130,y-110,x+130,y-50],26,fill=col);txt(d,x,y-80,mes,34,WHITE);txt(d,x,y+25,dia,130,DARK);txt(d,x,y+90,ano,26,PUR)
def bus(d,x,y,c=YEL,s=1):
    rr(d,[x,y,x+300*s,y+130*s],22*s,fill=c)
    for i in range(4):rr(d,[x+20*s+i*68*s,y+20*s,x+75*s+i*68*s,y+65*s],6*s,fill=DARK)
    for wx in(55,225):el(d,x+wx*s,y+135*s,28*s,DARK);el(d,x+wx*s,y+135*s,11*s,CREAM)
def dtruck(d,x,y,s=1,c=PUR,t=0):
    rr(d,[x,y,x+170*s,y+90*s],14*s,fill=c);rr(d,[x+170*s,y+25*s,x+230*s,y+90*s],12*s,fill=LIL)
    # sem janela de motorista: sensor girando
    el(d,x+200*s,y+22*s,14*s,YEL);d.arc(sc([x+180*s,y+2*s,x+220*s,y+42*s]),(t*200)%360,(t*200)%360+90,fill=DARK,width=3*S)
    for wx in(40,190):el(d,x+wx*s,y+96*s,22*s,DARK);el(d,x+wx*s,y+96*s,9*s,CREAM)
def pill(d,cx,cy,w,h,k,fill,s,size,col):
    if k>0:rr(d,[cx-w/2*k,cy-h/2*k,cx+w/2*k,cy+h/2*k],h/2*k,fill=fill);txt(d,cx,cy,s,max(1,int(size*k)),col) if k>.5 else None

# ================= GREVE =================
def g1(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(28,12,52));oy=-450*(1-eo(t/.5))
    sign(d,40,170+oy,680,520+oy,t,['GREVE','NO TRANSCOL'],88)
    d.rectangle(sc([0,880,W,925]),fill=(45,35,60))
    for q in range(8):d.rectangle(sc([(q*110-(t*60)%110),900,(q*110-(t*60)%110)+50,906]),fill=CREAM)
    bus(d,-320+(t*160)%1100,740,RED2)
    pill(d,360,1030,470,70,pop((t-1.0)/.4),CREAM,'1º dia · segunda, 7/12',32,DARK)
def g2(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Primeiro dia de greve','pico da manhã',DARK,RED2)
    a=eo((t-.8)/.8);b=eo((t-2.6)/.8)
    h1=520*a;h2=520*191/1156*b
    rr(d,[110,950-h1,320,950],14,fill=PUR);rr(d,[400,950-h2,610,950],14,fill=RED2)
    d.rectangle(sc([80,950,640,958]),fill=DARK)
    txt(d,215,985,'previstos',28,DARK);txt(d,505,985,'saíram',28,DARK)
    if a>.95:txt(d,215,900-h1,'1.156',60,PUR)
    if b>.95:txt(d,505,900-h2,'191',60,RED2)
    pill(d,360,1075,600,60,pop((t-5.0)/.4),YEL,'segundo o GVBus (sindicato das empresas)',24,DARK)
def g3(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'Audiência no TRT','terminou sem acordo',WHITE,YEL)
    for i,(l,c) in enumerate((('Empresas',CREAM),('Rodoviários',YEL))):
        k=pop((t-.5-i*.3)/.45);card(d,[40+i*340,420,340+i*340,640],k,c)
        if k>.6:txt(d,190+i*340,530,l,max(1,int(34*k)),DARK)
    k=pop((t-1.5)/.4);el(d,360,530,60*k,RED2)
    if k>.6:line(d,[(335,505),(385,555)],WHITE,12);line(d,[(385,505),(335,555)],WHITE,12)
    pill(d,360,800,420,90,pop((t-2.1)/.4),RED2,'SEM ACORDO',48,WHITE)
def g4(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(40,10,22));head(d,t,'Presidente do TRT','aciona a Polícia Federal',WHITE,YEL)
    k=pop((t-.5)/.5);cx,cy=360,640;s=k
    poly(d,[(cx-150*s,cy-170*s),(cx+150*s,cy-170*s),(cx+150*s,cy+30*s),(cx,cy+190*s),(cx-150*s,cy+30*s)],YEL)
    poly(d,[(cx-125*s,cy-145*s),(cx+125*s,cy-145*s),(cx+125*s,cy+20*s),(cx,cy+160*s),(cx-125*s,cy+20*s)],DARK)
    if k>.6:txt(d,cx,cy-30,'PF',max(1,int(110*k)),YEL)
    pill(d,360,980,520,70,pop((t-1.8)/.4),CREAM,'manda apurar o caso',32,DARK)
def g5(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL);head(d,t,'Multa ao sindicato','por dia',DARK,RED)
    k=pop((t-.4)/.45);card(d,[60,380,660,590],k,CREAM)
    if k>.6:txt(d,360,435,'antes',28,PUR);txt(d,360,520,'R$ 50 mil',max(1,int(78*k)),DARK)
    if t>1.6:
        g=eo((t-1.6)/.4);poly(d,[(320,640),(400,640),(360,640+60*g)],RED2)
    j=pop((t-2.2)/.5);card(d,[40,730,680,1000],j,RED2)
    if j>.6:
        n=int(100*eo((t-2.4)/1.0))
        txt(d,360,790,'agora',30,WHITE);txt(d,360,890,f'R$ {n} mil' if n<100 else 'R$ 100 mil',max(1,int(100*j)),WHITE)
def g6(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(40,10,22));k=pop(t/.4)
    txt(d,360,470,'Mas por que',max(1,int(88*k)),WHITE);txt(d,360,590,'a categoria',max(1,int(88*k)),WHITE);txt(d,360,710,'parou?',max(1,int(120*k)),YEL)
def g7(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Segundo o sindicato,','a jornada aumentaria',DARK,RED2)
    a=eo((t-.7)/.7);b=eo((t-2.4)/.8)
    rr(d,[80,420,80+560*7/8.4*a,540],30,fill=PUR);rr(d,[80,620,80+560*b,740],30,fill=RED2)
    if a>.9:txt(d,80+560*7/8.4/2,480,'7h por dia',44,WHITE)
    if b>.9:txt(d,360,680,'8h24 por dia',44,WHITE)
    pill(d,360,900,440,110,pop((t-4.6)/.45),YEL,'+ 1h24',72,DARK)
def g8(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);k=pop(t/.4)
    txt(d,360,490,'Trabalhar mais',max(1,int(84*k)),WHITE);txt(d,360,620,'pelo mesmo',max(1,int(84*k)),YEL);txt(d,360,740,'salário',max(1,int(120*k)),YEL)
def g9(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(40,10,22));head(d,t,'A resposta até agora:','',WHITE,YEL)
    for i,l in enumerate(('MULTA','POLÍCIA')):
        pill(d,200+i*320,420,280,100,pop((t-.4-i*.5)/.4),RED2,l,48,WHITE)
    txt(d,360,600,'e não:',44,CREAM) if t>1.6 else None
    for i,l in enumerate(('JORNADA','SALÁRIO')):
        k=pop((t-2.0-i*.5)/.4)
        if k>0:
            rr(d,[60+i*320,680,340+i*320,780],50,fill=None,outline=YEL,width=6);txt(d,200+i*320,730,l,max(1,int(44*k)),YEL)
GR=dict(starts=[0,3.4,12.89,17.13,21.32,26.64,29.03,36.07,38.68,43.23],scenes=[g1,g2,g3,g4,g5,g6,g7,g8,g9,likecard],
  audio='/mnt/user-data/uploads/e62a009f-greve.m4a',dur=45.79,out='out/greve-transcol-dia2.mp4',foot='Fonte: A Gazeta · fatos de 07/12/2026',music='musica_gr.wav')

# ================= IPTU =================
def house(d,x,y,k):
    if k<=0:return
    rr(d,[x-110*k,y-20*k,x+110*k,y+130*k],10,fill=CREAM);poly(d,[(x-130*k,y-20*k),(x+130*k,y-20*k),(x,y-130*k)],RED2);rr(d,[x-25*k,y+50*k,x+25*k,y+130*k],6,fill=DARK)
    rr(d,[x+45*k,y+10*k,x+85*k,y+50*k],4,fill=YEL)
def i1(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(28,12,52));oy=-450*(1-eo(t/.5))
    sign(d,40,150+oy,680,490+oy,t,['DÍVIDA COM A','PREFEITURA?'],68)
    house(d,360,680,eo((t-.6)/.6))
    for i,l in enumerate(('IPTU','ISS')):pill(d,250+i*220,900,190,80,pop((t-1.6-i*.5)/.4),YEL,l,44,DARK)
    pill(d,360,1030,560,70,pop((t-3.4)/.4),CREAM,'Cachoeiro de Itapemirim',32,DARK)
def i2(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL);head(d,t,'Mutirão de negociação','só até sexta',DARK,RED)
    cal(d,360,530,'DEZEMBRO','11','sexta-feira',pop((t-.7)/.5))
    pill(d,360,820,620,80,pop((t-3.0)/.45),DARK,'dívidas que já viraram processo',30,YEL)
    pill(d,360,930,480,70,pop((t-4.6)/.45),PUR,'mutirão da prefeitura',30,WHITE)
def i3(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'Pagando à vista,','desconto de até',WHITE,YEL)
    k=pop((t-.5)/.5);txt(d,360,560,'100%',max(1,int(215*k)),YEL)
    pill(d,360,800,560,80,pop((t-1.8)/.4),CREAM,'nos juros e nas multas',34,DARK)
def i4(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Ou parcele','em até',DARK,RED2)
    k=pop((t-.5)/.5);txt(d,360,520,'48x',max(1,int(260*k)),RED2)
    for q in range(48):
        g=pop((t-.8-q*.02)/.2)
        if g>0:rr(d,[75+(q%12)*50,700+(q//12)*58,75+(q%12)*50+40*g,700+(q//12)*58+40*g],8,fill=PUR if q%2 else RED2)
def i5(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Atendimento','das 12h às 18h',DARK,RED2)
    k=pop((t-.4)/.5);cx,cy,r=360,560,170*k
    el(d,cx,cy,r,DARK);el(d,cx,cy,r*.93,WHITE)
    if k>.8:
        a=eo((t-1.0)/1.6);d.pieslice(sc([cx-r*.93,cy-r*.93,cx+r*.93,cy+r*.93]),-90,-90+180*a,fill=(250,225,140))
        line(d,[(cx,cy),(cx,cy-r*.7)],DARK,10);line(d,[(cx,cy),(cx+r*.5*math.sin(math.pi*a),cy-r*.5*math.cos(math.pi*a))],RED2,10);el(d,cx,cy,10,DARK)
        txt(d,cx,cy-r-30,'12h',34,DARK);txt(d,cx,cy+r+34,'18h',34,DARK)
    pill(d,360,830,600,110,pop((t-3.0)/.45),PUR,'Sede da OAB',48,WHITE)
    pill(d,360,960,640,90,pop((t-4.2)/.45),YEL,'Av. Monte Castelo, ao lado do Fórum',28,DARK)
def i6(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL);head(d,t,'Telefone','',DARK,RED)
    k=pop((t-.2)/.5)
    if k>0:
        rr(d,[300,250,420,410],22,fill=DARK);rr(d,[312,272,408,376],10,fill=CREAM);el(d,360,393,6,CREAM)
    for i,(s,t0) in enumerate((('(28)',.3),('3199',1.6),('1597',3.1))):
        g=pop((t-t0)/.4);pill(d,360,560+i*180,520,130,g,CREAM if i!=0 else PUR,s,84,DARK if i!=0 else WHITE)
def i7(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(40,10,22));head(d,t,'Só tem um problema:','',WHITE,YEL)
    pill(d,360,380,600,90,pop((t-.5)/.45),CREAM,'atendimento à tarde',40,DARK)
    pill(d,360,500,600,90,pop((t-1.4)/.45),CREAM,'em dia útil',40,DARK)
    pill(d,360,680,640,100,pop((t-3.0)/.45),RED2,'justo quando a maioria',36,WHITE)
    pill(d,360,790,640,100,pop((t-3.4)/.45),RED2,'está trabalhando',36,WHITE)
    for i,x in enumerate((130,360,590)):person(d,x,930+(i%2)*20,t,[1,2,3][i],(t-4.2-i*.2)/.45)
IP=dict(starts=[0,6.94,14.25,18.76,22.27,29.14,34.04,40.21],scenes=[i1,i2,i3,i4,i5,i6,i7,likecard],
  audio='/mnt/user-data/uploads/1674a117-iptu.m4a',dur=43.34,out='out/iptu-cachoeiro.mp4',foot='Fonte: Aqui Notícias · mutirão até 11/12',music='musica_ip.wav')

# ================= COLATINA =================
def c1(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(28,12,52));oy=-450*(1-eo(t/.5))
    sign(d,40,140+oy,680,470+oy,t,['CAMINHÃO','SEM MOTORISTA'],70)
    d.rectangle(sc([0,880,W,925]),fill=(45,35,60))
    dtruck(d,-300+(t*170)%1100,740,1.0,PUR,t)
    for i,l in enumerate(('Colatina','Linhares','Aracruz')):pill(d,360,570+i*0,1,1,0,YEL,'',1,DARK)
    for i,l in enumerate(('Colatina','Linhares','Aracruz')):pill(d,130+i*230,1010,210,80,pop((t-.6-i*.5)/.4),YEL,l,32,DARK)
def c2(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Lume Robotics','de Vitória, promete:',DARK,RED2)
    pill(d,360,330,440,56,pop((t-.4)/.4),PUR,'segundo o ES Fala',28,WHITE)
    for i,(big,small,col,t0) in enumerate((('1.000','empregos',RED2,4.2),('R$ 20 mi','investimento inicial',PUR,6.4),('100','caminhões por ano',DARK,8.2))):
        k=pop((t-t0)/.45);card(d,[60,420+i*210,660,600+i*210],k,col)
        if k>.6:txt(d,360,480+i*210,big,max(1,int(76*k)),WHITE);txt(d,360,555+i*210,small,max(1,int(30*k)),CREAM)
def c3(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'Mas calma:','só deve ser apresentado',WHITE,YEL)
    txt(d,360,430,'até o fim de',44,CREAM) if t>.8 else None
    k=pop((t-1.0)/.5);txt(d,360,620,'2027',max(1,int(250*k)),YEL)
    pill(d,360,860,520,80,pop((t-2.8)/.45),CREAM,'promessa, não obra',34,DARK)
def c4(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL);head(d,t,'A empresa prefere','cidade na área da Sudene',DARK,RED)
    k=pop((t-.6)/.5);card(d,[70,380,650,640],k,PUR)
    if k>.6:txt(d,360,470,'SUDENE',max(1,int(96*k)),WHITE);txt(d,360,580,'área de benefício',max(1,int(34*k)),CREAM)
    for i in range(4):
        g=pop((t-2.4-i*.25)/.35)
        if g>0:el(d,150+i*140,830,50*g,DARK);el(d,150+i*140,830,40*g,YEL);txt(d,150+i*140,830,'R$',max(1,int(30*g)),DARK)
    pill(d,360,980,600,80,pop((t-3.8)/.45),DARK,'pode ter benefício fiscal',32,YEL)
def c5(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(40,10,22));head(d,t,'Então fica a pergunta:','',WHITE,YEL)
    dtruck(d,170,420,1.55,PUR,t)
    k=pop((t-1.2)/.5);txt(d,360,830,'?',max(1,int(220*k)),YEL)
    pill(d,360,1000,640,80,pop((t-2.4)/.45),CREAM,'quantos empregos de motorista',32,DARK)
    pill(d,360,1100,640,80,pop((t-3.0)/.45),RED2,'esse caminhão fecha?',36,WHITE)
def c6(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'E quanto incentivo','público vai entrar?',DARK,RED2)
    for i in range(7):
        g=pop((t-.5-i*.3)/.3)
        if g>0:
            y=900-i*70;el(d,360,y,150*g,(200,150,0));rr(d,[360-150*g,y-30*g,360+150*g,y],0,fill=YEL);el(d,360,y-30*g,150*g,(250,208,40))
    pill(d,360,1030,360,80,pop((t-2.6)/.45),DARK,'dinheiro público',34,YEL)
def c7(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);k=pop(t/.4)
    txt(d,360,470,'Emprego prometido',max(1,int(66*k)),YEL);txt(d,360,600,'não é',max(1,int(66*k)),WHITE);txt(d,360,720,'emprego',max(1,int(100*k)),WHITE);txt(d,360,840,'garantido',max(1,int(100*k)),WHITE)
CO=dict(starts=[0,6.10,16.05,21.12,26.77,32.26,36.36,39.44],scenes=[c1,c2,c3,c4,c5,c6,c7,likecard],
  audio='/mnt/user-data/uploads/cac26f9d-caminh_es_el_tricos.m4a',dur=42.0,out='out/caminhoes-colatina.mp4',foot='Fonte: ES Fala · 05/12/2026',music='musica_co.wav')

def build(cfg,check):
    st=cfg['starts'];sc_=cfg['scenes'];DUR=cfg['dur']+EXTRA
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
        sheet=Image.new('RGB',(1800,1280))
        for k,tt in enumerate(check[:10]):sheet.paste(render(int(tt*FPS)).resize((360,640)),((k%5)*360,(k//5)*640))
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
cfg,chk={'gr':(GR,[1.5,7,14,19,24,27.5,33,37,41,45]),'ip':(IP,[3,10,16,20.5,26,32,37,41.5,0.2,0.2]),'co':(CO,[3,10,14,19,24,29,34,38,41,0.2])}[which]
build(cfg,chk if mode=='check' else None)
