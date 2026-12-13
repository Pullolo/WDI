#include <stdio.h>
int main(){
    float x; int n=0;
    printf("F");
    for(x= 1.0; x > 0.0; x/= 10)
        n++;
    printf("inished\n");
    printf("iteracji: %d\n", n);
    float y=1.0; float last=0; 
    while (y > 0) { last = y; y /= 10; }
    printf("ostatnie niezerowe: %g\n", last);
    return 0;
}
