#include <stdio.h>
//#include <locale.h>
//#include <windows.h>
 
int main() {
    //SetConsoleOutputCP(CP_UTF8);
    //SetConsoleCP(CP_UTF8);
    //setlocale(LC_ALL, ".UTF-8");

    int index;
    char * nomesAlunos[3][3] = {
        {"Aluno 0", "Pt: 30" , "Mat: 90"},
        {"Aluno 1", "Pt: 60" , "Mat: 60"},
        {"Aluno 2", "Pt: 80" , "Mat: 40"}
    };

    printf("Digite o numero do Aludo que queira ver as notas...\n");
    printf("Para o Aluno 0, digite 0\n");
    printf("Para o Aluno 1, digite 1\n");
    printf("Para o Aluno 2, digite 2\n");

    if (scanf("%d", &index) != 1 || index < 0 || index >= 3) {
        // Validar evita acessar uma posição inexistente da matriz.
        printf("Aluno inválido. Escolha 0, 1 ou 2.\n");
        return 1;
    }

    printf("As notas do %s são ou é : %s, %s \n", nomesAlunos[index][0], nomesAlunos[index][1], nomesAlunos[index][2]);
    return 0;
}
