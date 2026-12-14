#include <stdio.h>
int main(void){
  int t[] = {4, 1, 3, 0, 2};
  int i = 0, k = 0;
  while (t[i] != 0){
    i = t[i];
    k++;
  }
  printf("%d %d\n", k, i);
  return 0; }
