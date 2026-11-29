#include <stdio.h>

int main() {
    //Programa de Xadres
    int i = 1;

    //Movimento da torre (5 casas para a direita)
    printf("\nMovimento da Torre\n");
    for (i = 0; i < 5; i++){
        printf("Direita\n");
    }

    //Movimento do bispo (5 casas para a diagonal)
    printf("\nMovimento do Bispo\n");
    for (i = 0; i < 5; i++){
        printf("Cima\n");
        printf("Direita\n");
    }

    //Movimento do bispo (5 casas para a diagonal)
    printf("\nMovimento da rainha\n");
    for (i = 0; i < 8; i++){
        printf("Esquerda\n");
    }



    //Movimento do cavalo
   
    printf("\nMovimento do Cavalo\n");
   do {
    for(i = 0; i<=1; i++){
        printf("Cima \n");
    }
    printf("Direita \n");
   } while (0); // do/while executa este bloco exatamente uma vez.
   
    return 0;
}
