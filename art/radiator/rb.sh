BL="${BLENDER:-/c/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe}"; H="$(dirname "$0")"
s=$1; shift; "$BL" -b --factory-startup --python "$(cygpath -w "$(realpath "$H/$s")")" -- "$@" 2>&1 | grep -E "^INFO|^IK|^done|^after|^volume|^thumb|rror|line "
