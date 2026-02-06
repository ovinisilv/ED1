#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main() {

    int vetor[19];
    for (int i = 0; i < 19; i++) {
        vetor[i] = i + 1;
    }

    int valor;
    scanf("%i", &valor);


    int encontrado = 0;
for (int i = 0; i < 19; i++) {
    if (valor == vetor[i]) {
        encontrado = 1;
    }
}
    if (encontrado) {
        printf("O vetor tem esse numero\n");
    } else {
        printf("O vetor nao tem essa bosta");
    }

    return 0;
}