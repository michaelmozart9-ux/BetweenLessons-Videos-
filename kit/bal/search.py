from sim import run
import itertools
res=[]
for HP, om, vx, g in itertools.product((1, 2), (0.3, 0.6, 1.0), (1.5, 2.0, 2.5, 3.0), (4.0, 6.0, 8.0)):
    o = run(HP=HP, omega=om, v0=(vx, 0), g=g, vmax=6, boost=1.02, tmax=19)
    print(HP, om, vx, g, o["esc"], len(o["ev"]), flush=True)
