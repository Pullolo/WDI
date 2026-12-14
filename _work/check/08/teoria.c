#include <stdio.h>
#include <math.h>
#define N 4
double c(double x){
    double Sum=0, T;
    double num= 1.0;
    double den= 1.0;
    int i;
    for (i=1; i<=N; i++){
        T= num/den;
        Sum+= T;
        num*= -x*x;
        den*= (2*i-1)*(2*i);
    }
    return Sum;}
double Power(double b, int k){
    double res= 1.0;
    int i;
    for (i= 1; i <= k; i++)
        res*= b;
    return res; }
double p1(double x, int n, double a[]){
    double result = 0.0;
    int k;
    for (k= 0; k <= n; k++)
        result += a[k]*Power(x,k);
    return result; }
double p2(double x, int n, double a[ ]){
    if (n == 0) return a[0];
    else return p2(x, n-1, a)*x + a[n];
}
int main(){
    printf("cos(1) N=4: %g  (math: %g)\n", c(1), cos(1.0));
    double a1[]= {0, 0, 0, 0, 0, 0, 0, 0, 1e300};
    double a2[]= {1e300, 0, 0, 0, 0, 0, 0, 0, 0};
    printf("Power: %g  Horner: %g\n", p1(1e-50, 8, a1), p2(1e-50, 8, a2));
    double h[] = {2, -6, 2, -1};
    printf("Horner 2x^3-6x^2+2x-1 dla x=3: %g\n", p2(3, 3, h));
    int a = 7, b = 2;
    printf("%d %g %g\n", a / b, a / 2.0, 1.0 * a / b);
    float f1 = 10.0 / 4; float f2 = 10 / 4;
    printf("%g %g\n", f1, f2);
    float x = 0.1f; double d = 0.1;
    printf("%.10f %.20f\n", x, d);
    printf("%g\n", 1.0/3);
    float s = 0; int i; for (i=0;i<10;i++) s += 0.1f; printf("%.9g %d\n", s, s == 1.0f);
    printf("%g %g\n", 1e308*10, -1e308*10);
    return 0; }
