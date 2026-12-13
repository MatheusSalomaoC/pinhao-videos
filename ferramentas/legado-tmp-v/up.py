import wave, numpy as np
src=open('s2d.py').read()
# música original sintetizada
sr=48000;D=7.75;m=np.zeros(int(sr*D))
def note(f,t0,dur,vol):
    i=int(t0*sr);n=min(int(dur*sr),len(m)-i)
    if n<=0:return
    t=np.arange(n)/sr;env=np.minimum(t/.01,1)*np.exp(-3*t/dur)
    m[i:i+n]+=vol*env*(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))
chords=[(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)]
for b,c in enumerate(chords):
    t0=b*1.94;note(c[0]/2,t0,1.9,.35)
    for k,i in enumerate((0,1,2,1,0,2,1,2)):note(c[i]*2,t0+k*.2425,.5,.18)
m*=np.minimum(1,(D-np.arange(len(m))/sr)/.8)
m=(m/np.abs(m).max()*.8*32767).astype(np.int16)
with wave.open('musica.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(m.tobytes())
# personagens com profissões e expressões
start=src.index('def person');end=src.index('def s1')
new='''def person(d,x,y,t,i,k):
    if k<=0:return
    y+=500*(1-eo(k)); b=abs(math.sin(t*5+i*1.3))*8; y-=b
    skin=[(141,85,54),(198,134,98),(98,60,42),(224,172,132)][i]; shirt=[(232,120,30),WHITE,(40,70,120),PUR][i]
    for dx in(-24,6):
        rr(d,[x+dx,y+95,x+dx+18,y+172+b],8,fill=DARK);rr(d,[x+dx-4,y+160+b,x+dx+22,y+178+b],8,fill=(30,20,20))
    rr(d,[x-42,y,x+42,y+118],28,fill=shirt)
    for s in(-1,1):
        if not(s==1 and i in(0,3)):
            line(d,[(x+s*34,y+25),(x+s*54,y+78)],shirt,20);el(d,x+s*54,y+84,11,skin)
    if i==0:
        for yy in(45,75):d.rectangle(sc([x-42,y+yy,x+42,y+yy+10]),fill=(235,240,150))
    if i==1:
        d.rectangle(sc([x-3,y+8,x+3,y+112]),fill=(170,190,200));d.rectangle(sc([x+8,y+30,x+30,y+54]),fill=WHITE,outline=RED2,width=2*S)
        d.rectangle(sc([x+17,y+33,x+21,y+51]),fill=RED2);d.rectangle(sc([x+10,y+40,x+28,y+44]),fill=RED2)
    if i==2:
        rr(d,[x-26,y+45,x+26,y+118],8,fill=(90,130,180))
        for s in(-1,1):line(d,[(x+s*22,y+50),(x+s*28,y+6)],(90,130,180),9);el(d,x+s*20,y+55,5,YEL)
    if i in(0,3):
        line(d,[(x+30,y+30),(x+62,y-5)],shirt,20);el(d,x+62,y-8,12,skin)
        line(d,[(x+62,y+12),(x+62,y-150)],DARK,8);w=math.sin(t*5+i)*8
        poly(d,[(x+64,y-150),(x+150,y-138+w),(x+142,y-82+w),(x+64,y-90)],RED2)
    if i==3:  # livro
        rr(d,[x-62,y+62,x-30,y+106],4,fill=YEL);d.rectangle(sc([x-48,y+62,x-45,y+106]),fill=RED)
    if i in(1,3):el(d,x,y-44,43,DARK)
    el(d,x,y-36,36,skin)
    d.pieslice(sc([x-38,y-76,x+38,y-12]),185,355,fill=DARK)
    if i==0:d.pieslice(sc([x-41,y-86,x+41,y-14]),180,360,fill=YEL);rr(d,[x-48,y-54,x+48,y-44],5,fill=YEL)
    if i==2:d.pieslice(sc([x-39,y-82,x+39,y-18]),180,360,fill=RED);rr(d,[x-5,y-55,x+52,y-45],5,fill=RED)
    blink=(t*1.0+i*.37)%2.2<.12
    for s in(-1,1):
        ex=x+s*13
        if blink:line(d,[(ex-6,y-34),(ex+6,y-34)],DARK,3)
        else:el(d,ex,y-34,5,DARK);el(d,ex+2,y-36,2,WHITE)
        line(d,[(ex-8,y-46-s*(i==2)*3),(ex+8,y-46+s*(i==2)*3)],DARK,3)
        if i==3:d.ellipse(sc([ex-11,y-45,ex+11,y-23]),outline=DARK,width=3*S)
    if i==2:d.arc(sc([x-12,y-18,x+12,y-4]),200,340,fill=DARK,width=3*S)
    elif i==0:d.chord(sc([x-13,y-30,x+13,y-8]),20,160,fill=DARK)
    else:d.arc(sc([x-13,y-34,x+13,y-12]),20,160,fill=DARK,width=3*S)
'''
src=src[:start]+new+src[end:]
src=src.replace("'-af','loudnorm=I=-16:TP=-1.5'","'-i','musica.wav','-filter_complex','[1:a]loudnorm=I=-16:TP=-1.5,aresample=48000[v];[2:a]volume=0.10[m];[v][m]amix=inputs=2:duration=longest:normalize=0[a]','-map','0:v','-map','[a]'")
src=src.replace('out/pinhao-teste-2d.mp4','out/pinhao-teste-2d-v2.mp4').replace("check2.jpg","check3.jpg")
open('s2d2.py','w').write(src)
