#include <stdio.h>
int main(void){ int s = 0, k = 0;
  for (int i = 1; i <= 10; i += 3){ s += i; k++; }
  printf("%d %d\n", s, k); return 0; }
