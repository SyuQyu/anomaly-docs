def edge(at, k, side, up, face, spin=0):
    B = DEV; E = v(-.0067, .107, -1.0) + B @ v(-.65, -.55, -.03); f = unit(np.array(face, float)); u = np.array(up, float); u = unit(u - f * (u @ f)); r = np.cross(u, f); X = np.stack([r, u, f], 1) @ rot("z", spin * side)
    if side > 0: E = E * v(-1, 1, 1); Q = X @ (B * np.array([[-1.], [1], [1]]) * np.array([[-1., 1, 1]])).T
    else: Q = X @ B.T
    glove("HandDevice", rigid(Q, np.array(at, float) - k * (Q @ E), k), side > 0)
if W == "open":
    put("RadiatorOld", T(0, 0, 0)); hoses(); tank(LOW, True, .05, 24); put("RadiatorSeat", T(0, 0, 0)); c = TK @ Vector((0, .62, 0)); x, y, z, roll, pitch = F("cap", "0,-.08,.02,14,14")
    glove("HandPress", T(c.x + x, c.y + y, c.z + z) @ RY(roll) @ RX(-90 + pitch)); steam((c.x - .30, c.y + .0, c.z - .25), lean=(-.2, -.3)); steam((c.x + .32, c.y - .05, c.z - .15), 22, 4, .6, (.3, 0)); VIEW = ((-1.65, 4.6, 2.6), (-1.55, .72, -1.45), 50)
if W in ("pull", "push"):
    new = W == "push"; put("RadiatorNew" if new else "RadiatorOld", T(0, 0, 0)); put("RadiatorSeat", T(0, 0, 0)); tank(LOW, False); hoses(0, ("Left",)); off = float(ARGS.get("off", -12 if new else -17)); hoses(off, ("Right",)); P = Vector((.78, -.02, -2.75)); m = T(*P) @ RX(off) @ T(*-P); a, b = m @ Vector((1.30, .43, -.56)), m @ Vector((1.28, 1.00, -.84)); onpole(a.lerp(b, .5), (b - a) * -1, F("elbow", "2.6,1.6,4.6"), float(ARGS.get("k", 2.1)))
    if not new: drops(m @ Vector((1.30, .12, -.40)), 4)
    VIEW = ((.85, 4.5, 2.9), (.55, .35, -1.05), 48)
if W in ("lift", "fit"):
    y = 2.05 if W == "lift" else 1.55; q = T(0, y, .55) @ RX(-24); put("RadiatorOld" if W == "lift" else "RadiatorNew", q); put("RadiatorSeat", T(0, 0, 0)); tank(LOW, False); hoses(17)
    f = q.to_3x3() @ Vector((0, 0, 1)); u = q.to_3x3() @ Vector((0, 1, 0)); k = float(ARGS.get("k", 1.55))
    for s in (-1, 1): onpole(q @ Vector((s * 2.36, float(ARGS.get("gy", -1.2)), 0)), u * float(ARGS.get("flip", 1)), [s * float(ARGS.get("ex", 2.3)), y - 2.2, 5.2], 2.1, s < 0)
    if W == "lift": drops(q @ Vector((.25, -.75, .4)), 6)
    VIEW = ((0, 5.3, 5.2), (0, .1, -.4), 50)
if W == "pour":
    put("RadiatorNew", T(0, 0, 0)); put("RadiatorSeat", T(0, 0, 0)); hoses(); tank(.62, False); mouth = TK @ Vector((.10, 1.12, .0)); tilt = float(ARGS.get("tilt", 108)); J = RY(float(ARGS.get("yaw", 14))) @ RZ(tilt) @ RY(180); m = T(*mouth) @ J @ T(-.22, -.92, 0); put("CoolantJug", m)
    pipe([m @ Vector((.20, .86, 0)), m @ Vector((.22, 1.02, 0)), (mouth.x - .13, mouth.y - .22, mouth.z), (mouth.x - .14, mouth.y - .85, mouth.z)], .075, plain("st", (.06, .62, .12), .1, 0, 1, .15)); g, h = m @ Vector((-.745, .42, 0)), m @ Vector((-.70, .06, 0)); onpole(g.lerp(h, .3), (h - g) * float(ARGS.get("flip", 1)), F("elbow", "-.6,.9,4.4"), 2.1); VIEW = ((-1.65, 4.3, 3.0), (-1.55, .85, -1.45), 50)
