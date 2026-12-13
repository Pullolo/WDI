/* H = heads of cows & hens
   L = legs  of cows & hens
   Given: H and L.
   Find: the number of hens.
*/
#include <stdio.h>
int main(){
    int H, L, r;
    scanf("%d", &H);
    scanf("%d", &L);
    r = 2*H - L/2;
    printf("%d\n", r);
    }
