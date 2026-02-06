#include <stdlib.h>
#include <stdio.h>

typedef struct {
    int w,h,maxval; int **matriz;
}Imagem;

Imagem *criaImagemCinza(int h, int w, int maxval) {
    Imagem *imagem = (Imagem *)malloc(sizeof(Imagem));
    imagem->w = w;
    imagem->h = h;
    imagem->maxval = maxval;

    imagem->matriz = (int **) malloc(h * sizeof(int *));
    for (int i = 0; i < h; i++)
    {
        imagem->matriz[i] = (int *) calloc(w, sizeof(int));
    }
    return imagem;
}

void LiberaImagem(Imagem *img) {
    for (int i = 0; i < img->h; i++)
    free(img->matriz[i]);

    free(img->matriz);
    free(img);
}

int main(void) {

    Imagem *img = criaImagemCinza(100, 100, 255);

    LiberaImagem(img);
    return 0;
}
