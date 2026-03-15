from docx import Document

def editar_docx(template_path: str, output_path: str, dados: dict):
    """ Substitui {chave} → valor em todo o documento. """
    doc = Document(template_path)

    # 1. Parágrafos
    for p in doc.paragraphs:
        for chave, valor in dados.items():
            placeholder = f"{{{chave}}}"
            if placeholder in p.text:
                p.text = p.text.replace(placeholder, str(valor))

    # 2. Tabelas
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for chave, valor in dados.items():
                    placeholder = f"{{{chave}}}"
                    if placeholder in cell.text:
                        cell.text = cell.text.replace(placeholder, str(valor))

    doc.save(output_path)