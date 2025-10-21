#include <stdlib.h>
#include <stdio.h>
#include <string.h>


typedef struct{

    int hora;
    int minuto;
    char desc[100];
}Evento;



void listaproximos(const Evento *evs, int n, int agorah, int agora_m) {
    printf("Próximos eventos a partir de %02d:%02d:\n", agorah, agora_m);
    int achou = 0;

    for (int i = 0; i < n; i++) {
        // Se o evento ainda vai acontecer
        if (evs[i].hora > agorah || (evs[i].hora == agorah && evs[i].minuto >= agora_m)) {
            printf("%02d:%02d - %s\n", evs[i].hora, evs[i].minuto, evs[i].desc);
            achou = 1;
        }
    }

}
int main() {

    Evento eventos[10];

    // Preenchendo os eventos manualmente (pode ser via scanf também)
    strcpy(eventos[0].desc, "Café da manhã");
    eventos[0].hora = 8; eventos[0].minuto = 30;

    strcpy(eventos[1].desc, "Reunião de trabalho");
    eventos[1].hora = 10; eventos[1].minuto = 0;

    strcpy(eventos[2].desc, "Almoço");
    eventos[2].hora = 12; eventos[2].minuto = 30;

    strcpy(eventos[3].desc, "Aula de programação");
    eventos[3].hora = 14; eventos[3].minuto = 0;

    strcpy(eventos[4].desc, "Academia");
    eventos[4].hora = 18; eventos[4].minuto = 0;

    // Para simplicidade, os outros eventos ficam vazios
    int n = 5; // número real de eventos cadastrados

    int agorah = 13, agora_m = 0; // horário atual
    listaproximos(eventos, n, agorah, agora_m);



    return 0;
}