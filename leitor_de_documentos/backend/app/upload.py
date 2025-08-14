import os
import shutil
import uuid
from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from .gemini import extrair_dados_do_gemini
from .database import SessionLocal
from .models import Cupom
from datetime import datetime
from fastapi import Path

# salvar imagem dentro da pasta temp
UPLOAD_FOLDER = "temp"

router = APIRouter()

@router.post("/upload/")
async def carregar_arquivo(file: UploadFile = File(...)):
    if not file.filename.endswith((".png", ".jpg", ".jpeg", ".pdf")):
        raise HTTPException(status_code=400, detail="Formato não suportado.")

    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_FOLDER, file_id + "_" + file.filename)

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db: Session = SessionLocal()  # Sessão do banco

    try:
        result = extrair_dados_do_gemini(file_path)

        data_emissao = datetime.strptime(result.get("data_emissao"), "%d/%m/%Y").date()

        novo_cupom = Cupom(
            valor_total=result.get("valor_total"),
            cnpj=result.get("cnpj"),
            data_emissao=data_emissao
        )

        db.add(novo_cupom)
        db.commit()
        db.refresh(novo_cupom)

        return JSONResponse(content={
            "id": novo_cupom.id,
            "valor_total": novo_cupom.valor_total,
            "data_emissao": str(novo_cupom.data_emissao),
            "cnpj": novo_cupom.cnpj,
            "data_envio": novo_cupom.data_envio.strftime("%d/%m/%Y %H:%M:%S")
})


    except Exception as e:
        db.rollback()  # Em caso de erro
        raise HTTPException(status_code=500, detail=f"Erro ao salvar no banco: {str(e)}")

    finally:
        db.close()  # Libera a conexão
        os.remove(file_path)


@router.delete("/delete/{cupom_id}")
def deletar_cupom(cupom_id: int = Path(..., title="ID do cupom para deletar")):
    db: Session = SessionLocal()
    try:
        cupom = db.query(Cupom).filter(Cupom.id == cupom_id).first()
        if not cupom:
            raise HTTPException(status_code=404, detail="Cupom não encontrado.")
        
        db.delete(cupom)
        db.commit()

        return JSONResponse(content={"mensagem": f"Cupom com ID {cupom_id} deletado com sucesso."})

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao deletar: {str(e)}")

    finally:
        db.close()

