#include <stdio.h>
#define MaxSize 100
int V[MaxSize], Last = 0;          /* V[0] nieuzywany; Last = liczba elementow */

void Insert(int e){
    int son, dad, tmp;
    V[++Last] = e;                  /* nowy element na koniec tablicy */
    son = Last;
    while (son > 1){                /* dopoki nie jestesmy w korzeniu */
        dad = son / 2;              /* ojciec: dzielenie calkowite */
        if (V[dad] >= V[son]) break;/* porzadek OK -> koniec */
        tmp = V[dad]; V[dad] = V[son]; V[son] = tmp;
        son = dad;                  /* idziemy pietro wyzej */
    }
}

int TakeMax(void){
    int max = V[1], dad = 1, son, tmp;
    V[1] = V[Last--];               /* ostatni element do korzenia */
    while (2*dad <= Last){          /* dopoki ojciec ma syna */
        son = 2*dad;                /* lewy syn */
        if (son + 1 <= Last && V[son+1] > V[son]) son++;  /* wiekszy syn */
        if (V[dad] >= V[son]) break;
        tmp = V[dad]; V[dad] = V[son]; V[son] = tmp;
        dad = son;                  /* idziemy pietro nizej */
    }
    return max;
}

void show(const char *s){
    int i; printf("%-14s Last=%2d  V:", s, Last);
    for (i = 1; i <= Last; i++) printf(" %d", V[i]);
    printf("\n");
}

int main(void){
    int t[] = {300, 250, 90, 160, 120, 40, 60, 130, 18, 22, 70};
    int i, x;
    for (i = 0; i < 11; i++){ V[i+1] = t[i]; } Last = 11;
    show("start");
    Insert(150);   show("Insert(150)");
    x = TakeMax(); printf("TakeMax -> %d\n", x); show("po TakeMax");
    /* quiz z wykladu 8 */
    Last = 0;
    Insert(1); Insert(1); Insert(2); Insert(3); Insert(5);
    show("quiz");
    printf("V[Last] = %d\n", V[Last]);
    /* heapsort 1 16 2 2 10 */
    Last = 0;
    { int d[] = {1, 16, 2, 2, 10};
      for (i = 0; i < 5; i++){ Insert(d[i]); show("ins"); }
      printf("posortowane:");
      while (Last > 0) printf(" %d", TakeMax());
      printf("\n"); }
    return 0;
}
