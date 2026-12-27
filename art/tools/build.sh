BL="${BLENDER:-/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe}"
cd "$(dirname "$0")" && mkdir -p out img
rb(){ s=$1; shift; "$BL" -b --factory-startup --python "$(cygpath -w "$PWD/$s")" -- "$@" 2>&1 | grep -E "^INFO|rror|line "; }
python decals.py && python tags.py
(rb tools.py & rb box.py & wait)
rb export.py
rb pump.py && rb pump_export.py
