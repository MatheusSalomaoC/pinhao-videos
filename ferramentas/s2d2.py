import math, subprocess
from PIL import Image, ImageDraw, ImageFont
S=2;W,H,FPS,DUR=720,1280,30,7.75
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
RED=(147,15,38);RED2=(178,19,44);PUR=(90,31,134);LIL=(181,139,222);YEL=(244,196,0);CREAM=(242,231,208);DARK=(55,10,24);WHITE=(255,255,255)
logo=Image.open('out/pinhao-vermelho-perfil.png').convert('RGB')
def cl(t):return min(max(t,0),1)
def pop(t):
    t=cl(t);c=1.7;return 1+(c+1)*(t-1)**3+c*(t-1)**2
def eo(t):return 1-(1-cl(t))**3
def sc(v):return [x*S for x in v]
def rr(d,box,r,**k):
    if box[2]-box[0]>2 and box[3]-box[1]>2:
        if 'width' in k:k['width']*=S
        d.rounded_rectangle(sc(box),min(r,(box[2]-box[0])/2,(box[3]-box[1])/2)*S,**k)
def el(d,x,y,r,c):
    if r>0:d.ellipse(sc([x-r,y-r,x+r,y+r]),fill=c)
def poly(d,p,c):d.polygon([(x*S,y*S) for x,y in p],fill=c)
def line(d,p,c,w):d.line([(x*S,y*S) for x,y in p],fill=c,width=w*S,joint='curve')
def txt(d,x,y,s,size,c):d.text((x*S,y*S),s,font=ImageFont.truetype(F,size*S),fill=c,anchor='mm')
def title(d,t,t0,a,b,ca,cb):
    for i,(s,c) in enumerate(((a,ca),(b,cb))):
        k=eo((t-t0-i*.35)/.35)
        if k>0:txt(d,360,230+i*78+40*(1-k),s,52,c)
def skyline(d,t,base):
    for i,(x,w,h,c) in enumerate([(30,120,250,RED),(165,100,360,PUR),(280,150,210,DARK),(445,95,310,RED2),(555,135,230,PUR)]):
        k=pop((t-.05-i*.09)/.5); top=base-h*k
        rr(d,[x,top,x+w,base+20],12,fill=c)
        for r in range(int((h*k-40)//52)):
            for q in range((w-20)//38):
                rr(d,[x+18+q*38,top+24+r*52,x+38+q*38,top+50+r*52],4,fill=YEL if (r+q+i+int(t*3))%4 else CREAM)
def person(d,x,y,t,i,k):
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
        d.rectangle(sc([x-3,y+8,x+3,y+112]),fill=(170,190,200));d.rectangle(sc([x+8,y+30,x+30,y+54]),fill=WHITE,outline=(30,130,90),width=2*S)
        d.rectangle(sc([x+17,y+33,x+21,y+51]),fill=(30,130,90));d.rectangle(sc([x+10,y+40,x+28,y+44]),fill=(30,130,90))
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
def s1(d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL)
    el(d,590,520,70*pop(t/.5),CREAM)
    skyline(d,t,960); d.rectangle(sc([0,960,W,H]),fill=CREAM)
    k=pop((t-.6)/.45)
    if k>0:
        y=520+math.sin(t*5)*10;r=62*k
        poly(d,[(360-r*.85,y+r*.5),(360+r*.85,y+r*.5),(360,y+r*1.9)],RED2);el(d,360,y,r,RED2);el(d,360,y,r*.4,WHITE)
    title(d,t,0,'A notícia da','sua cidade,',DARK,RED)
def s2(d,t):
    d.rectangle(sc([0,0,W,H]),fill=PUR)
    u=t-1.65; sq=eo((u-.45)/.4)
    x0,y0,x1,y1=130+10*sq,470+130*sq,590-10*sq,1070-170*sq
    rr(d,[x0+14,y0+18,x1+14,y1+18],34,fill=DARK);rr(d,[x0,y0,x1,y1],34,fill=CREAM)
    if sq<.6:
        for i in range(13):rr(d,[170,515+i*40,550-(i%3)*60,531+i*40],8,fill=(160,140,150))
    else:
        for i,w in enumerate((340,280,200)):
            g=eo((u-.75-i*.12)/.25);rr(d,[190,660+i*60,190+w*g,690+i*60],15,fill=[RED2,PUR,DARK][i])
        k=pop((u-.9)/.4);el(d,560,610,70*k,YEL)
        if k>.5:line(d,[(528,610),(552,636),(595,584)],DARK,15)
    title(d,t,1.65,'sem','enrolação.',WHITE,YEL)
def s3(d,t):
    d.rectangle(sc([0,0,W,H]),fill=CREAM)
    el(d,360,700,300*pop((t-3.4)/.5),YEL)
    d.rectangle(sc([0,990,W,H]),fill=RED)
    for i,x in enumerate((90,250,420,570)):
        person(d,x,820+(i%2)*45,t,i,(t-3.45-i*.12)/.45)
    title(d,t,3.5,'Quem trabalha','precisa saber.',DARK,RED2)
def s4(im,d,t):
    d.rectangle(sc([0,0,W,H]),fill=YEL)
    for i in range(16):
        a=i*math.tau/16+t*.25
        poly(d,[(360,560),(360+1200*math.cos(a),560+1200*math.sin(a)),(360+1200*math.cos(a+.18),560+1200*math.sin(a+.18))],(250,208,40))
    k=pop((t-5.75)/.5); n=int(520*k)
    if n>10:
        m=Image.new('L',(n*S,n*S),0);ImageDraw.Draw(m).ellipse([0,0,n*S-1,n*S-1],fill=255)
        el(d,360,560,n/2+16,PUR)
        im.paste(logo.resize((n*S,n*S)),((360-n//2)*S,(560-n//2)*S),m)
    g=eo((t-5.95)/.4)
    if g>0:
        txt(d,360,930+50*(1-g),'Pinhão',90,RED);txt(d,360,1030+50*(1-g),'Vermelho',90,RED)
    if t>6.9:
        rr(d,[170,1115,550,1180],32,fill=PUR);txt(d,360,1147,'@pinhaovermelho',30,WHITE)
def render(f):
    t=f/FPS; im=Image.new('RGB',(W*S,H*S));d=ImageDraw.Draw(im)
    cuts=[1.65,3.4,5.7]; n=sum(t>=c for c in cuts)
    if n==3:s4(im,d,t)
    else:[s1,s2,s3][n](d,t)
    for c,col in zip(cuts,(RED,DARK,PUR)):
        u=(t-c)/.18
        if -1<u<1:
            x=u*W*1.1;d.rectangle(sc([x-20,0,x+W+20,H]) if u<0 else sc([x,0,x+W,H]),fill=col)
    rr(d,[205,1222,515,1262],20,fill=DARK);txt(d,360,1242,'Conteúdo gerado com IA',20,CREAM)
    return im.resize((W,H),Image.LANCZOS)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-i','/mnt/user-data/uploads/db37554e-Video_Project.m4a','-i','musica.wav','-filter_complex','[1:a]loudnorm=I=-16:TP=-1.5,aresample=48000[v];[2:a]volume=0.10[m];[v][m]amix=inputs=2:duration=longest:normalize=0[a]','-map','0:v','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-c:a','aac','-ar','48000','-b:a','160k','-shortest','out/pinhao-teste-2d-v2.mp4'],stdin=subprocess.PIPE)
for f in range(int(DUR*FPS)):p.stdin.write(render(f).tobytes())
p.stdin.close();assert p.wait()==0
Image.new('RGB',(1,1))
sheet=Image.new('RGB',(1440,1280))
for i,t in enumerate((1.3,2.9,5.0,7.4)):sheet.paste(render(int(t*30)).resize((360,640)),(i*360,0))
for i,t in enumerate((.3,2.0,3.6,6.1)):sheet.paste(render(int(t*30)).resize((360,640)),(i*360,640))
sheet.save('check3.jpg')
