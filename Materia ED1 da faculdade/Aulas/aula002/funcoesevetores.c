#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <stdbool.h>

//Tipos de função
// Void: Não retorna valor
//char : retorna caracter
//int: retorna inteiro
//float: retorna real
//bool: retorna true ou false

//Sintaxe
//tipoFuncao nomeFuncao (Parametros)
//ex:
//float calculaMedia(int nota1, int nota2)

//funcao void, sem valor e sem retorno
void ola() {
    printf("Oi dev!\n");
}

//funcao com parametro e sem retorno
void quadrado(int x) {
    printf("%d\n", x*x);
}

//funcao com parametro e sem retorno

void boasVindas(char n[30]) {
    printf("Bem vindo %s \n", n);
}

//funcao com parametro e com retorno
int somar(int n1, int n2) {
    int s = n1 + n2;
    return s;
}

int multiplica(int a, int b) {
    int z = a *b;
    return z;
}


//Função que retorna true or false
bool maior(int x, int y) {
    if (x>y)
        return true;
    else
        return false;
}

//Funcao que retorna float
float media(float n1, float n2) {
    return (n1+n2)/2;
}

//Funcao com vetor como parametro
void mostraVetor(int vetor[5]) {
    for (int i = 0; i < 5; i++) {
        printf("%d\n", vetor[i]);
    }
}


int main () {

    ola(); //chamada da função void

    quadrado(5); //chamada da função com parametro e sem retorno

    char nome[30];
    strcpy(nome, "Vinicius Lindo");


    boasVindas(nome); //chamada da função com parametro e sem retorno


    printf("%i\n",somar(5, 6)); //chamada da função do tipo inteiro nome de soma e parametros dentro tem um printf

    printf("%i\n", multiplica(7, 8)); //chamada da função do tipo inteiro nome de multiplica e parametros dentro tem um printf





    //Chamda da função que compara
        int a = 999;
    int b = 600;
    if (maior(a, b))
        printf("%d maior que %d\n", a,b);
    else
        printf("%d maior que %d\n", b,a);

    //chamada função com tipo float

    float nota1 = 100;
    float nota2 = 50;

    float m = media(nota1, nota2);
    printf("%.1f\n", m);


    //chamada função mostra vetor
    int vet[5];
    for (int i =0; i<5; i++) {
        printf("Digite um número: \n");
        scanf("%d", &vet[i]);
    }
    mostraVetor(vet);

    return 0;
}