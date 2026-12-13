#include <stdio.h>
int main(){
    float x; double y;
    printf("%d, %d\n", (int)sizeof x, (int)sizeof y);
    union Point1{ float x; float y; };
    struct Point2{ float x; float y; };
    union Point1 a; struct Point2 b;
    printf("%d\n", (int)sizeof (float));
    printf("%d, %d\n", (int)sizeof a, (int)sizeof b);
}
