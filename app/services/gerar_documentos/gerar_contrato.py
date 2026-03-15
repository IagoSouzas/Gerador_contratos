# main.py
import os
from app.services.gerar_documentos.editar_docx import editar_docx
from app.services.gerar_documentos.converter_docx_para_pdf import converter_docx_para_pdf
from app.services.gerar_documentos.ler_dados_pessoas import ler_dados_contratos

def gerar_contratos_em_massa(template_path: str, dados_path: str, output_dir: str):
    """
    Lê os dados da planilha, itera sobre as linhas, gera DOCX e PDF para cada contrato.
    """
    
    df = ler_dados_contratos(dados_path)

    total_linhas = len(df)
    arquivos_gerados = []

    for idx, row in df.iterrows():
        print(f"[LOG] Processando linha: {idx + 1}/{total_linhas}")
        dados = row.to_dict()

        nome_arquivo_base = dados.pop('nome_arquivo', None)
        
        if not nome_arquivo_base:
            # Assume que 'nome_locatario' ou uma identificação da linha deve ser usada
            nome_arquivo_base = f"contrato_{dados.get('nome_locatario', f'linha_{idx}')}"

        base_name = os.path.splitext(str(nome_arquivo_base))[0] 
        base_name = base_name.replace(' ', '_').replace('.', '_').strip()
        
        docx_path = os.path.join(output_dir, f"{base_name}.docx")
        pdf_path  = os.path.join(output_dir, f"{base_name}.pdf")

        editar_docx(template_path, docx_path, dados)
        print(f"[LOG] DOCX gerado: {docx_path}")

        converter_docx_para_pdf(docx_path, pdf_path)
        print(f"[LOG] PDF gerado: {pdf_path}")

        arquivos_gerados.extend([docx_path, pdf_path])

    return arquivos_gerados