#include <stdio.h>
#include <stdlib.h>
/*
2. Encapsule a lista em uma struct lista. Dentro da struct lista haverá um ponteiro para o início da lista, um para o fim e um inteiro com o número de elementos presentes:

typedef struct{
  node* inicio;
  node* fim;
  int tamanho;
}lista;

Reescreva todas as funções para que, ao invés de node, recebam lista como argumentos. Crie uma função lista* crialista(). O usuário (main) não poderá mais conhecer a struct node, mas operar apenas com lista e o tipo de seus dados.


insereInicio(lista* l, int valor)

insereFim(lista* l, int valor)

mostra(lista* l)

apagaLista(lista* l)


*/

struct node{ // Criação de struct node (novo tipo)
    int info;   // struct possui campo inteiro chamado "dado"
    struct node* prox; // struct possui campo ponteiro para o próprio tipo chamado "prox"
};
typedef struct node node;


typedef struct lista{
    node *inicio;
     node *fim;
    int tamanho;
}lista;

lista *crialista(){

        lista *l = (lista*)malloc(sizeof(lista));

        l->inicio = NULL;
        l->fim = NULL;
        l->tamanho = 0;

return l;
    
}

void insere_inicio(lista* l, int valor){
    node *novo = (node*) malloc(sizeof(node));

    novo->info = valor;
    novo->prox = l->inicio;
    l->inicio = novo;

    if(l->fim == NULL){
        l->fim = novo;
    }


}


void insere_fim(lista *l, int valor){



}


void mostra(lista* l){
    node *aux = l->inicio;
    printf("ptr_inicio ->");
    while (aux != NULL) {
        printf("[%d] -> ", aux->info);
        aux= aux->prox;
    }
    printf("NULL\n");
    printf("Tamanho: %d\n", l->tamanho);
}

void apagalista(lista *l){

}

int main(void){
    lista *plista = crialista();
    printf("Lista criada com sucesso!\n" );
    insere_inicio(plista, 10);
    mostra(plista);
    return 0;
}