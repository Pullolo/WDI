#include <stdio.h>
int length(int n, int b){
     // number of digits of n in base b
     // n, b are natural numbers; b > 1
     int L;
     L= 1;
     while (n > b-1){
        n /= b;
        L+= 1; }
     return L; }
int lengthR(int n, int b){
     if (n < b) return 1;
     return 1 + lengthR(n / b, b); }
int main(){
     int digits;
     digits= length(65, 10);
     printf("%d\n", digits);
     digits= length(65,  8);
     printf("%d\n", digits);
     printf("%d %d %d\n", lengthR(65,10), lengthR(65,8), lengthR(65,2));}
