cd /tmp/claude-0/s/768570697043/scratchpad/vid
L="c_hero c_over c_overp c_conf c_lat c_volta c_gav c_gira c_desf c_desd c_desg c_full c_cont c_corpo c_fim"
for w in 0 1 2 3; do (for n in $L; do node src/cap.mjs $n a $w 4; done) & done; wait; echo FIM
