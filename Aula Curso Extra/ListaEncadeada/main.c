/*
    Diferença Lista e Fila:

- Lista: Genérica, não tem definições
    Inserir no início, meio, fi
    Inserir ordenada
    Remover no inicio meio fim
    Busca

- Fila: Remoção no Início, Inserção no final
 */
#include <stdlib.h>
#include <stdio.h>
#include <string.h>


typedef struct no {
    int valor;
    struct no *prox;
}No;


typedef struct{
    No *inicio;
    int tam;
}Lista;
//procedimento para inserir no início de um lista encadeada


//endereço **
//conteudo *
void inserir_no_inicio(No **lista, int num) {
    No *novo = malloc(sizeof(No));
    if (novo) {
        novo->valor = num;
        novo->prox = *lista;
        *lista = novo;
    }
    else
        printf("Erro ao alocar memória");
}


//procedimento para inserir no fim de uma lista encadeada
void inserir_no_fim(No **lista, int num) {
    No *aux, *novo = malloc(sizeof(No));
    if (novo) {
        novo->valor = num;
        novo->prox = NULL;

        if (*lista == NULL) {
            *lista = novo;
        }
        else {
            aux = *lista;
            while (aux->prox) {
                aux = aux->prox;
                aux->prox = novo;
                
                
            }
        }
    }
    else
        printf("Erro ao alocar memória");

}

//procedimento para inserir no meio de uma lista encadeada

void inserir_no_meio(No **lista, int num, int ant) {
No *novo, *aux = malloc(sizeof(No));
    if (novo) {
        novo->valor = num;
       //a lista tá vazia??
        if (*lista == NULL) {
            novo->prox == NULL;
            *lista = novo;
        }
        else {
            aux = *lista;
        while (aux->valor != ant && aux->prox) {
            aux = aux->prox;
            novo->prox = aux->prox;
            aux->prox = novo;
            }

        }
    } else {
        printf("Erro ao alocar memória");
    }

}


void imprimir (No *no){
    printf("\nLista: ");
    while(no){
        printf("%d ", no->valor);
        no = no->prox;
    }
    printf("\n\n");
}

#include <stdlib.h>
#include <stdio.h>


int main(void) {
    int opcao, valor, anterior;
    No *lista = NULL;

    do{
        printf("\n 0 - Sair \n 1 - InserirI \n 2-InserirF \n 3 - InserirM \n 4 - Imprimir\n ");
        scanf("%d", &opcao);
        switch(opcao){
            case 1: 
                printf("Digite um valor: ");
                scanf("%d", &valor);
                inserir_no_inicio(&lista, valor);
                break;
            case 2:
                printf("Digite um valor: ");
                scanf("%d", &valor);
                inserir_no_fim(&lista, valor);
                break;
            case 3:
                printf("Digite um valor: ");
                scanf("%d", &valor);
                printf("Digite o valor referencia anterior ao valor desejado: ");
                scanf("%d", &anterior);
                inserir_no_meio(&lista, valor, anterior);
                break;
            case 4:
                imprimir(lista);
                break; 
            default:
            if(opcao != 0)
            printf("Opcao invalida");
        }
    }while(opcao != 0);




    return 0;
}
