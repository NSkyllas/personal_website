"""Generate the faint contour-line background (assets/images/contours.svg).
Synthetic terrain: smoothed random noise, 26 levels, every 5th an index contour.
Run from the repo root:
  uv run --with numpy --with scipy --with matplotlib python tools/contours.py
"""
import sys, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
out=sys.argv[1] if len(sys.argv)>1 else "assets/images"; W,H=1600,1000; rng=np.random.default_rng(7)

# --- contours: multi-scale smoothed noise, like rolling terrain
n=np.zeros((250,400))
for s,a in [(55,1),(24,.28)]:
    n+=a*gaussian_filter(rng.standard_normal(n.shape),s,mode="wrap")
n=(n-n.min())/(n.max()-n.min())
cs=plt.contour(n,levels=np.linspace(.03,.97,26))
paths=[]; idx=[]
for i,seg_list in enumerate(cs.allsegs):
    for seg in seg_list:
        if len(seg)<25: continue
        pts=seg[::2] if len(seg)>8 else seg
        d="M"+" L".join(f"{x*W/399:.0f},{y*H/249:.0f}" for x,y in pts)
        paths.append(d); idx.append(i)
# every 5th line is an "index contour", slightly heavier
thin=[p for p,i in zip(paths,idx) if i%5]; thick=[p for p,i in zip(paths,idx) if i%5==0]
body="".join(f'<path d="{d}"/>' for d in thin); bodyT="".join(f'<path d="{d}"/>' for d in thick)
open(f"{out}/contours.svg","w").write(
 f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="#e8e3da" stroke-linejoin="round">'
 f'<g stroke-width="0.8">{body}</g><g stroke-width="1.6">{bodyT}</g></g></svg>')

