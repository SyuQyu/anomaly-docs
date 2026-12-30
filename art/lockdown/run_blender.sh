export BLENDER_USER_RESOURCES="${TMP}/blenderhome"
BL="C:/Program Files (x86)/Steam/steamapps/common/Blender/blender.exe"
r(){ "$BL" -b --factory-startup --python "$1" -- $2 2>&1 | grep -E "TRIS|DONE|Error|Traceback|File \"" | grep -v HIP; }
"$@"
