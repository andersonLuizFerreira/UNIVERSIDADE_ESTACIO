#include <stdio.h>

void loopRecursivoTorre(int qte_movimentos)
{
    if (qte_movimentos > 0)
    {
        printf("Direita\n");
        loopRecursivoTorre(qte_movimentos - 1);
    }
}
void loopRecursivoBispo(int qte_movimentos)
{
    int horizontal = 0, vertical;

    for (vertical = 0; vertical < qte_movimentos; vertical++)
    {
        printf("Cima\n");

        do
        {
            printf("Direita\n");
        } while (horizontal > 0);
    }
}

void loopRecursivoRainha(int qte_movimentos)
{
    if (qte_movimentos > 0)
    {
        printf("Esquerda\n");

        loopRecursivoRainha(qte_movimentos - 1);
    }
}
int main()
{
    int i;
    // Programa de Xadres
    printf("\nMovimento da torre\n");
    loopRecursivoTorre(5);

    printf("\nMovimento do bispo\n");
    loopRecursivoBispo(5);

    printf("\nMovimento da Rainha\n");
    loopRecursivoRainha(8);

    // Movimento do cavalo

    printf("\nMovimento do Cavalo\n");
    for (i = 1; i < 3; i++)
    {
        printf("Cima \n");
        if (i > 1){
            printf("Direita \n");
        }       
    }
    return 0;
}
