#include <stdio.h>
int main(){
    int  t;
    char last;
    while ((t = getchar()) != EOF)
        last= (char)t;
    putchar(last);
    putchar('\n'); }
