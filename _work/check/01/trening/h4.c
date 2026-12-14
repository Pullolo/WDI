#include <stdio.h>
int t[6] = {3, 1, 4, 1, 5, 8};
int g(int i){ return t[i] % 2 == 0 ? t[i] / 2 : t[i] * 3; }
int main(void){ int s = 0;
  for (int i = 0; i < 6; i += 2) s += g(i) - g(i+1);
  printf("%d\n", s); return 0; }
