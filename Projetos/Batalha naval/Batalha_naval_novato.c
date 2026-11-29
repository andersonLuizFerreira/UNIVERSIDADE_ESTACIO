#include <stdio.h>

// Construção do tabuleiro
int tabuleiro[10][10] = {0};
int navioH[2] = {5, 4}; // Coordenadas da ponta do navio horizontal
int navioV[2] = {6, 3}; // Coordenadas da ponta do navio VERTICAL

void mostrar_Tabuleiro()
{
    // Na primeira linha devemos mostrar as letras
    char letra = 'A';

    printf("\t"); // Desloca o cabeçalho de letras uma casa para direita

    // Preenche o cabeçalho
    for (int i = 0; i < 10; i++)
    {
        printf("%c\t", letra);
        letra++;
    }
    printf("\n");

    // Preenche as linhas, colocando o número delas na primeira coluna
    int linha = 0;
    for (linha = 1; linha <= 10; linha++)
    {

        for (int coluna = 0; coluna <= 10; coluna++)
        {
            if (coluna == 0)
                printf("%d\t", linha);
            else
                printf("%d\t", tabuleiro[linha - 1][coluna - 1]);
        }
        printf("\n");
    }
}

int posicionar_navios()
{
    // navio Horizontal
    int linha;
    int coluna;
    for (linha = 0; linha < 10; linha++)
    {
        for (coluna = 0; coluna < 10; coluna++)
        {
            if (linha + 1 == navioH[0] && coluna + 1 == navioH[1])
            {
                // Encontrou a ponta do navioH
                if (coluna + 2 > 9)
                    return 1; // Sai se o navioH ultrapassar do tabuleiro
                if (tabuleiro[linha][coluna] == 0)
                    tabuleiro[linha][coluna] = 3;
                else
                    return 2; // Já existe um navio nessa posicao
                if (tabuleiro[linha][coluna + 1] == 0)
                    tabuleiro[linha][coluna + 1] = 3;
                else
                    return 2; // Já existe um navio nessa posicao
                if (tabuleiro[linha][coluna + 2] == 0)
                    tabuleiro[linha][coluna + 2] = 3;
                else
                    return 2; // Já existe um navio nessa posicao
            }
        }
    }
    for (linha = 0; linha < 10; linha++)
    {
        for (coluna = 0; coluna < 10; coluna++)
        {
            if (linha + 1 == navioV[0] && coluna + 1 == navioV[1])
            {
                // Encontrou a ponta do navioH
                if (linha + 2 > 9)
                    return 1; // Sai se o navio passar do tabuleiro
                if (tabuleiro[linha][coluna] == 0)
                    tabuleiro[linha][coluna] = 3;
                else
                    return 2; // Já existe um navio nessa posicao
                if (tabuleiro[linha + 1][coluna] == 0)
                    tabuleiro[linha + 1][coluna] = 3;
                else
                    return 2; // Já existe um navio nessa posicao
                if (tabuleiro[linha + 2][coluna] == 0)
                    tabuleiro[linha + 2][coluna] = 3;
                else
                    return 2; // Já existe um navio nessa posicao
            }
        }
    }
    return 0;
}

int main()
{

    int resultado = posicionar_navios();
    switch (resultado)
    {
    case 1:
        printf("ERRO: um navio ultrapassou os limites do tabuleiro.\n");
        break;
    case 2:
        printf("ERRO: um navio se sobrepôs ao outro.\n");
        break;

    default:
        mostrar_Tabuleiro();
        break;
    }
    return 0;
}
