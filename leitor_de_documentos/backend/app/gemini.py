import os
import re
import requests
import base64
import json
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def transformar_arquivo_para_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def receber_tipo_arquivo(file_path):
    ext = file_path.lower().split(".")[-1]
    if ext in ["jpg", "jpeg"]:
        return "image/jpeg"
    elif ext == "png":
        return "image/png"
    elif ext == "pdf":
        return "application/pdf"
    else:
        raise ValueError("Tipo de arquivo não suportado.")

def extrair_dados_do_gemini(file_path: str):
    base64_content = transformar_arquivo_para_base64(file_path)
    mime_type = receber_tipo_arquivo(file_path)

    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"
    headers = {"Content-Type": "application/json"}

    prompt = (
        """Após fazer a análise da imagem, quero que me retorne as seguintes informações no formato JSON:
        {
            "valor_total": "...",
            "data_emissao": "...",
            "cnpj": "..."
        }
        """
    )

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {"text": prompt},
                    {
                        "inlineData": {
                            "mimeType": mime_type,
                            "data": base64_content
                        }
                    }
                ]
            }
        ]
    }

    response = requests.post(url, headers=headers, json=payload)

    # Verifica se a requição teve sucesso
    if response.status_code != 200:
        raise Exception("Erro ao chamar Gemini:", response.text)

    # Converte a resposta pra json
    try:
        response_json = response.json()

        if "candidates" not in response_json:
            raise Exception("Resposta inválida do Gemini (sem candidates):", response.text)

        parts = response_json["candidates"][0]["content"]["parts"]
        if not parts or "text" not in parts[0]:
            raise Exception("Resposta inválida do Gemini (sem texto):", response.text)

        texto = parts[0]["text"]

        # Extrai e transforma o texto da resposta
        texto_limpo = re.sub(r"```(?:json)?\n([\s\S]+?)\n```", r"\1", texto.strip())

        return json.loads(texto_limpo)

    # Se não for um Json válido exibe um erro 
    except json.JSONDecodeError as e:
        raise Exception("Erro ao interpretar resposta do Gemini como JSON:", str(e), "\nTexto recebido:", texto)
    except Exception as e:
        raise Exception("Erro ao interpretar resposta do Gemini:", str(e))
