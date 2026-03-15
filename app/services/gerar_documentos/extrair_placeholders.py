import re

def extrair_placeholders(doc) -> list:
    """ Varre todo o .docx e retorna uma lista única de placeholders. """
    placeholders = set()
    pattern = r'\{([^}]+)\}'
    # Parágrafos
    for p in doc.paragraphs:
        placeholders.update(re.findall(pattern, p.text))
    # Tabelas
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                placeholders.update(re.findall(pattern, cell.text))
    return list(placeholders)


