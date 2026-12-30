# Deterministic ball-in-a-ring-of-88-keys simulation. Every bounce breaks the key it hits; the ball escapes through a gap.
import numpy as np, math
def run(HP=1, omega=0.55, g=2.4, v0=(1.1, 0.0), p0=(0.0, 0.25), boost=1.012, vmax=3.4, R=1.0, rb=0.055, dt=1/4000, tmax=30):
    p = np.array(p0, float); v = np.array(v0, float); hp = np.full(88, HP); ev = []; traj = []; t = 0.0; W = 2 * math.pi / 88
    while t < tmax:
        v[1] -= g * dt; p += v * dt; t += dt
        if int(t * 4000) % 40 == 0: traj.append((round(t, 3), round(p[0], 4), round(p[1], 4)))
        r = math.hypot(*p)
        if r + rb >= R:
            phi = (math.atan2(p[1], p[0]) - omega * t) % (2 * math.pi); k = int(phi / W) % 88
            half = math.asin(min(1, rb / R)); span = [int(((phi + d) % (2 * math.pi)) / W) % 88 for d in np.linspace(-half, half, 9)]
            blk = [j for j in dict.fromkeys(span) if hp[j] > 0]
            if blk and r + rb < R + 0.02:
                k = k if hp[k] > 0 else min(blk, key=lambda j: abs(((j + .5) * W - phi + math.pi) % (2 * math.pi) - math.pi))
                n = p / r; vn = v @ n
                if vn > 0:
                    v = v - 2 * vn * n; v *= boost; s = np.linalg.norm(v)
                    if s > vmax: v *= vmax / s
                    hp[k] -= 1; ev.append((round(t, 4), k, int(hp[k]), round(math.atan2(p[1], p[0]), 4)))
            elif r > R + 0.12:
                return dict(esc=round(t, 4), hp=HP, ev=ev, traj=traj, omega=omega)
    return dict(esc=None, ev=ev, traj=traj, omega=omega)
if __name__ == "__main__":
    res = []
    for om in (0.4, 0.5, 0.6, 0.7, 0.8):
        for vx in (0.8, 0.95, 1.1, 1.25, 1.4):
            for g in (2.0, 2.4, 2.8):
                o = run(omega=om, v0=(vx, 0), g=g, tmax=20)
                if o["esc"] and 14.5 <= o["esc"] <= 16.5: res.append((om, vx, g, o["esc"], len(o["ev"])))
    for x in res: print(x)
