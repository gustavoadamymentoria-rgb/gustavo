cd /tmp/claude-0/s/768570697043/scratchpad/vid; rm -rf st; for a in "$@"; do node src/render.mjs s $a 0 c & done; wait; montage st/*.jpg -tile 4x -geometry 620x349+4+4 sheet.jpg
