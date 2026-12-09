# Junta as duas passagens do ASR (A = janelas alinhadas ao início do corte, B = deslocada) e corrige erros típicos de transcrição.
import json, re, sys
FIX = [
 (r'das (calaças|calças|escolas?) (por um|por 1|6x1)|fim da escolas? 6x1', 'da escala 6x1'), (r'escolas? 6x1|calaças por um|calças por um', 'escala 6x1'), (r'Mênios|Mênios', 'Menos'), (r'em uma instância', 'em última instância'),
 (r'\b(Temmer|Tamer)\b', 'Temer'), (r'PRP 2\.?199|PLP 2\.?099|PLP dos anos 1999|PLP 2\.199', 'PLP 299'),
 (r'amalhar|maiar|amarjar', 'amar'), (r'\bpeque\b|\bPEQUE\b', 'PEC'), (r'gás do primário', 'gasto primário'),
 (r'\bpeço\b', 'teto'), (r'\btab\b', 'teto'), (r'justi fiscal|justificar o|justificado', 'ajuste fiscal'),
 (r'Metrodorrecipe|metrodorrecipe', 'metrô do Recife'), (r'UberMot\b|UberMotor|UberMoto\b', 'Uber Moto'),
 (r'literamento|letramento', 'letramento'), (r'\bNSS\b', 'INSS'), (r'recadastamento|ecadastramento', 'recadastramento'),
 (r'grave isso', 'gravíssimo'), (r'luda de classes|luda', 'luta de classes'), (r'sauzia|e sauzia', 'sozinha'),
 (r'Por que\? É crescer\.', 'Por que cresce?'), (r'livre e mercado', 'livre mercado'), (r'e atentar o máximo possível derrotar', 'e tentar, o máximo possível, derrotar'),
 (r'mundo, capitalista', 'mundo capitalista'), (r'^anos no Brasil e no mundo\. O Brasil e no mundo não é a toa', 'anos no Brasil e no mundo. No Brasil e no mundo. Não é à toa'),
 (r'a língua da tributação', 'de tributação'), (r'os adaptados', 'os deputados'), (r'segunda-feira é noite', 'segunda-feira à noite'), (r'Vamos fazer para a Ditiata', 'Vamos parar de teatro'),
 (r'né\? É gravíssimo\. Por outro lado, é óbvio que o', 'né? É gravíssimo.'),
 (r'Eu já dou exemplo', 'Eu já dei um exemplo'), (r'só em recife', 'só em Recife'), (r'benefício de assistência', 'benefício assistencial'),
 (r'O PELP 299', 'O PLP 299'), (r'Júniormente, vai tirar', 'Mas vai tirar'), (r'a Lua, a lei orçamentária no AOE LDO,', 'a LOA, a Lei Orçamentária Anual, e a LDO,'),
 (r'assistência da tecnologia', 'ciência e tecnologia'), (r'a maluça', 'a malícia'), (r'1\.8%', '1,8%'), (r'na constituição, a ideia é apresentar uma parte\.', 'na Constituição.'),
 (r'rrecadastramento', 'recadastramento'), (r'também para o sorteio', 'também por sorteio'), (r'num craz,', 'ir num CRAS'), (r'não conseguiria isso que abrir', 'não conseguiria nem abrir'), (r'seria a corta', 'seria cortada'),
 (r'detendimento', 'atendimento'), (r'auxílio-duença', 'auxílio-doença'),
]
PATCH = {'c7': [[58.7, 60.0, 'Vai chegar uma mensagem']], 'c4': [[28.7, 30.0, 'a Lei de Diretrizes Orçamentárias.'], [58.4, 60.0, 'Então, se você tem um teto de']], 'c5': [[28.9, 30.0, 'E no momento em que explode']], 'c1': [[28.5, 30.0, 'da luta de classes nos próximos']], 'c3': [[27.8, 30.0, 'que não aprovou o corte de emenda, que reduziu a alíquota']]}   # trechos que o ASR perdeu (tempos relativos ao início do corte)
def load(p):
    try: return [json.loads(l) for l in open(p)]
    except FileNotFoundError: return []
def merge(a_, b_, start, end):
    A = [s for s in a_ if s[2].strip()]; out = list(A); t = start
    cov = sorted((s[0], s[1]) for s in A)
    gaps = []; cur = start
    for s0, s1 in cov:
        if s0 - cur > 1.0: gaps.append((cur, s0))
        cur = max(cur, s1)
    if end - cur > 1.0: gaps.append((cur, end))
    for g0, g1 in gaps:
        for s in b_:
            mid = (s[0] + s[1]) / 2
            if g0 - .2 <= mid <= g1 + .2 and s[2].strip(): out.append(s)
    out.sort(key=lambda s: s[0])
    res = []
    for s0, s1, tx in out:
        for pat, rep in FIX: tx = re.sub(pat, rep, tx)
        res.append([round(max(s0, start), 2), round(min(s1, end), 2), tx.strip()])
    return res, gaps
if __name__ == '__main__':
    cid, start, end = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    res, gaps = merge(load(f'/tmp/c/fin/{cid}A.jsonl'), load(f'/tmp/c/fin/{cid}B.jsonl'), start, end)
    for a, b, tx in PATCH.get(cid, []): res.append([round(start + a, 2), round(start + b, 2), tx])
    res.sort(key=lambda s: s[0])
    json.dump(res, open(f'/tmp/c/fin/{cid}.json', 'w'), ensure_ascii=False)
    print('lacunas preenchidas:', [(round(a, 1), round(b, 1)) for a, b in gaps])
    for s0, s1, tx in res: print(f'  rel {s0 - start:5.1f}-{s1 - start:5.1f}  {tx}')
