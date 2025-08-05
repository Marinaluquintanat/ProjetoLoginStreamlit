import json 
import os 

Usuarios = "data/usuarios.json"

def load_usuarios():
    if os.path.exists(Usuarios):
        with open(Usuarios, "r", encoding="utf-8") as arq_json:
            return json.load(arq_json)
    else:
        return []



































