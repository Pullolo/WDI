#include <stdio.h>
int main(void) {
    char msg[100];
    fgets(msg, 100, stdin);
    printf("%s\n", msg);
    return 0; }
