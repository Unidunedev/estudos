#include <stdio.h>

int main() {

    float alturaGalho, alcanceEscada, faltaMetros;
    printf("A altura do galho é: ");
      scanf("%f", &alturaGalho);

    printf("O alcance da escada é: ");
      scanf("%f", &alcanceEscada);

    faltaMetros= (alturaGalho-alcanceEscada);
     if(faltaMetros<=0)
    {
        printf("Gato resgatado com sucesso!!");
    }
    else
    {
        printf("ainda faltam %.2f metros para concluir o resgate.", faltaMetros);
    }
    return 0; 
}
