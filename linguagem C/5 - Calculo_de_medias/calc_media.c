/*
 * Exercício 5 — Média aritmética de duas notas
 * Objetivo: ler números reais, fazer um cálculo e formatar a resposta.
 * Entrada: duas notas. Exemplo: 7.5 e 8.5.
 * Saída: a média simples das duas notas, mostrada com duas casas decimais.
 */

#include <stdio.h>

int main() {
	// As notas e o resultado são float para permitir valores fracionários.
	float nota1 = 0;
	float nota2 = 0;
	float resultado = 0;

	printf("\n\n****** Programa de calculo de media ******\n");
	printf("Digite a Nota 01:\n");
	// %f espera o endereço de um float na leitura. Cada scanf deve retornar
	// 1 quando consegue converter e atribuir uma nota. A inicialização
	// com zero, por si só, não valida a entrada.
	scanf("%f", &nota1);
	printf("Digite a Nota 02:\n");
	scanf("%f", &nota2);
	// Os parênteses somam as notas antes da divisão. Como a soma é float,
	// o 2 é convertido para ponto flutuante, preservando a parte fracionária.
	resultado = (nota1 + nota2) / 2;
	// %.2f arredonda a representação exibida para duas casas decimais.
	printf("A media calculada de Nota 01 e nota 02 e: %.2f\n", resultado);
	return 0;
}

