#include <stdio.h>
#include <stdlib.h>
typedef struct Ele item;
struct Ele {int   val;
            item *nxt;  };
#define itemSize sizeof(item)
item head= {0, NULL};

void insert(int indx, int v){
    item *elemAdr, *ptr, *tmp;
    elemAdr= malloc(itemSize);
    elemAdr->val= v;
    ptr= &head;
    while(indx > 0 && (*ptr).nxt != NULL){
        ptr= (*ptr).nxt;
        indx-= 1; }
    tmp= (*ptr).nxt;
    (*ptr).nxt= elemAdr;
    (*elemAdr).nxt= tmp;
    return; }

int pop(int indx){
    item *elemAdr, *prev;
    int  value;
    prev= &head;
    elemAdr= head.nxt;
    while(indx > 0 && (*elemAdr).nxt != NULL){
        prev= elemAdr;
        elemAdr= (*elemAdr).nxt;
        indx-= 1; }
    value= (*elemAdr).val;
    (*prev).nxt= (*elemAdr).nxt;
    free(elemAdr);
    return value;  }

void show(void){
    item *p;
    printf("[");
    for (p= head.nxt; p != NULL; p= p->nxt)
        printf("%d%s", p->val, p->nxt ? ", " : "");
    printf("]\n"); }

int main(void){
    insert(0, 5); show();
    insert(0, 7); show();      /* [7, 5] jak na slajdzie */
    insert(1, 9); show();      /* v=9 na indeks 1 -> [7, 9, 5] */
    insert(10, 3); show();     /* indeks za koncem -> na koniec */
    printf("pop(1) = %d\n", pop(1)); show();
    printf("pop(0) = %d\n", pop(0)); show();
    printf("pop(10) = %d\n", pop(10)); show();   /* za koncem -> ostatni */
    return 0; }
