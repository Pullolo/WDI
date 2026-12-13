#include <stdio.h>
int main(){
    char Text[]="I like PUT";
    int i;
    for (i = 0; i < sizeof Text; i++) printf("%d ", Text[i]);
    printf("\n");
}
