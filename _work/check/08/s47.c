#include <stdio.h>
int main(){
    float x= 6.626*10-34;
    printf("%f\n", x);
    float z= 6.626e-34;
    printf("%g\n", z);
    printf("%f\n", z);
    double d = 6.626e-34;
    printf("%g %e\n", d, d);
}
