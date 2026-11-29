#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main(void){
    int escolhadojogador, escolhadocomputador;

    srand(time(0));

    printf("*************** Jogo de JOKEYPÔ   *************\n");
    printf("Escolha um número de opção:\n");
    printf("1 - Pedra\n");
    printf("2 - papel\n");
    printf("3 - Tesoura\n");
    if (scanf("%d", &escolhadojogador) != 1) {
        printf("Entrada inválida. Digite um número.\n");
        return 1;
    }

    escolhadocomputador = rand() % 3  +1; //Escolha do computador

    // Uma entrada fora do intervalo encerra o programa sem insultar o usuário.
    if(escolhadojogador < 1 || escolhadojogador > 3){
        printf("Você deve escolher um número entre 1 e 3.\n");
        return 1;
    }

    //Imprime o a opção do jogador e do computador
    switch (escolhadojogador)
    {
    case 1:
        printf("Voce escolheru Pedra - ");
        break;
    case 2: 
        printf("Voce escolheru Papel - ");
        break;
    case 3:
        printf("Voce escolheru Tesoura - ");
        break;
    }

    switch (escolhadocomputador)
    {
        case 1:
            printf(" e o computador Pedra \n");
            break;
        case 2: 
            printf(" e o computador Papel \n");        
            break;
        case 3:
            printf(" e o computador Tesoura \n");
            break;    
    }

    int vencedor = 0; // 0 = empate, 1 = jogador, 2 = computador
    if ((escolhadojogador == 1 && escolhadocomputador == 3) ||
        (escolhadojogador == 2 && escolhadocomputador == 1) ||
        (escolhadojogador == 3 && escolhadocomputador == 2)) {
        vencedor = 1;
    } else if (escolhadojogador != escolhadocomputador) {
        vencedor = 2;
    }


    switch (vencedor)
    {
        case 1:
            printf("VOCE VENCEU!!!!\n");
            break;
        case 2:
            printf("Infelizmente voce perdeu!!!\n");
            break;
        default:
            printf("Houve um empate.\n");
            break;
    }

    printf("**** FIM *********");
    return 0;
}
