import math, subprocess, wave, random, numpy as np
from PIL import Image, ImageDraw, ImageFont
base=open('s2d2.py').read()
exec(base[:base.index('def person')])   # cores e funções de desenho
A='/mnt/user-data/uploads/2de592de-Video_Project_2.m4a';DUR=30.3
sr=48000;m=np.zeros(int(sr*DUR))
def note(f,t0,dur,vol):
    i=int(t0*sr);n=min(int(dur*sr),len(m)-i)
    if n<=0:return
    t=np.arange(n)/sr;m[i:i+n]+=vol*np.minimum(t/.01,1)*np.exp(-3*t/dur)*(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))
ch=[(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)]
for b in range(16):
    c=ch[b%4];note(c[0]/2,b*1.94,1.9,.35)
    for k,i in enumerate((0,1,2,1,0,2,1,2)):note(c[i]*2,b*1.94+k*.2425,.5,.18)
m*=np.clip((DUR-np.arange(len(m))/sr)/1.5,0,1)
with wave.open('musica2.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m/np.abs(m).max()*26000).astype(np.int16).tobytes())
random.seed(4);stars=[(random.randrange(720),random.randrange(1280),random.choice((2,3,4)),random.random()*6) for _ in range(90)]
def night(d,t,c=(28,12,52)):
    d.rectangle(sc([0,0,W,H]),fill=c)
    for x,y,r,p in stars:el(d,x,(y+t*8)%1280,r*(.7+.3*math.sin(t*2+p)),CREAM)
def two(d,t,t0,a,b,ca,cb,size=50):
    for i,(s,c) in enumerate(((a,ca),(b,cb))):
        k=eo((t-t0-i*.3)/.35)
        if k>0:txt(d,360,180+i*74+30*(1-k),s,size,c)
def c1(d,t):
    night(d,t);two(d,t,.1,'Um tropeço de Star Wars','vai ter continuação',WHITE,YEL,45)
    off=eo((t-3.7)/.6)
    scr=tuple(int(a+(b-a)*off) for a,b in zip(CREAM,(45,30,60)))
    rr(d,[90,470,630,790],20,fill=PUR);rr(d,[110,490,610,770],10,fill=scr)
    if off<.5:poly(d,[(320,575),(320,685),(420,630)],RED2)
    for r in range(3):
        for i in range(6):rr(d,[70+i*100+(r%2)*20,870+r*85,140+i*100+(r%2)*20,940+r*85],22,fill=RED if r%2 else RED2)
    k=pop((t-3.8)/.4)
    if k>0:rr(d,[360-250*k,590-45*k,360+250*k,590+45*k],20,fill=YEL);txt(d,360,590,'NÃO NO CINEMA',max(1,int(42*k)),DARK)
def c2(d,t):
    u=t-5.15;night(d,t);two(d,t,5.2,'Filme do jovem Han Solo','lançado em 2018',WHITE,YEL,44)
    v=int(393*eo((u-1.4)/3))
    rr(d,[90,520,630,780],36,fill=CREAM);txt(d,360,580,'bilheteria mundial',32,PUR);txt(d,360,680,f'US$ {v} mi',90,RED)
    txt(d,360,740,'valor aproximado',24,DARK)
    for i in range(int(v/393*24)):
        x=150+(i%6)*84;y=1100-(i//6)*52
        el(d,x,y,30,(200,150,0));el(d,x,y-6,30,YEL);txt(d,x,y-6,'$',30,DARK)
def c3(d,t):
    u=t-11;d.rectangle(sc([0,0,W,H]),fill=CREAM);two(d,t,11.05,'Parece muito,','mas ficou para trás',DARK,RED2)
    for i,(h,c) in enumerate(((250,RED2),(480,PUR),(560,PUR),(430,PUR))):
        g=eo((u-.2-i*.25)/.7);x=95+i*145
        rr(d,[x,960-h*g,x+105,970],16,fill=c)
    txt(d,147,1000,'Solo',28,RED);txt(d,437,1000,'outros filmes recentes',28,PUR)
    txt(d,360,1060,'Ilustração fora de escala',22,DARK)
    if u>1.6:
        rr(d,[60,1095,660,1195],22,fill=YEL);txt(d,360,1127,'Exceção: O Mandaloriano e Grogu',27,DARK);txt(d,360,1167,'(US$ 346 mi) arrecadou menos',27,DARK)
def c4(d,t):
    u=t-15;d.rectangle(sc([0,0,W,H]),fill=PUR);two(d,t,15.05,'Agora a história','segue em quadrinhos',WHITE,YEL)
    k=pop((u-.2)/.5);w=190*k
    if k>.05:
        rr(d,[360-w+14,414,360+w+14,914],14,fill=DARK);rr(d,[360-w,400,360+w,900],14,fill=CREAM)
        for j,(a,b,e,f,c) in enumerate(((-.9,425,.9,600,RED2),(-.9,615,-.05,870,YEL),(.05,615,.9,735,(60,110,170)),(.05,750,.9,870,RED))):
            if u>.5+j*.25:rr(d,[360+a*w,b,360+e*w,f],8,fill=c)
    g=eo((u-2)/.4)
    if g>0:
        y=960+60*(1-g);rr(d,[110,y,610,y+190],26,fill=CREAM);rr(d,[110,y,610,y+55],26,fill=RED2)
        txt(d,360,y+28,'PREVISÃO',28,WHITE);txt(d,360,y+100,'Outono de 2027',46,DARK);txt(d,360,y+155,'no norte (primavera no Brasil)',26,PUR)
def c5(d,t):
    u=t-20.15;night(d,t,(55,10,24));two(d,t,20.2,'Dívida com um','sindicato do crime',WHITE,YEL)
    for i,n in enumerate(('Han','Lando','Chewbacca')):
        k=pop((u-.2-i*.3)/.4)
        if k>0:rr(d,[360-210*k,430+i*130-48*k,360+210*k,430+i*130+48*k],30,fill=[RED2,PUR,(60,110,170)][i]);txt(d,360,430+i*130,n,max(1,int(46*k)),WHITE)
    for i,(x,r) in enumerate(((200,85),(370,120),(540,90))):
        k=pop((u-1.2-i*.2)/.4)
        if k>0:
            y=1060-r*k+math.sin(t*4+i)*6;R=r*k
            poly(d,[(x-R*.45,y-R*1.35),(x+R*.45,y-R*1.35),(x+R*.2,y-R*.8),(x-R*.2,y-R*.8)],(176,130,70))
            el(d,x,y,R,(196,150,85));txt(d,x,y,'$',max(1,int(R*.9)),DARK)
def c6(d,t):
    u=t-23.9;d.rectangle(sc([0,0,W,H]),fill=YEL);two(d,t,23.95,'Queria ver','nas telas?',DARK,RED)
    k=pop((u-.3)/.5)
    if k>0:
        rr(d,[360-210*k,600-120*k,360+210*k,600+120*k],60,fill=PUR)
        poly(d,[(260,690),(250,600+190*k),(350,700)],PUR)
        for i in range(3):el(d,270+i*90,600-abs(math.sin(t*5-i*.7))*30,24*k,CREAM)
    if t>27.2:
        txt(d,360,880,'Conta pra gente!',52,RED);txt(d,360,970,'Pinhão Vermelho',58,DARK)
        rr(d,[170,1030,550,1095],32,fill=PUR);txt(d,360,1062,'@pinhaovermelho',30,WHITE)
cuts=[5.15,11.0,15.0,20.15,23.9];sc_=[c1,c2,c3,c4,c5,c6]
def render(f):
    t=f/FPS;im=Image.new('RGB',(W*S,H*S));d=ImageDraw.Draw(im)
    sc_[sum(t>=c for c in cuts)](d,t)
    for c in cuts:
        u=(t-c)/.18
        if -1<u<1:
            x=u*W*1.1;d.rectangle(sc([x-20,0,x+W+20,H]) if u<0 else sc([x,0,x+W,H]),fill=RED)
    rr(d,[120,1210,600,1268],20,fill=DARK);txt(d,360,1227,'Fonte: AdoroCinema, 4/12/2026',19,CREAM);txt(d,360,1251,'Conteúdo gerado com IA',19,CREAM)
    return im.resize((W,H),Image.LANCZOS)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-i',A,'-i','musica2.wav','-filter_complex','[1:a]loudnorm=I=-16:TP=-1.5,aresample=48000,apad[v];[2:a]volume=0.10[m];[v][m]amix=inputs=2:duration=shortest:normalize=0[a]','-map','0:v','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-c:a','aac','-b:a','160k','-t',str(DUR),'out/noticia-han-solo-teste.mp4'],stdin=subprocess.PIPE)
for f in range(int(DUR*FPS)):p.stdin.write(render(f).tobytes())
p.stdin.close();assert p.wait()==0
sheet=Image.new('RGB',(1080,1280))
for i,t in enumerate((4.6,10.2,14.2,19.2,22.8,29)):sheet.paste(render(int(t*30)).resize((360,640)),((i%3)*360,(i//3)*640))
sheet.save('check4.jpg')
