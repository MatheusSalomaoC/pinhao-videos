import numpy as np, subprocess, math
from PIL import Image, ImageDraw, ImageFont
W,H,S,FPS,N=720,1280,2,30,210
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
font=lambda s:ImageFont.truetype(F,s*S)
def box(x,y,z,w,h,d,c):
    p=np.array([[x+i*w,y+j*h,z+k*d] for i in(0,1) for j in(0,1) for k in(0,1)],float)
    fs=[((0,1,3,2),(-1,0,0)),((4,6,7,5),(1,0,0)),((0,4,5,1),(0,-1,0)),((2,3,7,6),(0,1,0)),((0,2,6,4),(0,0,-1)),((1,5,7,3),(0,0,1))]
    return [(p[list(i)],np.array(n,float),c) for i,n in fs]
def ease(t):
    t=min(max(t,0),1); return 1-(1-t)**3
RED=(150,18,38);PUR=(90,31,134);YEL=(244,196,0);CREAM=(242,231,208);DARK=(55,14,24)
def world(t):
    g=[box(-6,-.6,-6,12,.6,12,(214,170,60))]
    top=[box(-6,0,.6,12,.04,2,(70,52,66))]
    for i in range(-5,6,2): top.append(box(i,.05,1.55,.8,.01,.1,CREAM))
    o=[]
    # factory
    k=ease((t-.2)/1.2)
    if k>0:
        o+=[box(-4.6,0,-4,3.6,2*k,2.4,RED)]
        for i in range(4): o.append(box(-4.3+i*.8,.7*k,-1.6,.45,.6*k,.05,YEL))
        for i,x in enumerate((-4.2,-3.2)):
            o.append(box(x,2*k,-3.4,.5,(1.6+.4*i)*k,.5,PUR))
    # houses
    for n,(x,z,c) in enumerate([(.6,-4.2,CREAM),(2.6,-3.6,(232,120,80)),(3.8,-1.4,CREAM),(1.2,-2,(180,140,210))]):
        k=ease((t-1-n*.3)/.8)
        if k>0:
            o+=[box(x,0,z,1.2,.9*k,1,c),box(x-.1,.9*k,z-.1,1.4,.25*k,1.2,DARK),box(x+.2,1.15*k,z+.15,.8,.22*k,.7,DARK),box(x+.45,0,z+1,.3,.5*k,.04,PUR)]
    # bus
    bx=-6+8.2*ease((t-1.8)/3)
    if t>1.8:
        o+=[box(bx,.3,1.2,2.2,.9,.8,YEL),box(bx,.55,2.0,2.2,.12,.02,RED)]
        for i in range(4): o+=[box(bx+.2+i*.5,.75,2.0,.35,.32,.02,DARK)]
        for wx in(.25,1.55): o.append(box(bx+wx,.08,1.95,.4,.4,.14,DARK))
    # people
    for i in range(7):
        k=ease((t-3-i*.15)/.5)
        if k>0:
            x=-3.8+i*.95; z=3.6+(i%2)*.7; b=abs(math.sin(t*5+i))*.12
            c=[RED,PUR,DARK][i%3]
            o+=[box(x,b,z,.36,.7*k,.28,c),box(x+.04,.72*k+b,z,.28,.28*k,.28,(166,105,70))]
            if i%2==0: o+=[box(x+.36,.4+b,z+.1,.05,1.1*k,.05,DARK),box(x+.41,1.15*k+b,z+.1,.6,.4*k,.04,RED)]
    return g,top,o
def render(f):
    t=f/FPS
    grad=np.linspace(0,1,H*S)[:,None]
    bg=(np.array((52,12,40))*(1-grad)+np.array((125,22,52))*grad).astype(np.uint8)
    im=Image.fromarray(np.repeat(bg[:,None,:],W*S,1)); d=ImageDraw.Draw(im)
    a=math.radians(-28+40*t/7); dist=27-5*ease(t/7)
    cam=np.array([dist*math.sin(a)*.82,dist*.55,dist*math.cos(a)*.82])
    fw=np.array([0,.4,0])-cam; fw/=np.linalg.norm(fw)
    rt=np.cross(fw,[0,1,0]); rt/=np.linalg.norm(rt); up=np.cross(rt,fw)
    L=np.array([.35,.85,.5]); L/=np.linalg.norm(L)
    for group in world(t):
        faces=[q for b in group for q in b if np.dot(q[1],cam-q[0].mean(0))>0]
        faces.sort(key=lambda q:-np.linalg.norm(q[0].mean(0)-cam))
        for p,n,c in faces:
            r=p-cam; z=r@fw
            xy=np.stack([W/2+1350*(r@rt)/z, H*.63-1350*(r@up)/z],1)*S
            s=.55+.5*max(0,n@L)
            d.polygon([tuple(v) for v in xy],fill=tuple(min(255,int(v*s)) for v in c))
    def text(y,s,size,col): d.text((W*S/2,y*S),s,font=font(size),fill=col,anchor='mm')
    d.rounded_rectangle([180*S,60*S,540*S,130*S],20*S,fill=(40,8,30),outline=YEL,width=2*S)
    text(95,'PINHÃO VERMELHO',26,YEL)
    a1,a2=('A notícia da sua cidade,','sem enrolação.') if t<3.5 else ('Quem trabalha','precisa saber.')
    text(215,a1,44,(255,255,255)); text(278,a2,44,YEL)
    text(1235,'Teste de animação • Conteúdo gerado com IA',20,CREAM)
    return im.resize((W,H),Image.LANCZOS)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','out/teste-animacao-3d.mp4'],stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(render(f).tobytes())
p.stdin.close(); assert p.wait()==0
