#include <stdio.h>
#include <math.h>
#define A 6e-170
#define B 8e-170
#define C 1e170
int main (){
    double m;
    m= C*sqrt(A*A + B*B);
    printf("m= %g\n",m);
    m= C*A*sqrt(1 + (B/A)*(B/A));
    printf("m= %g\n",m);
    return(0);
}
