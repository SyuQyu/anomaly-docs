BL="${BLENDER:-/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe}"
cd "$(dirname "$0")" && python passes_labels.py
r(){ "$BL" -b --factory-startup --python "$(cygpath -w "$PWD/passes.py")" -- "$@" 2>&1 | grep -E "^DONE|rror|line "; }
S="${1:-40}"
r set=AllClasses,DoubleCoins samples=$S & r set=DoubleXp,ExtraSlot samples=$S & r set=SecondWind,WorkshopTycoon samples=$S & r set=NightOwl,VipCar samples=$S & wait
