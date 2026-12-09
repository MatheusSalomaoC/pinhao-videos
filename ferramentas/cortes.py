# Gerador de CORTES do Pinhão Vermelho: tela dividida (animação grande em cima + vídeo original pequeno embaixo).
# Uso (a partir de /tmp/v, onde estão out/pinhao-vermelho-perfil.png e a fonte): python3 cortes.py <config.json> <id_do_corte> full|check
# Termos: ASR = reconhecimento automático de fala (a transcrição); "cena" = um quadro animado com ícone/número/lista.
import math, subprocess, sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
base = open('/home/claude/pinhao-videos/ferramentas/s2d2.py').read()
exec(base[:base.index('def title')])   # cores, S (supersample), W,H, pop, eo, sc, rr, el, poly, line, txt
FPS = 24
AH = 860                      # altura da área da animação
VX, VY, VW, VH = 80, 884, 560, 315   # posição/tamanho do vídeo original
BG = {'pur': (58, 20, 92), 'cream': CREAM, 'dark': (40, 10, 22), 'red': RED, 'night': (28, 12, 52)}
FONT = lambda s: ImageFont.truetype(F, int(s * S))

def tx(d, x, y, s, size, c, anchor='mm', maxw=690):
    size = max(int(size), 2)
    if size < 5: return
    while size > 14 and FONT(size).getlength(s) / S > maxw: size -= 2     # encolhe texto largo para caber na tela
    d.text((x * S, y * S), s, font=FONT(size), fill=c, anchor=anchor)

def wrap(s, size, maxw):
    f = FONT(size); out = []; cur = ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) / S <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out

# ---------------------------------------------------------------- ícones (desenhados com formas simples)
def ic_clock(d, x, y, k, t):
    el(d, x, y, 120 * k, YEL); el(d, x, y, 100 * k, CREAM)
    for i in range(12):
        a = i * math.tau / 12; line(d, [(x + 88 * k * math.sin(a), y - 88 * k * math.cos(a)), (x + 98 * k * math.sin(a), y - 98 * k * math.cos(a))], DARK, 4)
    a = t * 1.5; line(d, [(x, y), (x + 85 * k * math.sin(a), y - 85 * k * math.cos(a))], RED2, 7)
    a = t * .12; line(d, [(x, y), (x + 55 * k * math.sin(a), y - 55 * k * math.cos(a))], DARK, 9); el(d, x, y, 9 * k, DARK)
def ic_train(d, x, y, k, t):
    rr(d, [x - 150 * k, y - 70 * k, x + 150 * k, y + 60 * k], 40 * k, fill=PUR)
    rr(d, [x - 150 * k, y + 20 * k, x + 150 * k, y + 40 * k], 6, fill=YEL)
    for i in range(3): rr(d, [x - 125 * k + i * 85 * k, y - 45 * k, x - 65 * k + i * 85 * k, y + 5 * k], 10 * k, fill=CREAM)
    el(d, x - 90 * k, y + 70 * k, 20 * k, DARK); el(d, x + 90 * k, y + 70 * k, 20 * k, DARK)
    for q in range(6): d.rectangle(sc([x - 220 + ((q * 90 - t * 120) % 540), y + 98 * k, x - 180 + ((q * 90 - t * 120) % 540), y + 104 * k]), fill=CREAM)
def ic_bank(d, x, y, k, t):
    poly(d, [(x - 140 * k, y - 40 * k), (x, y - 120 * k), (x + 140 * k, y - 40 * k)], YEL)
    for i in range(5): rr(d, [x - 120 * k + i * 54 * k, y - 30 * k, x - 90 * k + i * 54 * k, y + 70 * k], 4, fill=CREAM)
    rr(d, [x - 150 * k, y + 70 * k, x + 150 * k, y + 100 * k], 6, fill=YEL)
def ic_money(d, x, y, k, t):
    for i in range(3):
        yy = y + 60 * k - i * 38 * k + (math.sin(t * 3 + i) * 3)
        rr(d, [x - 90 * k, yy - 17 * k, x + 90 * k, yy + 17 * k], 17 * k, fill=YEL, outline=DARK, width=3)
    tx(d, x, y - 70 * k, 'R$', int(70 * k), YEL)
def ic_building(d, x, y, k, t):  # Congresso (cúpulas)
    rr(d, [x - 150 * k, y + 20 * k, x + 150 * k, y + 80 * k], 6, fill=CREAM)
    d.pieslice(sc([x - 110 * k, y - 80 * k, x - 10 * k, y + 20 * k]), 180, 360, fill=YEL)
    d.pieslice(sc([x + 10 * k, y - 20 * k, x + 110 * k, y + 20 * k]), 0, 180, fill=LIL)
    rr(d, [x - 20 * k, y - 120 * k, x + 20 * k, y + 20 * k], 4, fill=PUR); rr(d, [x - 20 * k, y - 120 * k, x + 20 * k, y - 100 * k], 4, fill=YEL)
def ic_scissors(d, x, y, k, t):
    a = 14 + 12 * math.sin(t * 5)
    for s in (-1, 1):
        ang = math.radians(a) * s
        line(d, [(x, y), (x + 150 * k * math.sin(ang + math.pi / 2 * 0) + 0, y - 130 * k * math.cos(ang))], CREAM, 12)
        el(d, x - s * 60 * k, y + 80 * k, 38 * k, RED2); el(d, x - s * 60 * k, y + 80 * k, 18 * k, DARK)
def ic_megaphone(d, x, y, k, t):
    poly(d, [(x - 110 * k, y - 30 * k), (x + 70 * k, y - 100 * k), (x + 70 * k, y + 100 * k), (x - 110 * k, y + 30 * k)], YEL)
    rr(d, [x - 140 * k, y - 35 * k, x - 100 * k, y + 35 * k], 10, fill=RED2)
    for i in range(3):
        d.arc(sc([x + 70 * k + i * 22, y - 40 * k - i * 22, x + 70 * k + 80 * k + i * 22, y + 40 * k + i * 22]), -50, 50, fill=CREAM, width=6 * S)
def ic_people(d, x, y, k, t):
    for i, (dx, c) in enumerate(((-90, LIL), (0, YEL), (90, CREAM))):
        yy = y - abs(math.sin(t * 4 + i)) * 8
        el(d, x + dx * k, yy - 60 * k, 30 * k, c); rr(d, [x + dx * k - 38 * k, yy - 22 * k, x + dx * k + 38 * k, yy + 90 * k], 30 * k, fill=c)
def ic_fire(d, x, y, k, t):
    f = 1 + .06 * math.sin(t * 9)
    poly(d, [(x - 90 * k, y + 90 * k), (x - 110 * k, y - 10 * k), (x - 40 * k, y - 60 * k * f), (x - 20 * k, y - 140 * k * f), (x + 40 * k, y - 50 * k), (x + 110 * k, y + 10 * k), (x + 90 * k, y + 90 * k)], RED2)
    poly(d, [(x - 50 * k, y + 90 * k), (x - 55 * k, y + 20 * k), (x, y - 40 * k * f), (x + 55 * k, y + 20 * k), (x + 50 * k, y + 90 * k)], YEL)
def ic_book(d, x, y, k, t):
    rr(d, [x - 140 * k, y - 80 * k, x - 4 * k, y + 80 * k], 10, fill=CREAM); rr(d, [x + 4 * k, y - 80 * k, x + 140 * k, y + 80 * k], 10, fill=LIL)
    for i in range(4):
        d.rectangle(sc([x - 115 * k, y - 45 * k + i * 28 * k, x - 25 * k, y - 40 * k + i * 28 * k]), fill=PUR); d.rectangle(sc([x + 25 * k, y - 45 * k + i * 28 * k, x + 115 * k, y - 40 * k + i * 28 * k]), fill=PUR)
def ic_up(d, x, y, k, t):
    poly(d, [(x - 120 * k, y + 20 * k), (x, y - 100 * k), (x + 120 * k, y + 20 * k)], YEL); rr(d, [x - 45 * k, y + 10 * k, x + 45 * k, y + 110 * k], 8, fill=YEL)
def ic_down(d, x, y, k, t):
    poly(d, [(x - 120 * k, y - 20 * k), (x, y + 100 * k), (x + 120 * k, y - 20 * k)], RED2); rr(d, [x - 45 * k, y - 110 * k, x + 45 * k, y - 10 * k], 8, fill=RED2)
def ic_scale(d, x, y, k, t):
    tilt = math.sin(t * 2) * 12
    rr(d, [x - 8 * k, y - 100 * k, x + 8 * k, y + 100 * k], 4, fill=CREAM); rr(d, [x - 60 * k, y + 90 * k, x + 60 * k, y + 108 * k], 8, fill=CREAM)
    line(d, [(x - 130 * k, y - 80 * k + tilt), (x + 130 * k, y - 80 * k - tilt)], YEL, 10)
    for s, c in ((-1, RED2), (1, LIL)):
        yy = y - 80 * k + s * tilt * -1 if False else y - 80 * k + (tilt if s == -1 else -tilt)
        poly(d, [(x + s * 130 * k, yy), (x + s * 130 * k - 50 * k, yy + 90 * k), (x + s * 130 * k + 50 * k, yy + 90 * k)], c)
def ic_x(d, x, y, k, t):
    el(d, x, y, 100 * k, RED2); line(d, [(x - 45 * k, y - 45 * k), (x + 45 * k, y + 45 * k)], WHITE, 18); line(d, [(x + 45 * k, y - 45 * k), (x - 45 * k, y + 45 * k)], WHITE, 18)
def ic_check(d, x, y, k, t):
    el(d, x, y, 100 * k, (30, 130, 90)); line(d, [(x - 48 * k, y), (x - 12 * k, y + 38 * k), (x + 52 * k, y - 40 * k)], WHITE, 18)
def ic_flag(d, x, y, k, t):
    rr(d, [x - 100 * k, y - 110 * k, x - 88 * k, y + 110 * k], 4, fill=CREAM)
    pts = [(x - 88 * k + i * 12 * k, y - 100 * k + math.sin(t * 5 + i * .6) * 6) for i in range(0, 17)]
    poly(d, pts + [(x + 104 * k, y + 10 * k + math.sin(t * 5 + 10) * 6), (x - 88 * k, y + 10 * k)], RED2)
    tx(d, x + 8 * k, y - 45 * k, '★', int(60 * k), YEL)
ICONS = dict(clock=ic_clock, train=ic_train, bank=ic_bank, money=ic_money, building=ic_building, scissors=ic_scissors, megaphone=ic_megaphone,
             people=ic_people, fire=ic_fire, book=ic_book, up=ic_up, down=ic_down, scale=ic_scale, x=ic_x, check=ic_check, flag=ic_flag)

def pill(d, cx, cy, w, h, k, fill, s, size, col):
    if k > 0:
        rr(d, [cx - w / 2 * k, cy - h / 2 * k, cx + w / 2 * k, cy + h / 2 * k], h / 2 * k, fill=fill)
        if k > .55: tx(d, cx, cy, s, max(1, int(size * k)), col)
def headline(d, t, lines, y, size, col, hl=None, t0=0):
    for i, l in enumerate(lines):
        k = eo((t - t0 - i * .25) / .3)
        if k > 0: tx(d, 360, y + i * size * 1.15 + 24 * (1 - k), l, size, hl if (hl and i == len(lines) - 1) else col)

# ---------------------------------------------------------------- tipos de cena (desenham na área 720 x AH)
def sc_icon(d, t, p):
    col = DARK if p['bg'] == 'cream' else WHITE
    k = pop((t - .05) / .5); ICONS[p['icon']](d, 360, 250, max(k, .001), t)
    headline(d, t, p['lines'], 450, p.get('size', 54), col, tuple(p.get('hl', YEL if p['bg'] != 'cream' else RED2)), .35)
    if p.get('sub'): pill(d, 360, 590, p.get('subw', 560), 60, pop((t - 1.1) / .4), YEL if p['bg'] != 'cream' else DARK, p['sub'], 26, DARK if p['bg'] != 'cream' else YEL)
def sc_stat(d, t, p):
    col = DARK if p['bg'] == 'cream' else WHITE
    tx(d, 360, 120, p['top'], 40, col) if t > .1 else None
    v = p['value']; n = eo((t - .3) / 1.3) if p.get('count', True) else 1
    s = f"{v * n:.1f}".replace('.', ',') if p.get('dec') else str(int(round(v * n)))
    s = p['fmt'].format(s)
    tx(d, 360, 370, s, p.get('size', 230), p.get('numcol', YEL if p['bg'] != 'cream' else RED2))
    if t > .6: tx(d, 360, 540, p['label'], 44, col)
    if p.get('sub'): pill(d, 360, 625, p.get('subw', 560), 60, pop((t - 1.6) / .4), YEL if p['bg'] != 'cream' else DARK, p['sub'], 26, DARK if p['bg'] != 'cream' else YEL)
def sc_versus(d, t, p):
    col = DARK if p['bg'] == 'cream' else WHITE
    tx(d, 360, 120, p['top'], 38, col)
    for i, (side, c) in enumerate(((p['left'], RED2), (p['right'], YEL))):
        k = pop((t - .3 - i * .5) / .45); x0 = 30 + i * 345
        if k > 0:
            rr(d, [x0 + 150 * (1 - k), 150 + 150 * (1 - k), x0 + 315 - 150 * (1 - k), 600 - 150 * (1 - k)], 30, fill=CREAM if p['bg'] != 'cream' else DARK)
            if k > .6:
                ICONS[side['icon']](d, x0 + 157, 300, .55 * k, t)
                for j, l in enumerate(side['lines']): tx(d, x0 + 157, 440 + j * 44, l, 34, DARK if p['bg'] != 'cream' else CREAM)
                tx(d, x0 + 157, 545, side['big'], 54, c if p['bg'] != 'cream' else YEL)
    pill(d, 360, 375, 90, 90, pop((t - 1.1) / .35), RED2, 'VS', 40, WHITE)
def sc_list(d, t, p):
    col = DARK if p['bg'] == 'cream' else WHITE
    tx(d, 360, 120, p['top'], 40, col)
    for i, it in enumerate(p['items']):
        k = pop((t - ((p['times'][i] - p['t']) if p.get('times') else .4 + i * p.get('gap', .9))) / .4); y = 215 + i * 100
        if k > 0:
            rr(d, [50, y - 42 * k, 670, y + 42 * k], 30 * k, fill=CREAM if p['bg'] != 'cream' else DARK)
            if k > .6:
                mk = p.get('mark', 'x'); el(d, 100, y, 24, RED2 if mk in ('x', '!') else (30, 130, 90))
                if mk == '!': tx(d, 100, y - 1, '!', 28, WHITE)
                elif mk == 'x': line(d, [(91, y - 9), (109, y + 9)], WHITE, 4); line(d, [(109, y - 9), (91, y + 9)], WHITE, 4)
                else: line(d, [(89, y), (97, y + 8), (111, y - 9)], WHITE, 4)
                tx(d, 395, y, it, p.get('size', 34), DARK if p['bg'] != 'cream' else CREAM)
def sc_quote(d, t, p):
    col = DARK if p['bg'] == 'cream' else WHITE
    k = pop(t / .5); tx(d, 110, 200, '“', int(190 * k), YEL if p['bg'] != 'cream' else RED2)
    for i, l in enumerate(p['lines']):
        a = eo((t - .3 - i * .35) / .3)
        if a > 0: tx(d, 360, 300 + i * 80 + 20 * (1 - a), l, p.get('size', 58), col if i < len(p['lines']) - 1 or not p.get('hl') else tuple(p['hl']))
    if p.get('sub'): pill(d, 360, 625, p.get('subw', 560), 60, pop((t - 1.6) / .4), YEL if p['bg'] != 'cream' else DARK, p['sub'], 26, DARK if p['bg'] != 'cream' else YEL)
SCENES = dict(icon=sc_icon, stat=sc_stat, versus=sc_versus, list=sc_list, quote=sc_quote)

# ---------------------------------------------------------------- legendas sincronizadas (palavra destacada)
def caption_chunks(segs, a, b):
    ws = []
    for s0, s1, text in segs:
        if s1 <= a or s0 >= b: continue
        words = text.split()
        if not words: continue
        tot = sum(len(w) + 1 for w in words); t = s0
        for w in words:
            dt = (s1 - s0) * (len(w) + 1) / tot
            ws.append((t - a, t + dt - a, w)); t += dt
    chunks = []; cur = []
    for w in ws:
        cur.append(w)
        if len(' '.join(x[2] for x in cur)) >= 21 or (w[2][-1] in '.?!' and len(cur) >= 2): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    return chunks
def draw_caption(d, t, chunks):
    ch = next((c for c in chunks if c[0][0] - .05 <= t < c[-1][1] + .25), None)
    if not ch: return
    size = 37; f = FONT(size); words = [w[2] for w in ch]
    lines = [[]]
    for i, w in enumerate(words):
        trial = ' '.join(words[j] for j in [*lines[-1], i])
        if f.getlength(trial) / S > 610 and lines[-1]: lines.append([i])
        else: lines[-1].append(i)
    n = len(lines); top = 712 - (n - 1) * 26
    rr(d, [40, top, 680, top + 76 + (n - 1) * 52], 26, fill=(20, 6, 14))
    for li, idxs in enumerate(lines):
        txt_ = ' '.join(words[j] for j in idxs); wl = f.getlength(txt_) / S; x = 360 - wl / 2
        for j in idxs:
            on = ch[j][0] <= t < ch[j][1]
            d.text((x * S, (top + 38 + li * 52) * S), words[j], font=f, fill=YEL if on else WHITE, anchor='lm')
            x += f.getlength(words[j] + ' ') / S

def build(cfg, segs, outdir, check=False):
    a, b = cfg['start'], cfg['end']; dur = b - a
    scenes = cfg['scenes']; starts = [s['t'] for s in scenes]
    chunks = caption_chunks(segs, a, b)
    def render(f):
        t = f / FPS; im = Image.new('RGB', (W * S, H * S), (28, 12, 52)); d = ImageDraw.Draw(im)
        i = max(j for j in range(len(starts)) if t >= starts[j]); s = scenes[i]
        d.rectangle(sc([0, 0, W, AH]), fill=BG[s['bg']])
        SCENES[s['kind']](d, t - starts[i], s)
        for c in starts[1:]:
            u = (t - c) / .18
            if -1 < u < 1:
                x = u * W * 1.1; d.rectangle(sc([x - 20, 0, x + W + 20, AH]) if u < 0 else sc([x, 0, x + W, AH]), fill=RED)
        d.rectangle(sc([0, AH, W, AH + 6]), fill=YEL)
        rr(d, [20, 22, 380, 70], 24, fill=DARK); tx(d, 200, 46, 'CORTE · PINHÃO VERMELHO', 19, YEL)
        draw_caption(d, t, chunks)
        rr(d, [VX - 8, VY - 8, VX + VW + 8, VY + VH + 8], 14, fill=YEL)
        rr(d, [20, 1214, 700, 1268], 20, fill=DARK); tx(d, 360, 1230, cfg['foot'], 17, CREAM); tx(d, 360, 1252, 'Animação gerada com IA · Pinhão Vermelho', 17, CREAM)
        return im.resize((W, H), Image.LANCZOS)
    if check:
        sheet = Image.new('RGB', (1800, 1280)); pts = cfg.get('check') or [s['t'] + 1.6 for s in scenes][:10]
        for k, tt in enumerate(pts[:10]): sheet.paste(render(int(tt * FPS)).resize((360, 640)), ((k % 5) * 360, (k // 5) * 640))
        sheet.save(f"{outdir}/{cfg['id']}-check.jpg"); return
    out = f"{outdir}/{cfg['id']}.mp4"
    filt = (f"[1:v]scale={VW}:{VH}:flags=lanczos,format=yuv420p[v1];[0:v][v1]overlay={VX}:{VY}:shortest=1[v];"
            f"[1:a]loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.25,afade=t=out:st={dur - .35:.2f}:d=0.35[a]")
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '720x1280', '-r', str(FPS), '-i', '-',
                          '-ss', str(a), '-t', str(dur), '-i', cfg['source'], '-filter_complex', filt, '-map', '[v]', '-map', '[a]',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-crf', '21', '-c:a', 'aac', '-b:a', '128k', '-t', str(dur), out], stdin=subprocess.PIPE)
    for f in range(int(dur * FPS)): p.stdin.write(render(f).tobytes())
    p.stdin.close(); assert p.wait() == 0

if __name__ == '__main__':
    conf = json.load(open(sys.argv[1])); cid = sys.argv[2]; mode = sys.argv[3]
    cfg = next(c for c in conf['clips'] if c['id'] == cid); segs = json.load(open(cfg.get('segs_file') or f"/tmp/c/fin/{cid}.json")); cfg['source'] = conf['source']; cfg.setdefault('foot', conf['foot'])
    build(cfg, segs, conf['outdir'], check=(mode == 'check'))
