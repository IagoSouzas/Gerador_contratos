import requests

def limpar_cep(cep):
    """
    Remove caracteres de formatação ('.' e '-') de um CEP.

    :param cep: String do CEP (ex.: '12345-678' ou '12345678').
    :return: String com apenas os 8 dígitos numéricos ou None se inválido.
    """
    cep_limpo = ''.join(filter(str.isdigit, cep))
    if len(cep_limpo) != 8:
        return None
    return cep_limpo


def consultar_viacep(cep):
    """
    Consulta a API do ViaCEP para obter o endereço completo.

    :param cep: String do CEP formatado ou não (ex.: '12345-678' ou '12345678').
    :return: String com o endereço formatado ou None se inválido/erro.
    """
    cep_limpo = limpar_cep(cep)
    if not cep_limpo:
        print(f"CEP inválido: {cep}. Deve conter 8 dígitos numéricos.")
        return None

    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # Levanta exceção para erros HTTP
        data = response.json()

        if 'erro' in data:
            print(f"CEP {cep} não encontrado.")
            return None

        # Formata o endereço
        endereco = f"{data['logradouro']}, {data['bairro']}, {data['localidade']} - {data['uf']}"
        return endereco
    except requests.RequestException as e:
        print(f"Erro ao consultar ViaCEP para CEP {cep}: {str(e)}")
        return None


def main():
    """
    Função principal para testar a consulta de CEP.
    """
    while True:
        cep = input("Digite o CEP (ou 'sair' para encerrar): ")
        if cep.lower() == 'sair':
            break

        endereco = consultar_viacep(cep)
        if endereco:
            print(f"Endereço para CEP {cep}: {endereco}")
        else:
            print(f"Não foi possível obter o endereço para o CEP {cep}.")


if __name__ == "__main__":
    main()