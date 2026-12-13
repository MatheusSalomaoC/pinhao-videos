#!/bin/bash
cd /tmp/c
while read id a b; do
  rm -f fin/${id}A.jsonl fin/${id}B.jsonl
  python3 -I tr/asr.py a16.wav $a $b fin/${id}A.jsonl > /dev/null 2>&1
  python3 -I tr/asr.py a16.wav $(python3 -c "print($a+11.5)") $b fin/${id}B.jsonl > /dev/null 2>&1
  echo $id >> fin/progress.txt
done <<'LIST'
c2 265.13 290.5
c6 1347.79 1377.61
c8 1979.81 2006.38
c1 68.55 116.85
c3 566.51 613.94
c5 1068.55 1122.5
c4 852.46 922.56
c7 1447.55 1517.2
LIST
echo all > fin/done
