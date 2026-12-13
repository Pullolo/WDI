#include <stdio.h>
struct Person {int Born;
               int Cash;
              };
typedef struct Person Men;
typedef int Natural;
int main(void){
    struct Person Einstein;
    Einstein.Born= 1879;
    printf("%d\n", Einstein.Born);
    Men a, b;
    a.Born = 1879; a.Cash = 100;
    b = a;            /* kopiuje caly rekord */
    b.Born = 2000;
    printf("a.Born=%d b.Born=%d\n", a.Born, b.Born);
    Natural x = 5, y = 7;
    printf("%d\n", x + y);
    printf("sizeof(struct Person)=%d\n", (int)sizeof(struct Person));
    return 0; }
