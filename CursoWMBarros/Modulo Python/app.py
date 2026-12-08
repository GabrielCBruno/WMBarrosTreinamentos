from flask import Flask, request, jsonify

app = Flask(__name__)

@app.get("/estou-aqui")
def inicial():
    return "Seja bem-vindo ao módulo Python!"

@app.post("/soma")
def somar():
    dados = request.get_json()

    numero1 = dados.get("numero1")
    numero2 = dados.get("numero2")

    resultado = numero1 + numero2
    return jsonify({"resultado": resultado}) #Boas praticas devolver em JSON {variavel/nome : valor}

@app.post("/subtraia")
def subtrair():
    dados = request.get_json()

    numero1 = dados.get("numero1")
    numero2 = dados.get("numero2")

    resultado = numero1 - numero2
    return jsonify({"resultado": resultado}) # jsonify função que devolve um json