import pandas as pd
from docx import Document
from docx.shared import Inches


def criar_docx_teste(caminho):
    """Cria um arquivo .docx de teste com placeholders para um contrato de locação."""
    doc = Document()

    # Título
    doc.add_heading('Contrato de Locação Residencial', level=1)

    # Parágrafos com placeholders
    doc.add_paragraph('Nome do Locatário: {nome_locatario}')
    doc.add_paragraph('Valor do Aluguel: R$ {valor_aluguel}')
    doc.add_paragraph('Data de Início: {data_inicio}')
    doc.add_paragraph('Endereço do Imóvel: {endereco_imovel}')
    doc.add_paragraph('Cláusula Fixa: Este texto não deve ser alterado.')
    doc.add_paragraph('Placeholder Não Presente nos Dados: {nao_presente}')

    # Adiciona uma tabela com placeholders
    doc.add_heading('Detalhes do Contrato', level=2)
    table = doc.add_table(rows=2, cols=2)
    table.style = 'Table Grid'
    table.cell(0, 0).text = 'Descrição'
    table.cell(0, 1).text = 'Valor'
    table.cell(1, 0).text = 'Teste Tabela: {tabela_teste}'
    table.cell(1, 1).text = 'Fixo na Tabela'

    # Salva o documento
    doc.save(caminho)
    print(f"Arquivo .docx de teste criado em: {caminho}")


def criar_csv_teste(caminho):
    """Cria um arquivo CSV de teste com dados para os placeholders."""
    dados = {
        'chave': ['nome_locatario', 'valor_aluguel', 'data_inicio', 'endereco_imovel', 'tabela_teste'],
        'valor': ['João Silva', '2500', '01/01/2026', 'Rua das Flores, 123, São Paulo, SP', 'Detalhe da Tabela']
    }
    df = pd.DataFrame(dados)
    df.to_csv(caminho, index=False)
    print(f"Arquivo CSV de teste criado em: {caminho}")


if __name__ == "__main__":
    criar_docx_teste('template_contrato.docx')
    criar_csv_teste('dados.csv')