BL="/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe"; SP="$(cygpath -w /c/Users/LayDay/AppData/Local/Temp/claude/727884b2abb12785/9e8a60d5-7d85-4495-98f6-041d0cd3111b/scratchpad)"
o=$1; shift; "$BL" -b --factory-startup --python "$(cygpath -w /c/Users/LayDay/Documents/ANMU/CarRepairShop/art/hands/quick.py)" -- "o=$SP\\$o.png" "$@" 2>&1 | grep -E "rror|line|wrist|thumb"
