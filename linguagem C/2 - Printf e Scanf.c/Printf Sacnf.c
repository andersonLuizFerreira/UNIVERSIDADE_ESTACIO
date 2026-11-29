/*
 * Exercício 2 — Entrada e saída com printf e scanf
 * Objetivo: praticar a leitura e a exibição de valores de tipos diferentes.
 * Entrada: nome, idade, altura e um caractere para sexo.
 * Saída: os quatro valores, com a altura exibida com duas casas decimais.
 */

#include <stdio.h>

int main() {
    // int guarda um inteiro, float guarda um valor de ponto flutuante e
    // char guarda um caractere. O vetor nome reserva espaço para 50 bytes.
    int idade;
    float altura;
    char sexo;
    char nome[50];

    printf("Digite seu nome: ");
    // %s lê uma palavra. O nome do vetor já fornece o endereço do primeiro
    // elemento nesta chamada. Para este vetor, %49s reservaria o último byte
    // para o terminador \0. Para nomes com espaços, veja o uso de fgets
    // no Super Trunfo Aventureiro.
    scanf("%s", nome);

    printf("Digite sua idade: ");
    // O operador & fornece o endereço em que scanf deve gravar a idade.
    // %d espera int * e %f, na leitura, espera float *. Em ambos os casos,
    // o retorno 1 indica que a conversão foi realizada.
    scanf("%d", &idade);

    printf("Digite sua altura: ");
    scanf("%f", &altura);

    printf("Digite seu sexo: ");
    // %c lê o próximo caractere, inclusive uma quebra de linha. O espaço
    // antes de %c faz scanf descartar espaços em branco pendentes.
    scanf(" %c", &sexo);

    // Em printf, os formatos controlam a exibição. %.2f mostra duas casas
    // decimais sem alterar o valor que está guardado em altura.
    printf("Nome: %s\n", nome);
    printf("Idade: %d\n", idade);
    printf("Altura: %.2f\n", altura);
    printf("Sexo: %c\n", sexo);

    return 0;
}
