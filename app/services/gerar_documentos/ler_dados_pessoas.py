
import pandas as pd
def ler_dados_contratos(dados_path: str) -> pd.DataFrame:
    """
    Lê os dados de um arquivo CSV ou XLSX e retorna um DataFrame do pandas.
    """
    print(f"[LOG] Lendo dados de: {dados_path}")
    
    # Validação e leitura do tipo de arquivo
    if dados_path.lower().endswith('.csv'):
        df = pd.read_csv(dados_path) 
    elif dados_path.lower().endswith('.xlsx'):
        df = pd.read_excel(dados_path)
    else:
         raise RuntimeError("Tipo de arquivo de dados não suportado.")

    total_linhas = len(df)
    print(f"[LOG] Total de {total_linhas} contratos a serem processados.")
    
    return df