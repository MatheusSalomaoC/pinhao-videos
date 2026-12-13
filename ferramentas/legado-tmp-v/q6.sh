cd /tmp/v
while pgrep -f "noticias6.py (tr|bt) full" >/dev/null; do sleep 3; done
(python3 noticias6.py cb full > r_cb.log 2>&1; python3 noticias6.py gu full > r_gu.log 2>&1; echo done > q6a.done) &
(python3 noticias6.py vv full > r_vv.log 2>&1; python3 noticias6.py sp full > r_sp.log 2>&1; echo done > q6b.done) &
wait
