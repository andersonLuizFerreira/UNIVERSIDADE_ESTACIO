# Linguagem C

Exercícios de programação desenvolvidos na Universidade Estácio. Cada arquivo é um programa de terminal independente, com sua própria função `main`.

## Roteiro dos exercícios

| Exercício | O que faz e o que pratica |
| --- | --- |
| 1. [Olá, mundo](./1%20-%20OlaMundo/OlaMundo.c) | Imprime uma mensagem no terminal. Apresenta `main`, `stdio.h` e `printf`. |
| 2. [Entrada e saída](./2%20-%20Printf%20e%20Scanf.c/Printf%20Sacnf.c) | Lê nome, idade, altura e sexo e exibe os valores. Pratica `scanf`, `printf` e os formatos `%s`, `%d`, `%f` e `%c`. |
| 3. [Cadastro de aluno](./3%20-%20Codar/Codar.c) | Lê e exibe nome, matrícula, idade e altura. Pratica a escolha de tipos e a formatação da saída. |
| 4. [Super Trunfo Básico](./4%20-%20Super%20Trunfo%20basico/Super%20Trunfo%20basico.c) | Cadastra e exibe duas cartas de cidades com estado, código, população, área, PIB e pontos turísticos. |
| 5. [Média de duas notas](./5%20-%20Calculo_de_medias/calc_media.c) | Lê duas notas, calcula a média aritmética e exibe o resultado com duas casas decimais. |
| 6. [Super Trunfo Aventureiro](./6-%20Super%20Trunfo%20Aventureiro/Super_Trunfo_Aventureiro.c) | Acrescenta densidade populacional e PIB per capita. Usa `fgets` para ler nomes de cidades com espaços. |
| 7. [Super Trunfo Mestre](./7-%20Super%20Trunfo%20Meste/main.c) | Calcula o superpoder de cada carta e compara os atributos com operadores relacionais. Exibe as comparações como `0` ou `1`. |

Os exercícios 4, 6 e 7 mostram a evolução do mesmo desafio, do cadastro das cartas à comparação dos atributos.

## Como executar

Compile um programa por vez. Com o GCC instalado, abra um terminal PowerShell na pasta `linguagem C` e execute o exemplo da média.

```powershell
gcc -std=c11 -Wall -Wextra "./5 - Calculo_de_medias/calc_media.c" -o media.exe
.\media.exe
```

Digite `7.5` e `8.5` quando solicitado. A média esperada é `8.00`.

## Pontos para revisar

- Comece cada fonte com um comentário curto que descreva o objetivo, as entradas e a saída esperada.
- Para C padrão, use `int main(void)` nos exercícios que declaram `void main()`.
- Limite o tamanho das strings lidas com `scanf` e confira o retorno da leitura. O nível Aventureiro já mostra o uso de `fgets` para nomes de cidades com espaços.
- Nos níveis Básico e Aventureiro, revise a exibição do número de pontos turísticos. O formato `%d` espera um inteiro, e o código passa seu endereço. No Mestre, use `%lu` para ler e exibir a população `unsigned long`.
- Valide os divisores antes dos cálculos de densidade e PIB per capita. No Mestre, explicite o critério de vitória e o tratamento de empates.
