from firebase_admin import credentials, firestore
from init_firebase import init
import json

db = init()


def import_firestore():
    users = db.collection("Users").stream()

    with open("dos.json", "w") as arquivo:
        json.dump(users, arquivo, indent=4)
        print("carregado")
