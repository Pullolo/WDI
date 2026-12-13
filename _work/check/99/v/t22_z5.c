#include <stdio.h>
int mem[]={-1, -1,
         2, 3, 4,
         3, 4, 5, 6,
         -4, 0, 0, 0, 0};
int f(int s){
    int adr= 0, r;
    while (adr < sizeof mem){
          r= mem[adr];
          if (r < 0)
               r= -r;
          else if (r >= s)
               return adr;
          adr+= r + 1; }
    return -1; }
int main(){
    printf("%d\n", f(3));
    printf("sizeof mem = %d, f(1..6) = %d %d %d %d %d %d\n", (int)sizeof mem, f(1), f(2), f(3), f(4), f(5), f(6));}
