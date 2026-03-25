from flask import Flask, render_template, request, redirect, url_for, flash
from db import conectar
from config import SECRET_KEY, FLASK_DEBUG
import requests
import random

app = Flask(__name__)
app.secret_key = SECRET_KEY

API_KEY = "SUA_API_KEY_AQUI"


def enviar_dados():
    temperatura = round(random.uniform(20, 30), 2)
    umidade = round(random.uniform(50, 70), 2)

    url = f"https://api.thingspeak.com/update?api_key={API_KEY}&field1={temperatura}&field2={umidade}"

    resposta = requests.get(url)

    print("Temperatura enviada:", temperatura)
    print("Umidade enviada:", umidade)
    print("Resposta da API:", resposta.text)
    print("------------------------------")

    return temperatura, umidade


@app.get("/")
def listar_registros():
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT id, temperatura, umidade FROM registros ORDER BY id ASC")
    registros = cursor.fetchall()

    cursor.close()
    conexao.close()

    return render_template("index.html", registros=registros)


@app.post("/novo")
def novo_registro():
    temperatura, umidade = enviar_dados()

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO registros (temperatura, umidade) VALUES (%s, %s)",
        (temperatura, umidade),
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    flash("Dado cadastrado com sucesso!", "success")

    return redirect(url_for("listar_registros"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=FLASK_DEBUG)