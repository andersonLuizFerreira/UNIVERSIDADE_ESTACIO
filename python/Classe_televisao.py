class Televisao:
    def __init__ (self, canal_inicial, maior_canal, menor_canal):
        if menor_canal > maior_canal:
            raise ValueError("O menor canal não pode ser maior que o maior canal.")
        if not menor_canal <= canal_inicial <= maior_canal:
            raise ValueError("O canal inicial deve estar dentro dos limites.")
        self.canal_inicial = canal_inicial
        self.maior_canal = maior_canal
        self.menor_canal = menor_canal
    
    def diminuir_canal(self):
        if self.canal_inicial > self.menor_canal:
            self.canal_inicial -= 1
        else:
            self.canal_inicial = self.maior_canal  # Volta para o maior canal se estiver no menor
        
    def aumentar_canal(self):
        if self.canal_inicial < self.maior_canal:
            self.canal_inicial += 1
        else:
            self.canal_inicial = self.menor_canal  # Volta para o menor canal se estiver no maior

if __name__ == "__main__":
    tv = Televisao(5, 10, 1)
    print(f"Canal inicial: {tv.canal_inicial}")
    
    tv.aumentar_canal()
    print(f"Canal após aumentar: {tv.canal_inicial}")
    
    tv.diminuir_canal()
    print(f"Canal após diminuir: {tv.canal_inicial}")
    
    # Testando limites
    for _ in range(10):
        tv.aumentar_canal()
        print(f"Canal após tentar aumentar além do limite: {tv.canal_inicial}")
    
    for _ in range(10):
        tv.diminuir_canal()
        print(f"Canal após tentar diminuir além do limite: {tv.canal_inicial}")
