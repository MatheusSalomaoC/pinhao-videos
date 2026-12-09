import sys, json, base64, time, numpy as np, onnxruntime as ort, wave
D="/tmp/c/sherpa-onnx-whisper-small/"
so=ort.SessionOptions(); so.intra_op_num_threads=2
enc=ort.InferenceSession(D+"small-encoder.int8.onnx",so,providers=["CPUExecutionProvider"])
dec=ort.InferenceSession(D+"small-decoder.int8.onnx",so,providers=["CPUExecutionProvider"])
meta=enc.get_modelmeta().custom_metadata_map
codes=meta['all_language_codes'].split(','); toks=[int(x) for x in meta['all_language_tokens'].split(',')]
PT=toks[codes.index('pt')]; SOT=50258; TR=50359; EOT=50257; TS0=50364
vocab=[base64.b64decode(l.split()[0]) for l in open(D+"small-tokens.txt")]
nonsp=set(int(x) for x in meta['non_speech_tokens'].split(',') if x)
def mel_filters(sr=16000,n_fft=400,n_mels=80):
    def h2m(f):
        f=np.asarray(f,float); m=f/(200/3); lg=np.log(6.4)/27
        return np.where(f>=1000,15+np.log(np.maximum(f,1e-9)/1000)/lg,m)
    def m2h(m):
        m=np.asarray(m,float); lg=np.log(6.4)/27
        return np.where(m>=15,1000*np.exp(lg*(m-15)),m*200/3)
    fr=np.linspace(0,sr/2,1+n_fft//2)
    mp=m2h(np.linspace(h2m(0),h2m(sr/2),n_mels+2))
    fd=np.diff(mp); ramps=mp[:,None]-fr[None,:]
    lo=-ramps[:-2]/fd[:-1,None]; up=ramps[2:]/fd[1:,None]
    w=np.maximum(0,np.minimum(lo,up)); w*=(2.0/(mp[2:n_mels+2]-mp[:n_mels]))[:,None]
    return w.astype(np.float32)
MF=mel_filters(); WIN=np.hanning(401)[:-1].astype(np.float32)
def logmel(x):
    x=np.pad(x,(200,200),mode='reflect')
    n=1+(len(x)-400)//160
    idx=np.arange(400)[None,:]+160*np.arange(n)[:,None]
    fr=x[idx]*WIN
    sp=np.abs(np.fft.rfft(fr,axis=1))**2
    m=MF@sp.T[:, :n-1]
    l=np.log10(np.maximum(m,1e-10)); l=np.maximum(l,l.max()-8.0); return ((l+4)/4).astype(np.float32)
def decode(x):
    x=np.pad(x,(0,480000-len(x)))[:480000]
    m=logmel(x)[None]; ck,cv=enc.run(None,{"mel":m})
    k=np.zeros((12,1,448,768),np.float32); v=np.zeros_like(k)
    seq=[SOT,PT,TR]; out=[]; off=0; cur=np.array([seq],np.int64)
    for step in range(224):
        lg,k,v=dec.run(None,{"tokens":cur,"in_n_layer_self_k_cache":k,"in_n_layer_self_v_cache":v,"n_layer_cross_k":ck,"n_layer_cross_v":cv,"offset":np.array([off],np.int64)})
        off+=cur.shape[1]; l=lg[0,-1].astype(np.float64)
        l[list(nonsp)]=-1e9; l[50257+1:TS0]=-1e9  # bloqueia especiais não-timestamp
        last_ts=len(out)>=1 and out[-1]>=TS0; pen_ts=len(out)<2 or out[-2]>=TS0
        if len(out)==0:
            l[EOT]=-1e9; l[:TS0]=-1e9; l[TS0+50:]=-1e9
        if last_ts:
            if pen_ts: l[TS0:]=-1e9
            else: l[:EOT]=-1e9
        tsl=[t for t in out if t>=TS0]
        if tsl:
            lastv=tsl[-1] if (last_ts and not pen_ts) else tsl[-1]+1
            l[TS0:lastv]=-1e9
        lp=l-np.logaddexp.reduce(l)
        if np.logaddexp.reduce(lp[TS0:])>lp[:TS0].max(): t=TS0+int(np.argmax(lp[TS0:]))
        else: t=int(np.argmax(lp[:TS0]))
        if t==EOT: break
        out.append(t); cur=np.array([[t]],np.int64)
        if len(out)>12 and len(set(out[-12:]))<=3: break
    return out
def segs(out,base):
    res=[];cur=[];st=None
    for t in out:
        if t>=TS0:
            ts=(t-TS0)*0.02
            if st is None: st=ts
            else:
                if cur: res.append((base+st,base+ts,b"".join(vocab[i] for i in cur).decode('utf8','ignore').strip()))
                cur=[];st=None
        elif t<50257: cur.append(t)
    if cur and st is not None: res.append((base+st,base+st+2,b"".join(vocab[i] for i in cur).decode('utf8','ignore').strip()))
    return res
if __name__=="__main__":
    w=wave.open(sys.argv[1]); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    start=float(sys.argv[2]) if len(sys.argv)>2 else 0; end=float(sys.argv[3]) if len(sys.argv)>3 else len(a)/16000
    outf=sys.argv[4] if len(sys.argv)>4 else "/tmp/c/tr/segs.jsonl"
    pos=start; t0=time.time(); f=open(outf,"a")
    while pos<end-1:
        chunk=a[int(pos*16000):int(min(pos+30,end)*16000)]
        out=decode(chunk); sg=segs(out,pos)
        for s in sg: f.write(json.dumps(s,ensure_ascii=False)+"\n")
        f.flush()
        if len(out)>=2 and out[-1]>=TS0 and out[-2]<TS0 and sg: adv=sg[-1][1]-pos
        else: adv=30.0
        pos+=max(adv,5.0)
        print(f"pos={pos:.0f}/{end:.0f} elapsed={time.time()-t0:.0f}s",flush=True)
