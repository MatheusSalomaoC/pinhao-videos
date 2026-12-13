import math, subprocess, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
base=open('s2d2.py').read()
exec(base[:base.index('def person')])
FPS=24
N=["Os rodoviários do Transcol, na Grande Vitória, entram em greve à zero hora e um minuto desta segunda, dia sete. A greve foi aprovada por unanimidade em duas assembleias.",
"A Justiça mandou manter setenta por cento da frota nos horários de pico e sessenta por cento nos demais, com multa de cinquenta mil reais se descumprir.",
"O centro do impasse é a escala cinco por dois. As empresas querem manter quarenta e duas horas semanais, em jornadas de oito horas e vinte e quatro minutos, sem reduzir salário. A categoria quer sete horas por dia: trinta e cinco por semana.",
"O sindicato patronal diz que trinta e cinco horas é inviável, mas está aberto ao diálogo. A nova jornada começaria em dezesseis de dezembro.",
"No salário, as empresas ofereceram um por cento. O sindicato pede reposição acima da inflação, e teme mudanças no plano de saúde e no auxílio-alimentação.",
"A semana foi tensa. Teve paralisação sem aviso, duzentos e quarenta e nove ônibus retidos nas garagens, e na quinta o motorista Marcos Venício de Castro Macedo, de cinquenta e seis anos, morreu de infarto ao volante, na linha seiscentos e onze.",
"Na sexta, quatro ônibus foram atacados em São Torquato, em Vila Velha. O sindicato repudiou e alertou para a violência diária contra motoristas e cobradores.",
"Por que importa: a proposta das empresas acrescenta uma hora e vinte e quatro minutos a cada jornada. Quem pega o ônibus lotado é da mesma classe de quem dirige. E a ordem judicial limita a força da greve."]
open('narracao_greve.txt','w').write(' '.join(N))
starts=[0,11.17,16.95,34.5,43.25,53.49,68.08,78.56];DUR=94.8
durs=[b-a for a,b in zip(starts,starts[1:]+[DUR])]
def head(d,t,a,b,ca,cb):
    for i,(s,c) in enumerate(((a,ca),(b,cb))):
        k=eo((t-i*.3)/.35)
        if k>0:txt(d,360,170+i*70+30*(1-k),s,46,c)
def bus(d,x,y,c=YEL,s=1,burn=False):
    rr(d,[x,y,x+300*s,y+130*s],22*s,fill=c)
    for i in range(4):rr(d,[x+20*s+i*68*s,y+20*s,x+75*s+i*68*s,y+65*s],6*s,fill=DARK)
    for wx in(55,225):el(d,x+wx*s,y+135*s,28*s,DARK);el(d,x+wx*s,y+135*s,11*s,CREAM)
    if burn:
        for i in range(5):poly(d,[(x+40*s+i*55*s,y),(x+60*s+i*55*s,y-70*s-20*s*math.sin(i+t_g*8)),(x+80*s+i*55*s,y)],RED2)
t_g=0
def sc1(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(28,12,52));head(d,t,'Greve no Transcol','começa às 0h01',WHITE,YEL)
    el(d,360,640,200,CREAM);el(d,360,640,185,DARK)
    txt(d,360,640,'00:01',100,YEL);txt(d,360,730,'segunda, 7/12',34,CREAM)
    bus(d,60+(t*12)%40,960,RED2);rr(d,[140,1140,580,1190],24,fill=PUR);txt(d,360,1165,'aprovada por unanimidade',26,WHITE)
def sc2(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Justiça manda manter','parte da frota',DARK,RED2)
    for i,(p,l) in enumerate(((70,'horários de pico'),(60,'demais horários'))):
        y=420+i*270;g=eo((t-.4-i*.5)/.8)
        txt(d,360,y,l,34,PUR);rr(d,[80,y+35,640,y+125],30,fill=(220,205,180));rr(d,[80,y+35,80+560*p/100*g,y+125],30,fill=[RED2,PUR][i]);txt(d,360,y+80,f'{int(p*g)}%',54,WHITE)
    if t>2:k=pop((t-2)/.4);rr(d,[360-250*k,1000-60*k,360+250*k,1000+60*k],24,fill=YEL);txt(d,360,1000,'Multa: R$ 50 mil',max(1,int(44*k)),DARK)
def sc3(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'O impasse:','a escala 5x2',WHITE,YEL)
    for i,(nm,h,c,col) in enumerate((('Empresas','8h24',RED2,'42h por semana'),('Categoria','7h',YEL,'35h por semana'))):
        x=80+i*290;k=eo((t-[6,13.4][i])/.6)
        txt(d,x+130,400,nm,38,WHITE)
        for j in range(5):
            hh=(8.4 if i==0 else 7)*45*k;rr(d,[x+j*52,880-hh,x+j*52+44,880],10,fill=c)
        txt(d,x+130,940,h+' por dia',34,WHITE);txt(d,x+130,990,col,28,CREAM)
    txt(d,360,1100,'dois dias de folga em ambas',26,CREAM)
def sc4(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL);head(d,t,'Patronal: 35h é inviável,','mas aberto ao diálogo',DARK,RED)
    k=pop((t-5)/.5);rr(d,[110,400,610,400+400*k],26,fill=CREAM);rr(d,[110,400,610,490],26,fill=RED2)
    txt(d,360,445,'DEZEMBRO',36,WHITE)
    if k>.8:txt(d,360,620,'16',200,DARK);txt(d,360,740,'nova jornada começaria',30,PUR)
def sc5(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM);head(d,t,'Reajuste oferecido','pelas empresas',DARK,RED2)
    k=pop((t-.4)/.5);txt(d,360,560,'1%',max(1,int(260*k)),RED2)
    for i,(l,c) in enumerate((('Sindicato pede: acima da inflação',PUR),('Medo: plano de saúde',DARK),('Medo: auxílio-alimentação',DARK))):
        g=eo((t-[4,6.5,8.5][i])/.4)
        if g>0:rr(d,[70,800+i*120,70+580*g,890+i*120],26,fill=c);txt(d,360,845+i*120,l,28 if g>.9 else 1,WHITE)
def sc6(d,t):
    d.rectangle(sc([0,0,W,H]),fill=(40,10,22));head(d,t,'Uma semana tensa','',WHITE,YEL)
    ev=[('30/11','paralisação sem aviso'),('2/12','249 ônibus retidos'),('3/12','morre o motorista')]
    for i,(a,b) in enumerate(ev):
        g=eo((t-[2,5.5,9][i])/.4)
        if g>0:rr(d,[60,300+i*150,660,420+i*150],26,fill=CREAM if i<2 else DARK,outline=YEL if i==2 else None,width=3);txt(d,170,360+i*150,a,40,RED2 if i<2 else YEL);txt(d,440,360+i*150,b,28,DARK if i<2 else WHITE)
    if t>10:
        g=eo((t-7)/.6);txt(d,360,860,'Marcos Venício de Castro Macedo',34,WHITE);txt(d,360,910,'56 anos, linha 611',28,CREAM)
        el(d,360,1040,22,CREAM) if False else None
        rr(d,[340,1010,380,1120],6,fill=CREAM);poly(d,[(360,960+6*math.sin(t*6)),(344,1010),(376,1010)],YEL)
def sc7(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR);head(d,t,'4 ônibus atacados','em São Torquato',WHITE,YEL)
    txt(d,360,330,'Vila Velha',30,CREAM)
    for i in range(4):
        k=eo((t-.4-i*1.2)/.4)
        if k>0:bus(d,60+(i%2)*330,480+(i//2)*260,[YEL,YEL,(120,110,140),YEL][i],.8)
    rr(d,[100,1060,620,1170],26,fill=CREAM);txt(d,360,1095,'Sindicato repudiou os ataques',28,DARK);txt(d,360,1138,'e alertou sobre a violência',26,PUR)
def sc8(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL);head(d,t,'Por que importa','',DARK,RED)
    k=pop((t-.5)/.5);txt(d,360,520,'+1h24',max(1,int(190*k)),RED2);txt(d,360,640,'em cada jornada',40,DARK)
    for i,(l,c) in enumerate((('Quem pega o ônibus lotado',PUR),('é da mesma classe de quem dirige',PUR),('A ordem judicial limita a greve',DARK))):
        g=eo((t-[6.1,7.3,10][i])/.4)
        if g>0:rr(d,[50,740+i*100,50+620*g,820+i*100],26,fill=c);txt(d,360,780+i*100,l,26 if g>.9 else 1,WHITE)
    if t>durs[-1]-3:
        txt(d,360,1090,'Pinhão Vermelho',58,DARK);rr(d,[170,1130,550,1190],30,fill=PUR);txt(d,360,1160,'@pinhaovermelho',28,WHITE)
scs=[sc1,sc2,sc3,sc4,sc5,sc6,sc7,sc8]
def render(f):
    global t_g
    t=f/FPS;i=max(j for j in range(8) if t>=starts[j]);t_g=t
    im=Image.new('RGB',(W*S,H*S));d=ImageDraw.Draw(im);scs[i](d,t-starts[i])
    for c in starts[1:]:
        u=(t-c)/.18
        if -1<u<1:
            x=u*W*1.1;d.rectangle(sc([x-20,0,x+W+20,H]) if u<0 else sc([x,0,x+W,H]),fill=RED)
    rr(d,[90,1212,630,1268],20,fill=DARK);txt(d,360,1229,'Fonte: reportagens (resumo Pinhão Vermelho) · 06/12/2026',17,CREAM);txt(d,360,1252,'Conteúdo gerado com IA',17,CREAM)
    return im.resize((W,H),Image.LANCZOS)
sr=48000;m=np.zeros(int(sr*DUR))
ch=[(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(164.8,196,246.9)]
for b in range(int(DUR/1.94)+1):
    c=ch[b%4]
    for k,idx in enumerate((0,1,2,1,0,2,1,2)):
        for fr,v,dd in ((c[idx]*2,.18,.5),(c[0]/2,.35 if k==0 else 0,1.9)):
            i0=int((b*1.94+k*.2425)*sr);n=min(int(dd*sr),len(m)-i0)
            if n>0 and v:tt=np.arange(n)/sr;m[i0:i0+n]+=v*np.minimum(tt/.01,1)*np.exp(-3*tt/dd)*(np.sin(2*np.pi*fr*tt)+.25*np.sin(4*np.pi*fr*tt))
m*=np.clip((DUR-np.arange(len(m))/sr)/1.5,0,1)
with wave.open('musica3.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m/np.abs(m).max()*20000).astype(np.int16).tobytes())
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(FPS),'-i','-','-i','musica3.wav','-i','/mnt/user-data/uploads/fbdd77bb-Video_Project1.m4a','-filter_complex','[2:a]loudnorm=I=-16:TP=-1.5,aresample=48000,apad[v];[1:a]volume=0.10[m];[v][m]amix=inputs=2:duration=shortest:normalize=0[a]','-map','0:v','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-c:a','aac','-b:a','128k','-t',str(DUR),'out/greve-transcol-narrado.mp4'],stdin=subprocess.PIPE)
for f in range(int(DUR*FPS)):p.stdin.write(render(f).tobytes())
p.stdin.close();assert p.wait()==0
sheet=Image.new('RGB',(1440,1280))
for i in range(8):sheet.paste(render(int((starts[i]+min(durs[i]-.3,9.5 if i==5 else 3.2))*FPS)).resize((360,640)),((i%4)*360,(i//4)*640))
sheet.save('check6.jpg');print(DUR,[round(x,1) for x in durs])
