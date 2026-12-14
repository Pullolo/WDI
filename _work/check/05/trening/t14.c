#include <stdio.h>
int main(){ int x, sum = 0, cnt = 0;
  while (scanf("%d", &x) == 1){
    if (x < 0) break;
    sum += x; cnt++; }
  printf("%d %d\n", sum, cnt); return 0; }
