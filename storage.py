
import json

ARQUIVO = "dados.json"

def carregar():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arq:
            return json.load(arq)
    except Exception:
        return []

def salvar(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as arq:
        json.dump(dados, arq, indent=4, ensure_ascii=False)
