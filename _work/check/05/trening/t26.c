#include <stdio.h>
int main(){ int a = 0, b = 0, n, s = 0;
  while ((n = scanf("%d %d", &a, &b)) == 2)
     s += a * b;
  printf("%d %d\n", s, n); return 0; }
