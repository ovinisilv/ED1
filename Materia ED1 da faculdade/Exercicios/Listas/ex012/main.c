#include <stdlib.h>
#include <stdio.h>

typedef struct nodo{
    int valor;
    struct nodo *prox;
    struct nodo *ant;
}nodo;


nodo* insere_inicio(nodo *plista, int x){
    nodo *novo = malloc(sizeof(nodo));
    novo->valor = x;
    novo->ant = NULL;
    novo->prox = plista;


    if(plista)
    plista->ant = novo;

        return novo;
}

nodo* insere_fim(nodo *plista, int x){
    nodo *novo = malloc(sizeof(nodo));
    nodo *aux = plista;

    novo->valor = x;
    novo->prox = NULL;

    if(plista == NULL){
        return novo;
    }

    else{
        while(aux->prox)
            aux=aux->prox;
        aux->prox = novo;
        novo->ant = aux;
        return plista;
        
    }

    
}

nodo* insere_posicao(nodo *plista, int x, int anterior){
    nodo *aux = plista;
    nodo *novo = malloc(sizeof(nodo));
    novo->valor = x;

    while(aux && aux->valor != anterior)
        aux = aux->prox;
    if(aux == NULL){
        return plista;
    }
    
    novo->prox = aux->prox;
    novo->ant = aux;
    aux->prox = novo;
    
if(novo->prox){
    novo->prox->ant = novo;
}

    
return plista;

}

nodo *apagalista(nodo *plista){
    nodo *aux = malloc(sizeof(nodo));

    while(aux){
        aux = plista;
        aux = aux->prox;
        return NULL;
    }


}


nodo *removeinicio(nodo *plista){
    nodo *aux = malloc(sizeof(nodo));
    if(plista == NULL){
        printf("Lista ja vazia");
        return NULL;
    }
    nodo *remover = plista; //no antigo inicio
    aux = plista->prox; //novo inicio
    free(remover); //libera inicio
    return aux;
}



nodo *removefim(nodo *plista){
    nodo *aux = plista;
    nodo *anterior = NULL;

    while(aux->prox){
        anterior = aux;
    aux = aux->prox;
    }

    anterior->prox = NULL;
    free(aux);
    return plista;
}


void mostra(nodo *plista){
    nodo *aux = plista;

    while(aux != NULL){
        printf("%d -> ", aux->valor);
        aux = aux->prox;
    }
}



void busca(nodo *plista, int z){
    nodo *aux = plista;

    while(aux && aux->valor != z)
        aux = aux->prox;
    

        if(aux == NULL){
            printf("\n valor %d nao existe \n", z);
        }
        else{
            printf("\n valor %d existe \n", z);
    }

}

nodo *clonar(nodo *plista){
        nodo *novoinicio = NULL;
        nodo *auxnovo = NULL;
        nodo *aux = plista;

    while (aux) {
        nodo *novo = malloc(sizeof(nodo));
        novo->valor = aux->valor;
        novo->prox = NULL;
        novo->ant = auxnovo;

        if (auxnovo)
            auxnovo->prox = novo;
        else
            novoinicio = novo;

        auxnovo = novo;
        aux = aux->prox;
    }

    
return novoinicio;
}



void contagem(nodo *plista){
    nodo *aux = plista;
    int i = 0;

    while(aux){
        i++;
        aux = aux->prox;
    }

    printf("\nexistem %d nos \n", i);

}



int main(void){
    nodo *lista = malloc(sizeof(nodo));
    nodo *lista2 = malloc(sizeof(nodo));
    lista = NULL;
    lista2 = NULL;

    lista = insere_inicio(lista, 10);
    lista = insere_inicio(lista, 20);
    lista = insere_inicio(lista, 30);
    lista = insere_fim(lista, 25);
    lista = insere_posicao(lista, 23, 20);

    lista = removeinicio(lista);
    lista = removefim(lista);
    //mostra(lista);
    //busca(lista, 20);

    //lista2 = clonar(lista);
    //mostra(lista2);
    lista = apagalista(lista);
    contagem(lista);



    return 0;
}