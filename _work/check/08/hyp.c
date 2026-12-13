#include <stdio.h>
#include <math.h>
#define A 3e-200
#define B 4e-200
#define C 1e200
int main (){
    double m;
    m= C*sqrt(A*A + B*B);
    printf("m= %g\n",m);
    m= C*A*sqrt(1 + (B/A)*(B/A));
    printf("m= %g\n",m);
    printf("A*A= %g  B/A= %g\n", A*A, B/A);
    return(0);
}
