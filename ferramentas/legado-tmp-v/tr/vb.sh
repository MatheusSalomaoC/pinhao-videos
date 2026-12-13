#!/bin/bash
cd /tmp/c
# nome inicio fim (janela curta para checar as primeiras/últimas palavras)
while read n a b; do rm -f tr/v_$n.jsonl; python3 -I tr/asr.py a16.wav $a $b tr/v_$n.jsonl >/dev/null 2>&1; echo "== $n [$a..$b]"; python3 -I -c "
import json
for l in open('tr/v_$n.jsonl'):
    s,e,t=json.loads(l); print(f'  {s:.1f}-{e:.1f} {t}')"; done <<'LIST'
c1s 68.55 74.5
c1e 110.0 116.85
c2s 265.13 271
c2e 285.0 291.63
c3s 566.51 572
c3e 606.0 611.8
c4s 854.66 860
c4e 914.0 920.15
c5s 1068.55 1074
c5e 1116.0 1122.5
c6s 1347.79 1353
c6e 1371.0 1377.61
c7s 1447.55 1453
c7e 1511.0 1517.2
c8s 1979.81 1985
c8e 2000.0 2006.16
LIST
