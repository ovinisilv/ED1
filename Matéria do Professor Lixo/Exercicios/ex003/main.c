#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int idade;
    char nome[100];
} Pessoa;

// Função que cria uma cópia alocada dinamicamente de um vetor de Pessoa
Pessoa* copiarVetor(Pessoa* vetor, int tamanho) {
    if (vetor == NULL || tamanho <= 0) return NULL;

    Pessoa* copia = malloc(tamanho * sizeof(Pessoa));
    if (copia == NULL) {
        printf("Erro ao alocar memória.\n");
        return NULL;
    }

    for (int i = 0; i < tamanho; i++) {
        copia[i] = vetor[i];  // copia cada struct
    }

    return copia;
}

void programa() {
    int n;
    printf("Quantas pessoas deseja cadastrar? ");
    scanf("%d", &n);

    // Alocando dinamicamente o vetor original
    Pessoa* pessoas = malloc(n * sizeof(Pessoa));
    if (pessoas == NULL) {
        printf("Erro ao alocar memória.\n");
        return;
    }

    // Lendo os dados das pessoas
    for (int i = 0; i < n; i++) {
        printf("Digite o nome da pessoa %d: ", i + 1);
        scanf(" %[^\n]", pessoas[i].nome); // lê até o ENTER
        printf("Digite a idade da pessoa %d: ", i + 1);
        scanf("%d", &pessoas[i].idade);
    }

    // Criando uma cópia do vetor
    Pessoa* copia = copiarVetor(pessoas, n);
    if (copia == NULL) {
        free(pessoas);
        return;
    }

    // Mostrando os dados da cópia
    printf("\nCópia do vetor de pessoas:\n");
    for (int i = 0; i < n; i++) {
        printf("%s tem %d anos\n", copia[i].nome, copia[i].idade);
    }

    // Liberando memória
    free(pessoas);
    free(copia);
}

int main(void) {
    programa();
    return 0;
}
