#include <stdio.h>
struct Person {int Born;
               int Cash;
              };
typedef struct Person Men;
typedef int Natural;
int main(void){
    struct Person Einstein;
    Men Curie;
    Natural x = 5;
    Einstein.Born= 1879;
    Curie.Born= 1867;
    printf("%d %d %d\n", Einstein.Born, Curie.Born, x); }
