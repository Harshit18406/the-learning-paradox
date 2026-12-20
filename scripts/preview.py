import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import numpy as np
from pathlib import Path
ink='#112F43'; teal='#00776E'; amber='#B24821'; gray='#526979'; bg='#F2F5F6'
plt.rcParams.update({'text.color':ink,'axes.labelcolor':gray,'xtick.color':gray,'ytick.color':ink,'font.size':11,'axes.spines.top':False,'axes.spines.bottom':False,'axes.spines.left':False,'axes.spines.right':False})
r=pd.read_csv('reports/effects.csv')
o=pd.read_csv('reports/outcomes.csv').set_index('arm')
e=pd.read_csv('reports/experience.csv')
fig=plt.figure(figsize=(14,8),facecolor=bg)
def label(x,y,s,size=11,c=ink,w='normal'):
    fig.text(x,y,s,fontsize=size,color=c,weight=w)
label(.05,.935,'THE LEARNING PARADOX    /    EDUCATION    +    AI                                    CLASSROOM EXPERIMENT     •     44 CLASSES',11,teal,'bold')
label(.05,.85,'The guided tutor lifts practice scores. Does learning transfer?',23,ink,'bold')
label(.05,.797,'Adjusted score differences in percentage points   /   825 students   /   2,848 observations   /   Whiskers show individual 95% intervals',12,gray)
for i,(out,title,color) in enumerate([('practice','Assisted practice',teal),('exam','Independent exam',amber)]):
    ax=fig.add_axes([.05,.415-i*.279,.555,.215])
    ax.set_xlim(-32,55);ax.set_ylim(-.65,2.6);ax.axvline(0,color='#99ADBA',lw=1)
    ax.set_xticks([-10,0,10,20,30,40]);ax.set_yticks([]);ax.tick_params(length=0,pad=5,labelsize=9)
    ax.set_title(title,loc='left',weight='bold',fontsize=13,pad=8)
    for y,(_,v) in zip([2,1,0],r[r.outcome==out].iterrows()):
        ax.text(-30,y,v.contrast.replace(' - ',' vs '),va='center',fontsize=10)
        ax.plot([v.low,v.high],[y,y],color=color,lw=2)
        ax.scatter(v.points,y,s=55,color=color)
        ax.text(53,y,f'{v.points:+.2f}',ha='right',va='center',weight='bold',color=color)
label(.65,.666,'Prompts per observed AI session',13,ink,'bold')
ax=fig.add_axes([.65,.37,.30,.26])
for arm,name,color in [('augmented','Tutor',teal),('vanilla','Base',gray)]:
    g=e[e.arm==arm]; vals=g.prompts/g.observed
    ax.plot(g.lesson,vals,'o-',lw=2.5,c=color)
    ax.text(4.15,vals.iloc[-1],name,color=color,va='center',weight='bold')
ax.set_xticks([1,2,3,4],['S1','S2','S3','S4']);ax.set_xlim(.7,4.95);ax.set_ylim(0,30);ax.tick_params(length=0,pad=6)
label(.65,.267,'Decision   /   Pilot with a delayed exam',13,teal,'bold')
label(.65,.208,'The Tutor–Control exam interval spans\n−3.13 to +2.27 points. A learning gain',12)
label(.65,.15,'remains uncertain despite heavier use.',12)
label(.05,.032,'Bastani et al. (2025)   /   Classroom-clustered uncertainty. After Holm correction across six comparisons, only practice differences clear 5%.',10,gray)
fig.savefig('dashboard/preview.png',dpi=145)
