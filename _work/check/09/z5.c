#include <stdio.h>
int main(){
    char s[] = "C3PO";
    int i, sum = 0;
    for (i = 0; s[i] != '\0'; i++)
        if (s[i] >= '0' && s[i] <= '9')
            sum += s[i] - '0';
        else
            s[i] = s[i] + 32;
    printf("%s %d\n", s, sum);
    return 0; }
