#include <stdlib.h>
#include <stdio.h>

typedef struct nodo{
    int valor;
    struct nodo *prox;
}nodo;

typedef struct pilha{
    nodo *topo;
}pilha;


int vazia(pilha *p){
    return p->topo == NULL;
}

void push(pilha *p, int x){
    nodo *n = malloc(sizeof(nodo));
    n->valor = x;

    n->prox = p->topo;
    p->topo = n;
}

int pop(pilha *p){
    if(vazia(p))
        return -1;

    nodo *aux = p->topo;
    int valor = aux->valor;

    p->topo = aux->prox;
    free(aux);

    return valor;

}

void mostrar(pilha *p){
    if(vazia(p)){
        printf("lista vazia\n");
        printf("\n");
        return;
    }

    nodo *aux = p->topo;
    while(aux){
        printf("%d\n", aux->valor);
        aux = aux->prox;
    }
    printf("\n");
}


int main(void){
    pilha *pi = malloc(sizeof(pilha));
    pi->topo = NULL;
    
    mostrar(pi);
    
    push(pi, 19);
    push(pi, 229);
    push(pi, 59);
    push(pi, 49);
    mostrar(pi);

    pop(pi);
    pop(pi);
    pop(pi);
    mostrar(pi);

    return 0;
}