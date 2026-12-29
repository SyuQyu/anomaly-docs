BL="${BLENDER:-/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe}"
cd "$(dirname "$0")" && mkdir -p out img && python extras_labels.py
"$BL" -b --factory-startup --python "$(cygpath -w "$PWD/extras.py")" 2>&1 | grep -E "^INFO|^TRIS|rror|line "
