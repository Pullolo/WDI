#include <stdio.h>
int main(void){ int x = -17, k = 0;
  while (x != 0){ x /= 3; k++; printf("[%d] ", x); }
  printf("\n%d\n", k); return 0; }
