#include <stdlib.h>
#include <stdio.h>

typedef struct nodo{
    int info;
    struct nodo *prox;
}nodo;

typedef struct pilha{
    struct nodo *topo;
}pilha;

pilha* criapilha() {
    pilha *p = malloc(sizeof(pilha));
    p->topo = NULL;
    return p;
}

nodo *crianodo(int dado){
    nodo *n = malloc(sizeof(nodo));
    n->info = dado;
    n->prox = NULL;
    return n;
}

void push(pilha *ptr, int dado){
    nodo *n = crianodo(dado);
    n->prox = ptr->topo;
    ptr->topo = n;
}

int pop(pilha* ptr){
    if (ptr == NULL) 
        return -2;
    if(ptr->topo == NULL)
        return -1;

    nodo *aux = ptr->topo;
    int val = aux->info;
    ptr->topo = aux->prox;
    free(aux);
    
    return val;
}

int top(pilha* ptr){
    if(ptr==NULL)
        return -2;
    if(ptr->topo == NULL)
        return -1;

    return ptr->topo->info;
}

nodo *removepilhas(pilha** ptpilha){
    while((*ptpilha)->topo) {
        pop(*ptpilha);
    }
    free(*ptpilha);
    *ptpilha = NULL;
    return NULL;
}

void mostrapilha(pilha *ptr) {
    if (!ptr || !ptr->topo) {
        printf("(pilha vazia)\n");
        return;
    }

    pilha *aux = criapilha();

    while (ptr->topo) {
        int v = pop(ptr);
        printf("%d\n", v);
        printf("|\n", v);
        push(aux, v);
    }
    printf("\n");
    printf("\n");

    while (aux->topo) {
        push(ptr, pop(aux));
    }

    free(aux);
}

int main(void){
        pilha *p = malloc(sizeof(nodo));
        p = NULL;
        p = criapilha();

        push(p, 10);
        push(p, 20);
        push(p, 30);


        mostrapilha(p);

        pop(p);

        mostrapilha(p);






    return 0;
}