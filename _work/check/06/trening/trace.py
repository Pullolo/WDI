import sys
def ins(V,e):
    V.append(e); son=len(V)-1; steps=[]
    while son>=2:
        dad=son//2
        if V[son]<=V[dad]: steps.append(f"V[{son}]={V[son]}<=V[{dad}]={V[dad]} stop"); break
        steps.append(f"V[{son}]={V[son]}>V[{dad}]={V[dad]} zamiana"); V[son],V[dad]=V[dad],V[son]; son=dad
    return steps
for seq in [[3,1,4,1,5,9,2,6],[1,2,3,4,5,6,7],[5,3,8,1,9,2],[7,7,8,8,9,9],[4,10,3,5,1],[1,1,2,3,5,8]]:
    V=[0]; print("==",seq)
    for e in seq:
        st=ins(V,e); print(f" ins {e}: {len(st)} por. | "+"; ".join(st)+f" | {V[1:]}")
