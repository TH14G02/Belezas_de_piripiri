from firebase_admin import credentials, firestore
from init_firebase import init
import json

db = init()


def import_firestore():
    users_stream = db.collection("Users")
    categories_stream = db.collection("categorias")

    users_ref = users_stream.stream()
    categories_ref = categories_stream.stream()

    resultado_usuarios = []
    resultado_categorias = []
    for doc in users_ref:
        data = doc.to_dict()
        data["ID"] = doc.id
        resultado_usuarios.append(data)

    for doc in categories_ref:
        data = doc.to_dict()
        data["ID"] = doc.id
        resultado_categorias.append(data)

    with open("usuarios.json", "w", encoding="utf-8") as arquivo:
        json.dump(resultado_usuarios, arquivo, indent=4, ensure_ascii=False)

    with open("categorias.json", "w", encoding="utf-8") as arquivo:
        json.dump(resultado_categorias, arquivo, indent=4, ensure_ascii=False)
