#include <stdio.h>
#include <string.h>
int main(){
    char t[] = "Ala ma kota";
    char u[20] = "Go";
    printf("%d %d ", (int)strlen(t), (int)sizeof t);
    printf("%d %d\n", (int)strlen(u), (int)sizeof u);
    return 0; }
