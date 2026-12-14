#include <stdio.h>
struct Elem {int Id; int Pts; int Age;};
typedef struct Elem Gracz;
int main(){ int j;
  Gracz G[] = { 1, 50, 20,  2, 90, 30,  3, 80, 16,  4, 70, 14 };
  for (j = 0; !(G[j].Pts / G[j].Age >= 5); j++)
     ;
  printf("%d\n", G[j].Id); return 0; }
