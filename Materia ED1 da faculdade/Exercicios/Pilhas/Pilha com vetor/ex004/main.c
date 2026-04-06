#include <stdio.h>
#include <stdlib.h>

#define MAX 5

typedef struct{
    int itens[MAX];
    int topo;
}pilha;

void inicializa(pilha *p){
        p->topo = -1;
}

int vazia(pilha *p){
    return p->topo == -1;
}

int cheia(pilha *p){
    return p->topo == MAX - 1;
}

void empilhar(pilha *p, int x){
    if(cheia(p))
        return;

    p->topo++;
    p->itens[p->topo] = x;
}

int desempilhar(pilha *p){
    if(vazia(p))
        return;
    int valor = p->itens[p->topo];
    p->topo--;
    return valor;
}

void mostrar(pilha *p){
    for(int i = 0; i <= p->topo; i++){
        printf("%d\n", p->itens[i]);
    }
    printf("\n");
}

int main(void){
    pilha *pi = malloc(sizeof(pilha));
    inicializa(pi);

    empilhar(pi, 32);
    empilhar(pi, 76);
    empilhar(pi, 46);

    mostrar(pi);

    desempilhar(pi);

    mostrar(pi);

    return 0;
}