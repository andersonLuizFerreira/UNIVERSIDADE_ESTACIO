/*
 * Exercício 1 — Olá, mundo
 * Objetivo: reconhecer a estrutura mínima de um programa de terminal em C.
 * Entrada: nenhuma. Saída: a mensagem "Ola Mundo!" seguida de uma quebra de linha.
 */

#include <stdio.h>

//Uso da função printf (imprime caracteres no console)
int main() {
    // stdio.h declara printf. Aqui a chamada recebe uma string literal sem
    // especificadores de formato. A sequência \n termina a linha no terminal.
    printf("Ola Mundo!\n");
    // O retorno 0 informa ao sistema operacional que o programa terminou com sucesso.
    return 0;
}
