BL="${BLENDER:-/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe}"
cd "$(dirname "$0")" && mkdir -p upload
rb(){ s=$1; shift; "$BL" -b --factory-startup --python "$(cygpath -w "$PWD/$s")" -- "$@" 2>&1 | grep -E "^lo|^done|^after|^\{|rror|line "; }
(rb bake.py vox=0.13 side=L tris=3000 & rb bake.py vox=0.13 side=R tris=3400 & wait)
(rb texture.py side=L & rb texture.py side=R & wait)
(rb look.py v=main & rb look.py v=l & rb look.py v=r & wait)
python sheet.py look_close.jpg 2 look_l.png look_r.png
rb export.py
