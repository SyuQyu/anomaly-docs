BL="/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe"; H=/c/Users/LayDay/Documents/ANMU/CarRepairShop/art/hands
s=$1; shift; "$BL" -b --factory-startup --python "$(cygpath -w "$H/$s")" -- "$@" 2>&1 | grep -E "^done|^after|^volume|^\{|rror|line "
