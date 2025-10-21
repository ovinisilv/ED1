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

int contador = 0;
    for (int i = 0; i < 19; i++) {
        if (valor == vetor[i]) {
            contador++;
        }
    }
    if (contador == 0) {
        printf("O vetor nao tem essa merda\n");
    } else if (contador == 1) {
        printf("O numero aparece uma vez nessa porra de vetor");
    }
    else {
        printf("O numero aparece %d vezes no vetor\n", contador);
    }


    return 0;
}