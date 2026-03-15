# main.py
import os
import shutil
import uuid
import glob
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from app.services.gerar_documentos.gerar_contrato import gerar_contratos_em_massa

# ==========================
# CONFIGURAÇÃO DO APP
# ==========================
app = FastAPI(title="Gerador de Contratos em Lote")

# Diretórios de trabalho
UPLOAD_DIR = "uploads"      # Arquivos enviados (template + dados) - Usado como TEMP para o ZIP
OUTPUT_DIR = "outputs"      # .docx e .pdf gerados + ZIP final
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# CORS: permite que o frontend (localhost) chame a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/gerar-contratos")
async def gerar_contratos(
    template: UploadFile = File(...),
    fonte_dados: UploadFile = File(...)
):
    print("[LOG] Requisição /api/gerar-contratos recebida.")
    
    if not template.filename.lower().endswith('.docx'):
        raise HTTPException(400, "Template deve ser um arquivo .docx")
    
    ext = os.path.splitext(fonte_dados.filename.lower())[1]
    if ext not in {'.csv', '.xlsx'}:
        raise HTTPException(400, "Fonte de dados deve ser .csv ou .xlsx")


    template_path = os.path.join(UPLOAD_DIR, f"template_{uuid.uuid4().hex}.docx")
    dados_path    = os.path.join(UPLOAD_DIR, f"dados_{uuid.uuid4().hex}{ext}") # Usa 'ext'
    
    try:
        with open(template_path, "wb") as f:
            f.write(await template.read())
        with open(dados_path, "wb") as f:
            f.write(await fonte_dados.read())
        
        print(f"[LOG] Uploads salvos: Template em {template_path}, Dados em {dados_path}")
    except Exception as e:
        print(f"[ERROR] Falha ao salvar uploads: {e}")
        raise HTTPException(500, "Erro ao processar uploads.")

    final_zip_path = None
    temp_zip_base = None # Novo: Caminho base do ZIP temporário

    try:
        # ---- 3. Limpeza de ZIPs antigos (Manutenção) ----
        print(f"[LOG] Limpando ZIPs antigos em {OUTPUT_DIR}...")
        for old_zip in glob.glob(os.path.join(OUTPUT_DIR, "contratos_*.zip")):
            try:
                os.remove(old_zip)
                print(f"[LOG] ZIP antigo removido: {old_zip}")
            except OSError as e:
                print(f"[LOG] Aviso: Não foi possível remover ZIP antigo {old_zip}. Erro: {e}")
                pass
        # --------------------------------------------------

        # ---- 4. Geração dos contratos ----
        arquivos_gerados = gerar_contratos_em_massa(template_path, dados_path, OUTPUT_DIR)
        print(f"[LOG] {len(arquivos_gerados)//2} contratos gerados com sucesso.")


        # ---- 5. Criação do ZIP (CORRIGIDO: usa UPLOAD_DIR como temp) ----
        zip_id   = uuid.uuid4().hex
        zip_name = f"contratos_{zip_id}"
        
        # 5a. Define caminhos
        temp_zip_base = os.path.join(UPLOAD_DIR, zip_name) 
        final_zip_path = os.path.join(OUTPUT_DIR, f"{zip_name}.zip")
        
        print(f"[LOG] Criando ZIP de {OUTPUT_DIR} para o caminho TEMP: {temp_zip_base}.zip")
        
        # 5b. Cria o ZIP no diretório temporário (UPLOAD_DIR)
        shutil.make_archive(temp_zip_base, 'zip', OUTPUT_DIR)
        print("[LOG] ZIP criado no TEMP. Movendo para OUTPUT_DIR...")

        # 5c. Move o ZIP para o diretório final
        shutil.move(f"{temp_zip_base}.zip", final_zip_path)
        print(f"[LOG] Arquivo ZIP movido para: {final_zip_path}")


        # ---- 6. Remove .docx e .pdf (mantém apenas o ZIP) ----
        for f in arquivos_gerados:
            try:
                os.remove(f)
            except OSError as e:
                print(f"[LOG] Aviso: Não foi possível remover o arquivo gerado {f}. {e}")
                pass
        
        print(f"[LOG] Limpeza de arquivos DOCX/PDF concluída.")

        # ---- 7. Retorna o ZIP ----
        print(f"[LOG] Retornando FileResponse: {final_zip_path}")
        return FileResponse(
            path=final_zip_path,
            filename=f"{zip_name}.zip",
            media_type="application/zip"
        )

    except HTTPException:
        raise
    except Exception as e:
        print(f"[ERROR CRÍTICO] Falha na Geração: {str(e)}")
        # Remove o ZIP temporário em caso de falha crítica antes de subir a exceção
        if temp_zip_base and os.path.exists(f"{temp_zip_base}.zip"):
            os.remove(f"{temp_zip_base}.zip")
        raise HTTPException(500, f"Erro interno na geração: {str(e)}")

    finally:
        # ---- 8. Limpeza de arquivos temporários de upload ----
        for path in (template_path, dados_path):
            if os.path.exists(path):
                os.remove(path)
                print(f"[LOG] Arquivo de upload removido: {path}")

@app.get("/")
def healfCheck():
    return {'status':"ok"}