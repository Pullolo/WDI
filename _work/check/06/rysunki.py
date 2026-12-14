import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, math
OUT="/home/user/WDI/_work/notatki_src/img/"
def tree(ax, V, hl=(), red=(), dark=False):
    n=len(V)-1; H=int(math.log2(n))
    pos={}
    for i in range(1,n+1):
        d=int(math.log2(i)); k=i-2**d
        pos[i]=((k+0.5)/2**d, -d)
    fg="white" if dark else "black"
    for i in range(2,n+1):
        (x1,y1),(x2,y2)=pos[i//2],pos[i]; ax.plot([x1,x2],[y1,y2],color="#4a90d9",lw=2,zorder=1)
    for i in range(1,n+1):
        x,y=pos[i]; c="#ffd54f" if i in hl else ("#ef5350" if i in red else ("#1e3a5f" if dark else "#e3f2fd"))
        w=0.05 if n>12 else 0.07; ax.add_patch(plt.Rectangle((x-w/2,y-0.18),w,0.36,fc=c,ec="#1565c0",lw=2,zorder=2))
        ax.text(x,y,str(V[i]),ha="center",va="center",fontsize=13 if n<=12 else 10,weight="bold",color=fg if i not in hl+red else "black",zorder=3)
        ax.text(x,y-0.32,f"[{i}]",ha="center",va="center",fontsize=9,color="#888",zorder=3)
    ax.set_xlim(-0.02,1.02); ax.set_ylim(-H-0.5,0.4); ax.axis("off")
def arr(ax, V, y, hl=()):
    for i in range(1,len(V)):
        ax.add_patch(plt.Rectangle((i-1,y),1,0.8,fc="#ffd54f" if i in hl else "#e3f2fd",ec="#1565c0"))
        ax.text(i-0.5,y+0.4,str(V[i]),ha="center",va="center",fontsize=12,weight="bold")
        ax.text(i-0.5,y-0.25,str(i),ha="center",fontsize=9,color="#888")
def save(name, V, hl=(), red=(), title=None):
    fig=plt.figure(figsize=(9,4.6)); ax=fig.add_axes([0,0.22,1,0.72]); tree(ax,V,hl,red)
    ax2=fig.add_axes([0.05,0.02,0.9,0.16]); arr(ax2,V,0,hl); ax2.set_xlim(0,max(len(V)-1,11)); ax2.set_ylim(-0.4,0.9); ax2.axis("off")
    if title: fig.suptitle(title,fontsize=13)
    fig.savefig(OUT+name,dpi=110,facecolor="white"); plt.close(fig)
if __name__=="__main__":
    S=[0,300,250,90,160,120,40,60,130,18,22,70]
    save("06-kopiec-slajd.png",S,title="Max-kopiec z wykładu: drzewo i tablica V[1..11]")
    save("06-insert150-a.png",S+[150],hl=(12,),title="Insert(150): krok 1 — dopisz na koniec, V[12]=150")
    save("06-insert150-b.png",[0,300,250,150,160,120,90,60,130,18,22,70,40],hl=(3,),title="Insert(150): po 2 zamianach (12↔6, 6↔3); 150 ≤ 300 → stop")
    save("06-takemax.png",[0,250,160,150,130,120,90,60,40,18,22,70],hl=(8,),title="TakeMax() → 300; 40 zszedł w dół: 1→2→4→8")
    F=[0,987,610,377,233,144,89,55,34,21,13,8,5,3,2,1,1]
    save("06-egz-fib.png",F,title="Egzamin 2024 z6: kopiec po wstawieniu Fibonacciego malejąco (nic się nie zamienia)")
    save("06-rosnaco7.png",[0,7,4,6,1,3,2,5],title="Kopiec po wstawieniu 1,2,...,7")
