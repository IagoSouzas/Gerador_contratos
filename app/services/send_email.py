import requests
import json

def enviar_email_mailersend(api_key, remetente, destinatario, assunto, corpo_html, corpo_texto=None):
    token = 'mlsn.953d2cc888bd87d769d2d0a9a18e3ca159b587dea0f730f7ffebde47d04b6d32'
    """
    Envia um email de teste usando a API do MailerSend.

    :param api_key: Chave API do MailerSend.
    :param remetente: Email do remetente (ex.: 'seu_nome@seu_dominio.com').
    :param destinatario: Email do destinatário.
    :param assunto: Assunto do email.
    :param corpo_html: Corpo do email em HTML.
    :param corpo_texto: Corpo do email em texto puro (opcional).
    :return: True se enviado com sucesso, False caso contrário.
    """
    url = "https://api.mailersend.com/v1/email"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "from": {"email": remetente},
        "to": [{"email": destinatario}],
        "subject": assunto,
        "html": corpo_html
    }
    if corpo_texto:
        payload["text"] = corpo_texto

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        response.raise_for_status()  # Levanta exceção para erros HTTP
        print(f"Email enviado com sucesso para {destinatario}! Status: {response.status_code}")
        print(f"Resposta: {response.json()}")
        return True
    except requests.RequestException as e:
        print(f"Erro ao enviar email para {destinatario}: {str(e)}")
        if response.text:
            print(f"Detalhes do erro: {response.text}")
        return False


def main():
    """
    Função principal para testar o envio de email via MailerSend.
    """
    # Substitua com sua chave API e email remetente
    API_KEY = "mlsn.953d2cc888bd87d769d2d0a9a18e3ca159b587dea0f730f7ffebde47d04b6d32"  # Ex.: mlsn.1234567890abcdef
    REMETENTE = "MS_P11RyU@test-3m5jgrok3d0gdpyo.mlsender.net"  # Ex.: teste@meudominio.com


    # Configurações do email de teste
    destinatario = input("Digite o email do destinatário: ")
    assunto = "Teste de Email via MailerSend"
    corpo_html = """
    <h1>Olá!</h1>
    <p>Este é um email de teste enviado via <strong>MailerSend</strong>.</p>
    <p>Se você recebeu isso, a integração está funcionando!</p>
    """
    corpo_texto = "Olá! Este é um email de teste enviado via MailerSend."

    # Envia o email
    if enviar_email_mailersend(API_KEY, REMETENTE, destinatario, assunto, corpo_html, corpo_texto):
        print("Teste concluído com sucesso!")
    else:
        print("Falha no teste. Verifique a chave API, domínio ou conexão.")


if __name__ == "__main__":
    main()