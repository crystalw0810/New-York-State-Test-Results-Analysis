"""Optional README figure. Run from the repository root with matplotlib installed."""
import matplotlib.pyplot as plt
from build import read_counts,summarize

s,d=summarize(read_counts())[-4:-2]
ink='#143638'
fig=plt.figure(figsize=(12,5.5),facecolor='#f7f5ec')
def label(x,y,t,size=13,color=ink,**kw):
    fig.text(x,y,t,fontsize=size,color=color,**kw)
label(.055,.90,'NYC   /   P.S. 183     •     DISTRICT 2                                   ENGLISH LANGUAGE ARTS     /     2021',12,weight='bold')
label(.055,.74,'Who took the test?',42,family='DejaVu Serif')
for x,k,title,a,b in [(.055,'participation_pct','Participation','tested','enrolled'),(.53,'proficiency_pct','Proficiency','proficient','tested')]:
    label(x,.60,title,20,weight='bold')
    label(x,.54,a.capitalize()+' / '+b,12)
    for y,r,name,c in [(.41,s,'P.S. 183','#007865'),(.23,d,'District 2','#b34a2a')]:
        label(x,y,name,14,c,weight='bold')
        label(x+.124,y,f'{r[a]:,} / {r[b]:,}',13)
        label(x+.405,y,f'{r[k]:.1f}%',19,c,ha='right',weight='bold')
        for width,color in [(1,'#e1e3d9'),(r[k]/100,c)]:
            fig.add_artist(plt.Rectangle((x,y-.058),.405*width,.028,transform=fig.transFigure,color=color))
label(.055,.065,'Grades 3–5 pooled by count. District 2 includes P.S. 183. Proficiency refers to Levels 3 and 4.',12)
fig.savefig('docs/preview.png',dpi=150)
