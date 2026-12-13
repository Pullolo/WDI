/* MinGW nie ma POSIX-owego getline — prosta zastępcza wersja tylko do sprawdzenia programu ze slajdu */
#include <stdio.h>
#include <stdlib.h>
static long long my_getline(char **p, size_t *n, FILE *f){
    size_t i = 0; int c;
    if (*p == NULL || *n == 0) { *n = 128; *p = malloc(*n); }
    while ((c = fgetc(f)) != EOF) {
        if (i + 2 > *n) { *n *= 2; *p = realloc(*p, *n); }
        (*p)[i++] = (char)c;
        if (c == '\n') break;
    }
    if (i == 0) return -1;
    (*p)[i] = '\0';
    return (long long)i;
}
#define getline my_getline
