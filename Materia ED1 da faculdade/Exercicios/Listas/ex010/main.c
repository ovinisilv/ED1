#include <stdio.h>
#include <stdlib.h>

struct node{ // Criação de struct node (novo tipo)
    int info;   // struct possui campo inteiro chamado "dado"
    struct node* prox; // struct possui campo ponteiro para o próprio tipo chamado "prox"
};
typedef struct node node; // renomeia "struct node" para apenas "node"

node* insere_inicio(node* lista, int valor){  // função insere recebe ponteiro para node, inteiro e retorna ponteiro para node
    node* aux; // ponteiro para o novo elemento
    aux = (node*)malloc(sizeof(node));  // alocação de memória para a struct
    aux->info = valor;  // atribuição do conteúdo da variável valor para o campo "dado" da nova struct
    aux->prox = lista;  // atribuição do ponteiro da lista como ponteiro "próximo" da nova struct
    return aux;  // devolvo o ponteiro para o novo início da lista
}

void mostra(node* lista){
    if (lista==NULL){printf("Lista vazia!\n");return;} // verifica se a lista está vazia
    node* aux = lista; // inicializa ponteiro auxiliar para o começo da lista
    printf("ptr_inicio->"); 
    while(aux!=NULL){  // repetição até que o ponteiro para o elemento chegue no final da lista
        printf("[%d]->",aux->info); // imprime conteúdo do nodo na tela
        aux = aux->prox; // avança ponteiro para o próximo elemento da lista
    }
    printf("NULL\n"); 
}



node* apaga_lista(node* lista){
    node *aux;
    

    while(lista){
        aux = lista;
        lista = lista->prox;
        free(aux);
    }
        
    

    return NULL;

}


node* insere_fim(node* lista, int valor){ 
    node *novo = malloc(sizeof(node));


    novo->info = valor;
    novo->prox = NULL;

    node  *aux = lista;

    

    while (aux->prox != NULL)
        aux = aux->prox;
    aux->prox = novo;


    return lista;

}


node* insere_posicao(node* lista, int valor, int ant){ 
    node *aux = lista;
    node *novo = malloc(sizeof(node));
    
    novo->info = valor;

  

    while(aux->info != ant && aux != NULL)
        aux = aux->prox;

        novo->prox = aux->prox;
        aux->prox = novo;
        
        


    
    
return lista;

}


int main()
{
    node *plista; // Declara variável plista do tipo "ponteiro para node"
    plista = NULL; // Inicializa ponteiro com o valor "NULL"
    plista = insere_inicio(plista,7);
    plista = insere_inicio(plista,13);
    plista = insere_inicio(plista,29);
    plista = insere_inicio(plista,42); // Invoca a função insere com parâmetros plista e 42, e atribui
                                // o valor de retorno à variável plista
              // Invoca a função mostra, passando como parâmetro o ponteiro

   // plista = insere_fim(plista, 999);

  //  plista = insere_posicao(plista, 777, 29);
    plista = apaga_lista(plista);

    mostra(plista);   




                                // plista
    // plista = apaga_lista(plista);
    
    return 0;
}