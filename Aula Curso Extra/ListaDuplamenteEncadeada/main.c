
#include <stdlib.h>
#include <stdio.h>
#include <string.h>


typedef struct no {
    int valor;
    struct no *prox;
    struct no *anterior;
}No;





//endereço **
//conteudo *
void inserir_no_inicio(No **lista, int num) {
    No *novo = malloc(sizeof(No));

    if (novo) {
        novo->valor = num;
        novo->prox = *lista;
        novo->anterior = NULL;
        if(*lista)
            (*lista)->anterior = novo;

        *lista = novo;
    }
    else
        printf("Erro ao alocar memória");
}


void inserir_no_fim(No **lista, int num) {
    No *aux, *novo = malloc(sizeof(No));
    if (novo) {
        novo->valor = num;
        novo->prox = NULL;

        if (*lista == NULL) {
            *lista = novo;
            novo->anterior = NULL;
        }
        else {
            aux = *lista;
            while (aux->prox) 
                aux = aux->prox;
            aux->prox = novo;
            novo->anterior = aux;
        }
    }
    else
        printf("Erro ao alocar memória");

}



void inserir_no_meio(No **lista, int num, int ant) {
No *novo, *aux = malloc(sizeof(No));
    if (novo) {
        novo->valor = num;

       //a lista tá vazia??
        if (*lista == NULL) {
            novo->prox = NULL;
            novo->anterior = NULL;
            *lista = novo;
        }
        else {
            aux = *lista;
        while (aux->valor != ant && aux->prox) 
            aux = aux->prox;
        novo->prox = aux->prox;
        aux->prox->anterior = novo;
        novo->anterior = aux;
        }
    } else {
        printf("Erro ao alocar memória");
    }

}

void inserir_ordenado(No **lista, int num){
No  *aux, *novo = malloc(sizeof(No));
    if(novo){
        novo->valor = num;
        if(*lista == NULL){
            novo->prox = NULL;
            novo->anterior = NULL;
            *lista = novo;
        }
        else if(novo->valor < (*lista)->valor){
            novo->prox = *lista;
            (*lista)->anterior = novo;
            *lista = novo;
        }
        else{
           aux = *lista;
            while(aux->prox && novo->valor > aux->prox->valor)
                aux = aux->prox;
            novo->prox = aux->prox;
            aux->prox->anterior = novo;
            novo->anterior = aux;
            aux->prox = novo;
        }
    }
    else
    printf("Erro ao alocar memória \n");

}


void copiar_lista(No **l, No **C){
    No *aux = *l;
    while(aux){
        inserir_no_inicio(C, aux->valor);
        aux= aux->prox;
    }
}


//Função para remover

No* remover(No **lista, int num){
    No *remover, *aux = NULL;

    if(*lista){
        if((*lista)->valor == num){
            remover = *lista;
            *lista = remover->prox;
            if(*lista){
            (*lista)->anterior = NULL;
            }
        }
        else{
            aux = *lista;
            while(aux->prox && aux->prox->valor != num)
                aux = aux->prox;
            if(aux->prox){
                remover = aux->prox;
                aux->prox = remover->prox;
                if(aux->prox)
                    aux->prox->anterior = aux;
            }
            
        }
    }
    return remover;
}



No* buscar(No **lista, int num){
    No *aux, *no = NULL;
    aux = *lista;

    while(aux && aux->valor != num)
        aux = aux->prox;
    if(aux)
        no = aux;

    return no;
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
    No *lista, *remove, *A, *B, *C;
    A = NULL;
    B = NULL;
    C = NULL;

    do{
        printf("\n 0 - Sair \n 1 - InserirI \n 2-InserirF \n 3 - InserirM \n 4- Inserir O \n 5- Remover \n 6  Imprimir\n 7- Buscar \n 8- Copiar\n ");
        scanf("%d", &opcao);
        switch(opcao){
            case 1: 
                printf("Digite um valor para inserir na lista A: ");
                scanf("%d", &valor);
                inserir_no_inicio(&A, valor);
                printf("Digite um valor para inserir na lista B: ");
                scanf("%d", &valor);
                inserir_no_inicio(&B, valor);
                break;
            case 2:
                printf("Digite um valor: ");
                scanf("%d", &valor);
                inserir_no_fim(&A, valor);
                break;
            case 3:
                printf("Digite um valor: ");
                scanf("%d", &valor);
                printf("Digite o valor referencia anterior ao valor desejado: ");
                scanf("%d", &anterior);
                inserir_no_meio(&B, valor, anterior);
                break;
            case 4:
            printf("Digite um valor: ");
            scanf("%d", &valor);
            inserir_ordenado(&A, valor);
            break;

            case 5:
                printf("Digite um valor: ");
                scanf("%d", &valor);
                remove = remover(&C, valor);
                if(remove){
                    printf("Elemento a ser removido: %d", remove->valor);
                    free(remove);
                }
                break;
             case 6:
                printf("\nLista A: \n");
                imprimir(A);
                printf("\nLista B: \n");
                imprimir(B);
                printf("\nLista C: \n");
                imprimir(C);
                break; 
                case 7:
                printf("Digite um valor: ");
                scanf("%d", &valor);
                remove = buscar(&C, valor);
                if(remove){
                    printf("Elemento encontrado: %d\n", remove->valor);
                }
                else
                printf("Elemento não encontrado! \n");
                break;

                case 8:
                    copiar_lista(&A, &C);
                    copiar_lista(&B, &C);
                break;
            default:
            if(opcao != 0)
            printf("Opcao invalida");
        }
    }while(opcao != 0);




    return 0;
}
