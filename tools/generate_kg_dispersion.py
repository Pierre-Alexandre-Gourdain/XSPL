"""Analytical free Klein-Gordon dispersion, both branches; no data or fitted curves."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p = np.linspace(-3, 3, 801)
e = np.sqrt(1+p*p)
fig, ax = plt.subplots(1,2,figsize=(10.8,5.8),sharey=True,dpi=180)
fig.patch.set_facecolor('#f8f6f0')
fig.subplots_adjust(left=.10,right=.965,bottom=.15,top=.78,wspace=.23)
for a, shift, title in zip(ax,(0,1),("Original Klein–Gordon wave","Rest-energy-shifted wave")):
    a.set_facecolor('#ffffff')
    a.axhline(0,c='#8f9394',lw=.8)
    a.axvline(0,c='#8f9394',lw=.8,ls='--')
    a.grid(alpha=.16)
    a.plot(p,e-shift,color='#126a78',lw=2.6,label='Positive local energy')
    a.plot(p,-e-shift,color='#a35931',lw=2.6,label='Negative local energy')
    a.scatter([0,0],[1-shift,-1-shift],c=['#126a78','#a35931'],zorder=4,s=32)
    a.set(xlim=(-3,3),ylim=(-4.5,3.5),xlabel=r'$p/(m_0c)$',title=title)
    a.spines[['top','right']].set_visible(False)
    a.tick_params(labelsize=10,colors='#102337')
    a.title.set_fontsize(12)
    a.title.set_color('#102337')
    a.set_xticks([-3,-2,-1,0,1,2,3])
    a.set_yticks([-4,-3,-2,-1,0,1,2,3])
    a.tick_params(labelleft=True)
    if shift==0:
        a.annotate(r'$+1$',(0,1),xytext=(10,7),textcoords='offset points',color='#126a78',fontsize=11)
        a.annotate(r'$-1$',(0,-1),xytext=(10,-14),textcoords='offset points',color='#a35931',fontsize=11)
    else:
        a.annotate(r'$0$',(0,0),xytext=(10,7),textcoords='offset points',color='#126a78',fontsize=11)
        a.annotate(r'$-2$',(0,-2),xytext=(10,-14),textcoords='offset points',color='#a35931',fontsize=11)
    a.annotate('',xy=(.39,1-shift),xytext=(.39,-1-shift),
               arrowprops={'arrowstyle':'<->','color':'#4b5b62','lw':1.25})
    a.text(.54,-shift,r'$2m_0c^2$',va='center',fontsize=9,color='#4b5b62')
ax[0].set_ylabel(r'$E_{\rm KG}/(m_0c^2)$',fontsize=11)
ax[1].set_ylabel(r'$\hbar\omega/(m_0c^2)$',fontsize=11)
fig.suptitle("Same relativistic dispersion, shifted energy origin",fontsize=18,fontweight='semibold',color='#102337',y=.96)
handles,labels=ax[0].get_legend_handles_labels()
fig.legend(handles,labels,loc='upper center',bbox_to_anchor=(.53,.893),ncol=2,frameon=False,fontsize=10)
fig.text(.5,.04,"Analytical free-particle limit  •  No applied fields, constant amplitude",ha='center',fontsize=9,color='#4b5b62')
fig.savefig(Path(__file__).resolve().parents[1]/'assets/research/kg-free-dispersion.png',facecolor=fig.get_facecolor(),dpi=180)
