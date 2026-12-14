#include <stdio.h>
int f(int a, int b){
  while (b > 0){
    a = a*10 + b%10;
    b /= 10;
  }
  return a; }
int main(void){ printf("%d %d\n", f(0, 1230), f(5, 46)); return 0; }
