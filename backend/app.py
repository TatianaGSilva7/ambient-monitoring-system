from flask import Flask, render_template, request, redirect, url_for, flash

from db import conectar

from config import SECRET_KEY, FLASK_DEBUG

app = Flask(__name__)

app.secret_key = SECRET_KEY

import requests
import random
import time


API_KEY = "P9K9YHAIT9CILPVN"

def enviar_dados(temperatura, umidade):
    url = f"https://api.thingspeak.com/update?api_key={API_KEY}&field1={temperatura}&field2={umidade}"

    resposta = requests.get(url)

    print("Temperatura enviada:", temperatura)
    print("Umidade enviada:", umidade)

    print("Resposta da API:", resposta.text)

    print("------------------------------")

    temperatura = round(random.uniform(20, 30), 2)
    umidade = round(random.uniform(50, 70), 2)

    enviar_dados(temperatura, umidade)




@app.get("/")
def listar_registros():
    
    conexao = conectar()
    
    cursor = conexao.cursor(dictionary=true)
    
    cursor.execute("SELECT id, temperatura, umidade FROM registros ORDER BY id ASC")
    
    clientes = cursor.fetchall()
    
    cursor.close()
    conexao.close()
    
    return render_template("index.html", clientes=clientes)


@app.get("/novo")
def novo_cliente_form():
    return render_template(
        "form.html",
        modo="novo",
        clientes={"id": "", "nome": "", "telefone": "", "endereco": "", "email": ""},
    )

@app.post("/novo")
def novo_cliente_salvar():
    nome = request.form.get("nome", "").strip()
    telefone = request.form.get("telefone", "").strip()
    endereco = request.form.get("endereco", "").strip()
    email = request.form.get("email", "").strip()
    
    if nome == "" or email == "":
        flash("Preencha pelo menos Nome e E-mail.", "erro")
        
        return redirect(url_for("novo_clinte_form"))
    
    conexao - conexao.cursor()
    
    cursor.close()
    conexao.close()
    
    flash("Cliente cadastrado com sucesso!", "Sucesso")
    
    return redirect(url_for("Listar_clientes"))


@app.get("/editar/<int:cliente_id>")
def editar_cliente_form(cliente_id):
    conexao = conectar()

    cursor = conexao.cursor(dictionary=True)

    cursor.execute(
        "SELECT id, nome, telefone, endereco, email FROM clientes WHERE id = %s",
        (cliente_id,)
    )

    cliente = cursor.fetchone()

    cursor.close()
    conexao.close()

    if cliente is None:
        flash("Cliente não encontrado.", "erro")
        return redirect(url_for("listar_clientes"))

    return render_template("form.html", modo="editar", cliente=cliente)

@app.post("/editar/<int:cliente_id>")
def editar_cliente_salvar(cliente_id):
    nome = request.form.get("nome", "").strip()
    telefone = request.form.get("telefone", "").strip()
    endereco = request.form.get("endereco", "").strip()
    email = request.form.get("email", "").strip()

    if nome == "" or email == "":
        flash("Preencha pelo menos Nome e E-mail.", "erro")
        return redirect(url_for("editar_cliente_form", cliente_id=cliente_id))

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "UPDATE clientes SET nome=%s, telefone=%s, endereco=%s, email=%s WHERE id=%s",
        (nome, telefone, endereco, email, cliente_id),
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    flash("Cliente atualizado com sucesso!", "sucesso")

    return redirect(url_for("listar_clientes"))





if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=FLASK_DEBUG)