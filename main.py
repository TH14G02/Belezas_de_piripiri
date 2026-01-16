from flask import (
    Flask,
    render_template,
    abort,
    jsonify,
    url_for,
    session,
    request,
    json,
    redirect,
)

import firebase_admin
from init_firebase import init
from download_data import import_firestore

app = Flask(__name__, template_folder="src/templates", static_folder="src/static")
app.secret_key = "123"

db = init()


# ===================== ROTAS =====================
@app.route("/import-data")
def import_data():
    import_firestore()
    return jsonify(
        {"status": "ok", "message": "Dados exportados para dos.json com sucesso"}
    )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/contato")
def contato():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)
