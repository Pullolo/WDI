#include <stdio.h>
int V[100], Last=0, swaps;
void Insert(int e){ int son,dad,t; V[++Last]=e; son=Last;
  while(son>1){dad=son/2; if(V[dad]>=V[son])break; t=V[dad];V[dad]=V[son];V[son]=t; son=dad; swaps++;}}
int main(void){ int i,j,n=16,c=0;
  for(i=0;i<n;i++) for(j=1;j<n;j*=2) c++;
  printf("T2 n=16: %d\n",c);
  /* T13: wstaw 1..12 rosnaco (najgorszy przypadek): zamiany przy ostatnim */
  for(i=1;i<=11;i++) Insert(i*10);
  swaps=0; Insert(1000); printf("zamiany przy 12. elemencie: %d, V[1]=%d\n",swaps,V[1]);
  Last=0; swaps=0; for(i=1;i<=16;i++) Insert(i); printf("suma zamian 1..16: %d\n",swaps);
  /* quiz z wykladu: insert 1,1,2,3,5 -> V[Last] */
  Last=0; Insert(1);Insert(1);Insert(2);Insert(3);Insert(5); printf("quiz V[Last]=%d, V:",V[Last]);
  for(i=1;i<=Last;i++)printf(" %d",V[i]); printf("\n"); return 0;}
