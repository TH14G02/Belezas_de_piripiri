
from init_firebase import init
import json


def import_firestore():
    db = init()
    users_ref = db.collection("Users").stream()
    users_data = []
    # Sugestão (com ID):
    for doc in users_ref:
        data = doc.to_dict()
        data['id'] = doc.id  # Adiciona o ID do Firestore ao objeto
        users_data.append(data)

    with open("dados.json", "w") as arquivo:
        json.dump(users_data, arquivo, indent=4)
        print("carregado")
    return "Dados carregados com sucesso!"
