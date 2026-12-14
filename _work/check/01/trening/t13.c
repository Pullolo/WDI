#include <stdio.h>
int main(void){ int a=2, b=3, c=0;
  printf("%d %d %d\n", a>b || b>c && c, a<b && !c, a+b>4 == 1); return 0; }
