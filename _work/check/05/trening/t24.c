#include <stdio.h>
int r(int n){ if (n == 0) return 0;
  printf("%d ", n); return 1 + r(n-1) + r(n-1); }
int main(){ int k = r(3); printf("| %d\n", k); return 0; }
