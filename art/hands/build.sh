BL="${BLENDER:-/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe}"
cd "$(dirname "$0")" && mkdir -p upload
rb(){ s=$1; shift; "$BL" -b --factory-startup --python "$(cygpath -w "$PWD/$s")" -- "$@" 2>&1 | grep -E "^lo|^done|^after|^\{|rror|line "; }
(rb bake.py vox=0.13 side=L tris=3000 & rb bake.py vox=0.13 side=R tris=3400 & wait)
(rb texture.py side=L & rb texture.py side=R & rb bake.py vox=0.13 side=S tris=3000 & wait)
(rb texture.py side=S & rb bake.py vox=0.13 side=P tris=3000 & rb bake.py vox=0.13 side=G tris=3000 & wait)
(rb texture.py side=P & rb texture.py side=G & rb look.py v=main & wait)
(rb look.py v=l & rb look.py v=r & rb look.py v=s & wait)
for p in "H T" "F D" "C E"; do for s in $p; do (rb bake.py vox=0.13 side=$s tris=3000 && rb texture.py side=$s) & done; wait; done
rb look.py v=sb
python sheet.py look_close.jpg 2 look_l.png look_r.png look_s.png look_sb.png
rb export.py
for n in HandLid HandTray HandFist HandHold HandCradle HandTorch; do rb export.py only=$n; done
