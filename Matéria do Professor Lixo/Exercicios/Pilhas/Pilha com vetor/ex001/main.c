#include <stdlib.h>
#include <stdio.h>

typedef struct {
    int itens[5];
    int topo;
}pilha;

void inicializa(pilha *p){
    p->topo = -1;
}

int vazia(pilha *p){
   return p->topo == -1;
}

int cheia(pilha *p){
    return p->topo == 5 -1;

}

void empilhar(pilha *p, int valor){
    if(cheia(p)){
        printf("Erro: pilha cheia\n");
        return;
    }
    p->topo++;
    p->itens[p->topo] = valor;
    printf("Empilhado: %d\n", valor);
}

int desempilhar(pilha *p){
    if (vazia(p)){
        printf("Erro, pilha vazia\n");
        return -1;
    }
    int valor = p->itens[p->topo];
    p->topo--;
    printf("Desempilhado: %d\n", valor);
    return valor;

}

void mostrar(pilha *p){
    if(vazia(p)){
        printf("pilha vazia");
        return;
    }
    printf("Pilha atual: ");
    for(int i = 0; i <= p->topo; i++){
        printf("%d ", p->itens[i]);
    }
    printf("\n");

}



int main(void){
    pilha *p = malloc(sizeof(pilha));
    inicializa(p);

    empilhar(p, 10);
    empilhar(p, 20);
    empilhar(p, 30);
    mostrar(p);

    desempilhar(p);
    mostrar(p);


    return 0;
}