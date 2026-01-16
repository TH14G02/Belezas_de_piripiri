from firebase_admin import credentials, firestore
from init_firebase import init
import json

db = init()


def import_firestore():
    users_stream = db.collection("Users")
    doc_ref = users_stream.stream()

    resultado = []
    for doc in doc_ref:
        data = doc.to_dict()
        data["ID"] = doc.id
        resultado.append(data)

    with open("dos.json", "w", encoding="utf-8") as arquivo:
        json.dump(resultado, arquivo, indent=4, ensure_ascii=False)
