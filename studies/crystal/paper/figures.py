# /// script
# dependencies = ["matplotlib","numpy"]
# ///
"""Regenerate the hyperkagome paper figures. Run in the papers directory."""
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, FormatStrFormatter
mpl.rcParams.update({'font.family':'STIXGeneral','mathtext.fontset':'stix','axes.labelsize':11.4,'axes.titlesize':11.5,'font.size':10.5,'pdf.fonttype':42,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#63727e','text.color':'#172b37','axes.labelcolor':'#172b37','xtick.color':'#384959','ytick.color':'#384959','xtick.direction':'out'})
teal='#006777';red='#b04c27'; gray='#657783'
data=np.genfromtxt('../crystal/direct/averages.csv',delimiter=',',names=True)
d=data[data['energy']==2]
s=d['sigma'];x=np.log2(.2/s)
fig,(a,b)=plt.subplots(1,2,figsize=(6.6,2.36),layout='constrained',gridspec_kw=dict(wspace=0.06))
for i,ax in enumerate([a,b]):
    ax.set_xlabel('Successive halvings of energy width')
    ax.set_xticks(range(8))
    ax.set_xlim(-.15,7.17);ax.grid(axis='y',alpha=.2)
    ax.errorbar(x,d[['DOS','T'][i]],yerr=d[['seDOS','seT'][i]],color=[teal,red][i],fmt='o-',ms=4.5,lw=1.3,capsize=2,clip_on=False)
a.set_title('(a)  Density of states',loc='left')
a.plot(x[2:],d['DOS'][-1]+(x[2:]-7)*np.log(2)/np.pi**2,ls='--',lw=1.1,color=gray)
a.text(.32,.56,r'$\Delta\rho=\log(2)/\pi^2$',color=gray)
b.set_title('(b)  Transport density per axis',loc='left')
b.axhline(np.log(4/3)/(4*np.pi**2),color=gray,ls='--',lw=1.1)
b.set_ylim(.00594,.00752); b.yaxis.set_major_formatter(FormatStrFormatter('%.4f'))
b.text(3.2,.00651,'Exact limit',color=gray)
b.text(3.2,.00632,r'$\log(4/3)/(4\pi^2)$',color=gray)
fig.savefig('zone.pdf')
plt.close(fig)
fig,(a,b)=plt.subplots(1,2,figsize=(6.6,2.59),layout='constrained')
t=np.linspace(-1,1,701)
for i,(u,v) in enumerate([(1,1),(1,-1),(-1,1),(-1,-1)]):
    y=(.28*u+v*t+1)%2-1
    y[np.where(abs(np.diff(y))>1)[0]]=np.nan
    a.plot(t,y,color=[teal,red,red,teal][i],lw=1.5,linestyle='-' if v==1 else '--')
a.set_xticks([-1,0,1]);a.set_yticks([-1,0,1]);a.set_xlabel(r'$k_y/\pi$');a.set_ylabel(r'$k_z/\pi$')
a.set_xlim(-1,1);a.set_ylim(-1,1)
a.set_title(r'(a)  Energy surface at $k_x=0.28\pi$',loc='left')
phi=np.linspace(0,np.pi/2,500)
y=np.maximum(np.cos(phi),np.sin(phi))
b.plot(np.degrees(phi),y,color=teal,lw=1.7)
b.plot([0,45,90],[1,1/np.sqrt(2),1],'o',ms=4,color=teal)
b.set_xticks([0,22.5,45,67.5,90],['0°','22.5°','45°','67.5°','90°'])
b.set_ylim(.65,1.06);b.set_yticks([.7,.8,.9,1.]);b.grid(axis='y',alpha=.24)
b.set_xlabel('Direction in the (001) plane')
b.set_title('(b)  Absolute flux relative to [100]',loc='left')
b.text(45,.94,r'$\max(|\cos\phi|,|\sin\phi|)$',ha='center',color=gray)
b.text(45,.755,'[110]',color=gray,ha='center')
fig.savefig('flux.pdf')
