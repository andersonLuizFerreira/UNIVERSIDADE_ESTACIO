/*
 * Exercício 3 — Cadastro de aluno no terminal
 * Objetivo: reunir valores de tipos diferentes em um resumo legível.
 * Entrada: idade, altura, nome e matrícula.
 * Saída: os dados do aluno organizados em duas linhas, seguidos de uma mensagem final.
 */

#include <stdio.h>

// Em C padrão, a forma de entrada sem argumentos é int main(void).
// Este exercício usa void main, forma que depende do compilador.
void  main(){
    // Cada dado ocupa uma variável. Como a matrícula está em um int,
    // zeros à esquerda não são preservados na exibição do identificador.
    int idade, matricula;
    float altura;
    char Nome[50];
    
    // Cada solicitação exibe um rótulo e depois lê um valor. Os endereços
    // passados com & dizem a scanf onde gravar os dados numéricos.
    printf("Digite sua idade: \n");
    scanf("%d", &idade);

    printf("digite sua altura: \n");
    scanf("%f", &altura);

    printf("Digite seu nome: \n");
    // %s termina no primeiro espaço. %49s limitaria a leitura para este
    // vetor de 50 bytes, contando um byte reservado para o terminador \0.
    // O retorno de scanf pode ser conferido antes de usar os valores.
    scanf("%s", Nome);

    printf("Digite sua matricula: \n");
    scanf("%d", &matricula);

    // Os argumentos aparecem na mesma ordem dos formatos. A linha seguinte
    // usa %.2f para mostrar a altura com duas casas decimais.
    printf("Nome do Aluno: %s , Matricula: %d\n", Nome , matricula);
    printf("Idade: %d, Altura: %.2f\n", idade, altura);

    printf("Fim do programa\n");


   
}
