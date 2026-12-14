#include <stdio.h>
int mem[] = {2, 5, 1, -3, 7, 0, 4, -1, 9, 6};
int f(int s){
  int adr = 0, r;
  while (adr < sizeof mem){
    r = mem[adr];
    if (r < 0)
      r = -r;
    else if (r >= s)
      return adr;
    adr += r + 1; }
  return -1; }
int main(void){ printf("%d %d %d\n", f(4), f(3), (int)sizeof mem); return 0; }
