#Este exercício tem por finalidade validar um CPF
def valida_cpf(cpf):
    """Valida os dois dígitos verificadores de um CPF informado como texto."""
    # Remove caracteres não numéricos
    cpf = ''.join(filter(str.isdigit, cpf))
    
    # Verifica se o CPF tem 11 dígitos
    if len(cpf) != 11:
        return False
    
    # Verifica se todos os dígitos são iguais
    if cpf == cpf[0] * 11:
        return False
    
    # Calcula o primeiro dígito verificador
    soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
    primeiro_digito = (soma * 10 % 11) % 10
    
    # Calcula o segundo dígito verificador
    soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
    segundo_digito = (soma * 10 % 11) % 10
    
    # Verifica se os dígitos verificadores estão corretos
    return cpf[-2:] == f"{primeiro_digito}{segundo_digito}"

if __name__ == "__main__":
    # Este bloco não é executado quando a função é importada em outro arquivo.
    input_cpf = input("Digite o CPF (somente números ou com pontuação): ")
    if valida_cpf(input_cpf):
        print("CPF válido.")
    else:
        print("CPF inválido.")
    
