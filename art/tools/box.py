import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from tools import rrect
W, H, DP, WALL = 1.74, .30, .60, .022
XZ = Matrix.Rotation(math.radians(-90), 4, "X"); YZ = Matrix(((0, 0, 1, 0), (0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1)))
def base():
    t = Tool("Base"); o = rrect(W, DP, .04, 4); i = rrect(W - 2 * WALL, DP - 2 * WALL, .024, 4)
    t.plate([o, i[::-1]], H - .012, "box", Matrix.Translation(V(0, -H / 2 - .006, 0)) @ XZ, .004); t.plate([rrect(W, DP, .04, 4)], .016, "box", Matrix.Translation(V(0, -H + .008, 0)) @ XZ, .006)
    t.plate([rrect(W + .020, DP + .020, .05, 4), rrect(W - 2 * WALL - .006, DP - 2 * WALL - .006, .021, 4)[::-1]], .026, "box", Matrix.Translation(V(0, -.013, 0)) @ XZ, .008, 2)
    t.plate([i], .010, "foam", Matrix.Translation(V(0, -.075, 0)) @ XZ)
    z = DP / 2; t.plate([rrect(W - .10, .205, .022, 4), rrect(W - .124, .181, .012, 4)[::-1]], .010, "box", Matrix.Translation(V(0, -.165, z)), .003)
    for x in (-.50, .50):
        t.plate([rrect(.105, .105, .012, 3)], .014, "chrome", Matrix.Translation(V(x, -.088, z + .012)), .004); t.box(V(x, -.098, z + .026), (.066, .090, .016), "chrome", .005, 2); t.cyl(V(x - .044, -.050, z + .026), V(x + .044, -.050, z + .026), .008, "steel", n=8)
        t.tube([V(x - .026, -.052, z + .030), V(x - .026, -.004, z + .036), V(x, .010, z + .036), V(x + .026, -.004, z + .036), V(x + .026, -.052, z + .030)], .0048, "steel", 6, 3)
        for a in (-.042, .042):
            for b in (-.127, -.048): t.lathe([(.006, 0), (.005, .003)], "steel", V(x + a, b, z + .018), (0, 0, 1), 8)
    for sx in (-1, 1):
        for sz in (-1, 1): t.box(V(sx * (W / 2 - .06), -H - .006, sz * (DP / 2 - .06)), (.07, .014, .07), "black", .004)
        t.lathe([(.012, 0), (.011, .004), (.006, .006)], "steel", V(sx * (W / 2 - .085), -.095, z + .004), (0, 0, 1), 10); t.lathe([(.012, 0), (.011, .004), (.006, .006)], "steel", V(sx * (W / 2 - .085), -.235, z + .004), (0, 0, 1), 10)
    return t
def lid():
    t = Tool("Lid"); a = DP / 2 + .010; P = [(a, 0), (a, .056), (a - .085, .135), (-a + .085, .135), (-a, .056), (-a, 0)]; k = .018
    Q = [(-a + k, 0), (-a + k, .049), (-a + .092, .117), (a - .092, .117), (a - k, .049), (a - k, 0)]
    flip = lambda q: [(-z, y) for z, y in q]
    t.plate([flip(P + Q)], W + .020, "box", YZ, .004); 
    for s in (-1, 1): t.plate([flip(P)], .020, "box", Matrix.Translation(V(s * (W / 2 + .002), 0, 0)) @ YZ, .004)
    t.box(V(0, .114, 0), (W - .03, .010, 2 * a - .19), "boxin"); 
    for s in (-1, 1): t.box(V(0, .083, s * (a - .054)), (W - .03, .006, .090), "boxin", 0, 1, Matrix.Rotation(s * math.radians(42.9), 3, "X"))
    for x in (-.50, .50): t.plate([rrect(.080, .040, .008, 3)], .012, "chrome", Matrix.Translation(V(x, .028, a + .004)), .003)
    for s in (-1, 1):
        for z in (-1, 1): t.lathe([(.011, 0), (.010, .004), (.005, .006)], "steel", V(s * (W / 2 - .10), .135, z * .10), (0, 1, 0), 8)
        t.plate([rrect(.075, .060, .010, 3)], .012, "chrome", Matrix.Translation(V(s * .20, .140, 0)) @ XZ, .003); t.box(V(s * .20, .172, 0), (.022, .066, .030), "chrome", .005)
    t.tube([V(-.20, .20, 0), V(-.17, .216, 0), V(0, .220, 0), V(.17, .216, 0), V(.20, .20, 0)], .020, "black", 12, 4)
    for i in range(7): x = -.12 + i * .04; t.cyl(V(x - .006, .2185, 0), V(x + .006, .2185, 0), .0225, "black", n=12)
    return t
if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:]); L = []
    for i, t in enumerate((base(), lid())): o = t.build(); o.location = (0, i * 2, 0); L.append(o); print("TRIS", o.name, tris(o))
    bpy.context.view_layer.update(); atlas(L, int(A.get("size", 1024)), os.path.join(D, "out", "box.png"), 1.0); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, "out", "box.blend"))
