#include <stdio.h>
#include <string.h>
#include <stdlib.h>

typedef struct {
    int nalunos;
    float *notas;
    float mediaTotal;
}Aluno;

void programa() {
    Aluno a;
    printf("Digite o numero de alunos: \n");
    scanf("%i", &a.nalunos);

    a.notas = (float *)malloc(a.nalunos * sizeof(Aluno));
    a.mediaTotal = 0.0;

    for (int i = 0; i < a.nalunos; i++) {
        printf("Digite a Nota do Aluno %i:\n", i + 1);
        scanf("%f", &a.notas[i]);
        a.mediaTotal += a.notas[i];
    }

    a.mediaTotal /= a.nalunos;

    for (int i = 0; i < a.nalunos; i++) {
        printf("Resultado Aluno %i\n", i + 1);
        printf("Nota: %f\n", a.notas[i]);
        printf("Media Da Turma: %f\n", a.mediaTotal);
        printf("Diferenca Media da Turma para Nota do Aluno: %f\n", a.notas[i] - a.mediaTotal);
    }

    free(a.notas);
}


int main(void) {
    programa();
    return 0;
}