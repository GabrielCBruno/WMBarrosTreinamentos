from flask import Flask, request, jsonify
from exemplos.calculos.calculadora import calculadora_bp

app = Flask(__name__) # __name__ entrega o caminho para localizar esse arquivo atual 

app.register_blueprint(calculadora_bp)

@app.get("/estou-aqui")
def inicial():
<<<<<<< HEAD
    return "Seja bem-vindo ao módulo Python!"
=======
    return "Seja bem-vindo ao módulo Python!"

@app.post("/soma")
def somar():
    dados = request.get_json()

    numero1 = dados.get("numero1")
    numero2 = dados.get("numero2")

    resultado = numero1 + numero2
    return jsonify({"resultado": resultado})

@app.post("/subtraia")
def subtrair():
    dados = request.get_json()

    numero1 = dados.get("numero1")
    numero2 = dados.get("numero2")

    resultado = numero1 - numero2
    return jsonify({"resultado": resultado})
>>>>>>> parent of 4b3255a (add)
