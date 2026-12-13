#!/bin/bash
cd /tmp/c
# id inicio fim (segundos no vídeo original)
while read id a b; do python3 -I tr/asr.py a16.wav $a $b tr/$id.jsonl > tr/$id.log 2>&1; done <<'LIST'
c1 62.0 106.0
c2 269.5 315.0
c3 565.5 610.0
c4 881.5 923.0
c5 1066.5 1123.0
c6 1347.5 1400.0
c7 1451.5 1526.0
c8 1983.5 2007.0
LIST
echo done > tr/run2.done
