"""Generate original abstract analytical field illustrations, not simulation data."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from pathlib import Path
root=Path(__file__).resolve().parent.parent
cmap=LinearSegmentedColormap.from_list("field",["#0a1827","#122d43","#176477","#7faaa9","#e6b379","#f0c78b"])
def render(path, seed, hero=False):
    x=np.linspace(-5,5,1350 if hero else 800)
    y=np.linspace(-2.7,2.7,700 if hero else 480)
    X,Y=np.meshgrid(x,y)
    xa=X-(1.9 if hero else 0.2)
    R=np.sqrt(xa**2+Y**2)
    th=np.arctan2(Y,xa)
    phase=R*7+1.8*np.sin(4*th+seed)*np.exp(-R/4)+.8*seed
    envelope=np.exp(-R**2/11)
    val=(0.55+0.33*np.cos(phase)+0.12*np.cos(phase*2.1))*envelope
    val += .20*np.exp(-((xa-.3)**2+Y**2)/.14)
    fig,ax=plt.subplots(figsize=(13.5,7) if hero else (8,4.8),dpi=100)
    ax.imshow(val,extent=[x.min(),x.max(),y.min(),y.max()],cmap=cmap,origin="lower",vmin=0,vmax=1)
    psi=np.exp(-R**2/9)*np.sin(phase)
    ax.contour(X,Y,psi,levels=np.linspace(-.8,.8,15),colors='#f5d3a0',linewidths=.30,alpha=.42)
    ax.axis('off');fig.subplots_adjust(0,0,1,1)
    fig.savefig(path,dpi=100,pil_kwargs={"quality":88},facecolor="#0a1827")
    plt.close(fig)
render(root/'assets/hero.jpg',1,True)
for d,s in [('fast-electron-transport',2),('compact-pulsed-power',5),('megagauss-fields',8)]:
    render(root/'papers'/d/'cover.jpg',s)
