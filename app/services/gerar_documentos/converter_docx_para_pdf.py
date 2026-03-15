# main.py
import os
import shutil
import subprocess
import glob
from pathlib import Path
from docx import Document
from fastapi import HTTPException

def converter_docx_para_pdf(docx_path: str, pdf_path: str, timeout: int = 60):
    """
    Usa LibreOffice (soffice) para converter .docx → .pdf,
    incluindo lógica para limpar resíduos de PDFs gerados.
    """
    print(f"[LOG] Iniciando conversão para PDF: {docx_path}")
    out_dir = Path(pdf_path).parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(docx_path).stem

    try:
        # 1. Executa o LibreOffice
        subprocess.run(
            [
                "soffice",
                "--headless",
                "--convert-to", "pdf",
                "--outdir", str(out_dir),
                docx_path,
            ],
            check=True,
            capture_output=True,
            timeout=timeout,
        )
        print("[LOG] Comando 'soffice' executado com sucesso.")

        # 2. Busca o PDF gerado
        pdf_candidates = glob.glob(str(out_dir / f"{stem}*.pdf"))
        print(f"[LOG] Candidatos a PDF encontrados: {pdf_candidates}")

        if not pdf_candidates:
            raise RuntimeError(f"LibreOffice não gerou PDF para '{docx_path}'.")

        # Move/Renomeia o PDF gerado (o primeiro candidato) para o caminho final desejado
        generated_pdf = pdf_candidates[0]
        if generated_pdf != pdf_path:
            shutil.move(generated_pdf, pdf_path)
            print(f"[LOG] PDF movido com sucesso para: {pdf_path}")
        else:
            print(f"[LOG] PDF já gerado com o nome correto: {pdf_path}")
            
        # 3. Limpa qualquer PDF extra que o soffice possa ter deixado
        for extra_pdf in glob.glob(str(out_dir / f"{stem}*.pdf")):
             if extra_pdf != pdf_path:
                 try:
                     os.remove(extra_pdf)
                     print(f"[LOG] PDF extra removido: {extra_pdf}")
                 except OSError:
                     pass

    except FileNotFoundError:
        raise RuntimeError(
            "Comando 'soffice' não encontrado. Instale o LibreOffice e "
            "verifique se está no PATH do usuário que executa a API."
        )
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] STDERR do LibreOffice: {e.stderr.decode('utf-8', errors='replace')}")
        raise RuntimeError(
            f"LibreOffice falhou (código {e.returncode}). Verifique a integridade do DOCX."
        )
    except Exception as e:
        print(f"[ERROR] Erro na conversão de PDF: {e}")
        raise HTTPException(500, f"Erro inesperado na conversão PDF: {e}")