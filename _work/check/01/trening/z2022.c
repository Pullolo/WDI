#include <stdio.h>
int mem[]={-1, -1, 2, 3, 4, 3, 4, 5, 6, -4, 0, 0, 0, 0};
int f(int s){ int adr= 0, r;
  while (adr < sizeof mem){ r= mem[adr]; printf("[adr=%d r=%d] ", adr, r);
    if (r < 0) r= -r; else if (r >= s) return adr; adr+= r + 1; }
  return -1; }
int main(){ printf("\n%d %d\n", f(3), (int)sizeof mem);}
