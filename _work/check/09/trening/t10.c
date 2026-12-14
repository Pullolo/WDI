#include <stdio.h>
int main(){
  int t, n = 0;
  while ((t = getchar()) != EOF)
    if ('A' <= t && t <= 'Z') n++;
  printf("%d\n", n);
  return 0; }
