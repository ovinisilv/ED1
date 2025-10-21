#include <stdlib.h>
#include <stdio.h>

int **criaMatriz(int h, int w) {

int **m = (int **) malloc(h *sizeof(int *));
for (int i = 0; i < h; i++) {
    m[i] = (int *)calloc(w, sizeof(int));
}

    return m;
}

void liberaMatriz(int **m, int h, int w) {
    (void)w;
    for (int i = 0; i < h; i++) {
        free(m[i]);
    }
    free(m);

}

void mostra(int **m, int h, int w) {

    for (int i = 0; i < h; i++) {
    for (int j = 0; j < w; j++) {
        printf("%d ", m[i][j]);
    }
        printf("\n");
    }
}

int main(void) {
    int h = 3, w = 4;
    int **mat = criaMatriz(h, w);

    mat[1][2] = 7;
    mat[2][3] = 9;

    mostra(mat, h, w);

    return 0;
}