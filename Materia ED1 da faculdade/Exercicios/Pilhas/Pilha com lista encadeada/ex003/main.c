#include <stdlib.h>
#include <stdio.h>
typedef struct {
int dia, mes, ano;
}data;

typedef struct {
    char nome[50];
    data data;
}pessoa;

typedef struct no{
    pessoa p;
    struct no *proximo;
}no;

pessoa ler_pessoa() {
    pessoa p;
    
    printf("\n Digite o nome, data de nascimento dd mm aaaa: \n");
    scanf("%49[^\n]%d%d%d", p.nome, &p.data.dia, &p.data.mes, &p.data.ano);
    return p;
}

void imprimir_pessoa(pessoa p) {
    printf("\n Nome : %s\n Data: %2d/%2d/%4d\n", p.nome, p.data.dia, p.data.mes, p.data.ano);

}

//funcao push(empilhar)

no* empilhar(no *topo){
    no *novo = malloc(sizeof(no));
    if(novo){
        novo->p = ler_pessoa();
        novo->proximo = topo;
        return novo;
    }
    else
        printf("Erro ao alocar memoria");
    return NULL;
}


int main(void){

      no *topo = NULL;
    int opcao;

    do {
        printf("\n 0 - sair , n1 = empilhar, n2 = desempilhar, n3 = imprimir\n");
        scanf("%d", &opcao);
        getchar();
        printf("\n opcao = %d", opcao);
  
        switch (opcao)
        {
        case 1:
            topo = empilhar(topo);
            break;
        case 2:

            break;
        case 3:

            break;
        default:
            if(opcao != 0){
                printf("\n opcao invalida\n");
            }
        
        }
    } while (opcao != 0);

}