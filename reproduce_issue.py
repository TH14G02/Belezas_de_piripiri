import sys
import json
import firebase_admin
from firebase_admin import credentials, firestore

print("Iniciando script de reprodução...", flush=True)

def init():
    print("Inicializando Firebase...", flush=True)
    try:
        cred = credentials.Certificate("belezas-de-piripiri-firebase.json")
        if not firebase_admin._apps:
            firebase_admin.initialize_app(cred)
        print("Firebase inicializado.", flush=True)
        return firestore.client()
    except Exception as e:
        print(f"Erro ao inicializar Firebase: {e}", flush=True)
        sys.exit(1)

def import_firestore():
    print("Conectando ao Firestore...", flush=True)
    try:
        db = init()
        print("Listando coleções para verificar conexão...", flush=True)
        collections = db.collections()
        for col in collections:
            print(f"Coleção encontrada: {col.id}", flush=True)

        print("Obtendo referência da coleção Users...", flush=True)
        users_ref = db.collection("Users")
        
        print("Tentando buscar apenas 1 documento com get()...", flush=True)
        # Tentar pegar apenas 1 documento com get() (não stream)
        docs = users_ref.limit(1).get()
        print(f"Docs retornados: {len(docs)}", flush=True)
        
        if not docs:
            print("Nenhum documento encontrado na coleção Users.", flush=True)
            return

        print("Iniciando stream() completo...", flush=True)
        users_stream = users_ref.stream()
        
        print("Iterando sobre os documentos...", flush=True)
        users_data = []
        count = 0
        for doc in users_stream:
            data = doc.to_dict()
            data['id'] = doc.id
            users_data.append(data)
            count += 1
            print(f"Documento {count} lido: {doc.id}", flush=True)
            data = doc.to_dict()
            data['id'] = doc.id
            users_data.append(data)
            count += 1
            print(f"Documento {count} lido: {doc.id}", flush=True)

        print(f"Total de documentos lidos: {count}", flush=True)

        with open("dados.json", "w") as arquivo:
            json.dump(users_data, arquivo, indent=4)
            print("Dados salvos em dados.json", flush=True)
        
        return "Dados carregados com sucesso!"
        
    except Exception as e:
        print(f"Erro durante a importação: {e}", flush=True)
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    import_firestore()
    print("Script finalizado.", flush=True)
