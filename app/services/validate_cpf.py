def limpar_cpf(cpf):
    """
    Remove caracteres de formatação ('.' e '-') de um CPF.

    :param cpf: String do CPF (ex.: '123.456.789-00' ou '12345678900').
    :return: String com apenas os 11 dígitos numéricos ou None se inválido.
    """
    # Remove pontos e traços
    cpf_limpo = ''.join(filter(str.isdigit, cpf))
    
    # Verifica se tem 11 dígitos
    if len(cpf_limpo) != 11:
        return None
    return cpf_limpo



def validar_cpf(cpf):
    """
    Valida um CPF usando o algoritmo de dígitos verificadores.

    :param cpf: String do CPF formatado ou não (ex.: '123.456.789-00' ou '12345678900').
    :return: True se o CPF é válido, False caso contrário.
    """
    # Limpa o CPF
    cpf_limpo = limpar_cpf(cpf)
    if not cpf_limpo:
        return False

    # Verifica se todos os dígitos são iguais (ex.: 11111111111)
    if len(set(cpf_limpo)) == 1:
        return False

    def calcular_digito(cpf_sub, pesos):
        # cpf_sub é a sub-string do CPF. pesos é a lista de pesos.
        soma = sum(int(digito) * peso for digito, peso in zip(cpf_sub, pesos))
        resto = soma % 11
        return 0 if resto < 2 else 11 - resto

    # Pesos para o primeiro e segundo dígitos verificadores
    pesos_primeiro = list(range(10, 1, -1))  # [10, 9, ..., 2] -> 9 elementos
    
    # CORREÇÃO AQUI: A lista de pesos deve ir de 11 até 2 (incluído),
    # pois o cálculo é feito em cima dos 10 primeiros dígitos.
    pesos_segundo = list(range(11, 1, -1))   # [11, 10, ..., 2] -> 10 elementos

    # Calcula os dígitos verificadores
    
    # Cálculo do 1º Dígito (usa os 9 primeiros dígitos e 9 pesos)
    primeiro_digito = calcular_digito(cpf_limpo[:9], pesos_primeiro)
    
    # Cálculo do 2º Dígito (usa os 9 primeiros + o 1º dígito calculado, e 10 pesos)
    segundo_digito = calcular_digito(cpf_limpo[:9] + str(primeiro_digito), pesos_segundo)

    # Verifica se os dígitos calculados correspondem aos fornecidos
    return cpf_limpo[-2:] == f"{primeiro_digito}{segundo_digito}"

def main():
    """
    Função principal para testar a validação de CPF.
    """
    while True:
        cpf = input("Digite o CPF (ou 'sair' para encerrar): ")
        if cpf.lower() == 'sair':
            break

        # Limpa o CPF
        cpf_limpo = limpar_cpf(cpf)
        if not cpf_limpo:
            print("CPF inválido: Deve conter 11 dígitos numéricos.")
            continue

        # Valida o CPF
        if validar_cpf(cpf):
            print(f"CPF {cpf} é válido. CPF limpo: {cpf_limpo}")
        else:
            print(f"CPF {cpf} é inválido.")

if __name__ == "__main__":
    main()