#include <stdio.h>
#include <stdlib.h>
#include <time.h>

//funcao rand(), seguida de porcentagem e do valor que pretende ter de intervalo


//funcao busca para pesquisa sequencial
void busca(int v[10], int x) {
    int i, achei = 0;
    for (i = 0; i < 10; i++) {
        if (v[i] == x) {
            achei = 1;
        }
    }
    if (achei == 1) {
        printf("Valor encontrado ");
    }
    else
        printf("Valor nao encontrado");
}

int main() {

   //ex: rand() % 100;
    srand(time(NULL));
    int vetor[5];

    //preenchendo vetor com valor aleatorio
        for (int i = 0; i < 10; i++) {
            vetor[i] = rand() % 100;
        }
    //mostrando esses valores do vetor

        for (int i = 0; i < 10; i++) {
            printf("%i\n", vetor[i]);
        }
    //funcao srand garante que os valores gerados sejam aleatorios de fato a cada nova execucao



        //Pesquisa sequencial

    int vetor2[10] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
    int a;

    printf("Digite um número para pesquisar no vetor: \n ");
    scanf("%d", &a);
    busca(vetor2, a);

    return 0;
}