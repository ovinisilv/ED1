#include <stdlib.h>
#include <stdio.h>
#include <locale.h>
#include <string.h>

int main() {
    setlocale (LC_ALL, "Portuguese");

    int nota[5]; //Vetor de notas1
    int nota2[5]; //Vetor de notas2
    int nota3[5]; //Vetor de notas3

    float teste[15];


    char nome[10][50]; //Vetor de Nomes
    //Assim declara um vetor de string em C
    //10 é a quantidade de nomes e 50 é a quantidade de carácteres desses nomes.



    //Preenchimento manual do vetor com valores fixos
    nota[0] = 80;
    nota[1] = 55;
    nota[2] = 10;
    nota[3] = 20;
    nota[4] = 30;

    //Preenchimento do valor do vetor com dados inseridos pelo usuário
    scanf("%d", &nota2[0]);
    scanf("%d", &nota2[1]);
    scanf("%d", &nota2[2]);
    scanf("%d", &nota2[3]);
    scanf("%d", &nota2[4]);


    //Mostrando vetor na tela
    printf("%d", nota2[0]);
    printf("%d", nota2[1]);
    printf("%d", nota2[2]);
    printf("%d", nota2[3]);
    printf("%d", nota2[4]);


    //Preenchendo vetor com Laço de Repetição com dados inseridos pelo usuário
    for (int i = 0; i < 5; i++) {
        scanf("%d", &nota3[i]);
    }  //Esse for determina uma nova posição a cada loop rodado


    //Laço para mostar o vetor na tela
    for (int i = 0; i < 5; i++) {
        printf("%d", nota[i]);
    }




    //Preenchendo e mostrando o Vetor de Nomes e Notas
    char nome2[10][50];
    int nota4[10];

    for (int i =0; i < 10; i++) {
        scanf("%s", &nome[i]);
        scanf("%i", &nota[i]);

    }

    for (int i = 0; i < 10; i++) {
        printf("%s tirou nota %i", nome[i], nota[i]);
    }


    return 0;
}