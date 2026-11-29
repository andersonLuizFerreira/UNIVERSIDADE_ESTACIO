#Este programa Calcula a raiz quadrada de um número entre 1000 e 9999,
#Depois, verifica se a raiz quadrada é igual a soma dos dois algarismos mais significativos 
#e os doi menos significativos

for raiz in range(32, 100):
    numero = raiz * raiz
    menor = numero % 100
    maior = numero // 100
    if raiz == (menor + maior):
        print(f"Número: {numero}, Raiz: {raiz}, Maior: {maior},  Menor: {menor}, ")
print("Terminou")
print("Saiu ", raiz)