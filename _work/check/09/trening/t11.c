#include <stdio.h>
int main(){
  int t, s = 0;
  while ((t = getchar()) != EOF)
    if (t >= '0' && t <= '9') s = s + (t - '0');
  printf("%d\n", s);
  return 0; }
