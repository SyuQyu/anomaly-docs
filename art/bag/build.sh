BL="${BLENDER:-/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe}"
cd "$(dirname "$0")" && mkdir -p out img
rb(){ s=$1; shift; "$BL" -b --factory-startup --python "$(cygpath -w "$PWD/$s")" -- "$@" 2>&1 | grep -E "^INFO|^TRIS|rror|line "; }
python labels.py
(rb bag.py set=case & rb bag.py set=items & wait)
rb export.py
(rb view.py sheet=1 o=sheet & rb view.py o=a & rb view.py o=b load=Flare,PocketWatch,CctvFilm,LuckyCharm,EnergyDrink sel=LuckyCharm & wait)
