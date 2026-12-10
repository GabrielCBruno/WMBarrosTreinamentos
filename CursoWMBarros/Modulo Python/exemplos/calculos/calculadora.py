from flask import request, jsonify, Blueprint

calculadora_bp = Blueprint('calculadora', __name__) 

@calculadora_bp.post("/soma")
def somar():
    dados = request.get_json()

    numero1 = dados.get("numero1")
    numero2 = dados.get("numero2")

    resultado = numero1 + numero2
    return jsonify({"resultado": resultado}) 

@calculadora_bp.post("/subtracao")
def subtrair():
    dados = request.get_json()

    numero1 = dados.get("numero1")
    numero2 = dados.get("numero2")

    resultado = numero1 - numero2
    return jsonify({"resultado": resultado}) 

@calculadora_bp.post("/divisao")
def dividir():
    dados = request.get_json()

    numero1 = dados.get("numero1")
    numero2 = dados.get("numero2")

    resultado = numero1 / numero2
    return jsonify({"resultado": resultado}) 

@calculadora_bp.post("/multiplicacao")
def subtrair():
    dados = request.get_json()

    numero1 = dados.get("numero1")
    numero2 = dados.get("numero2")

    resultado = numero1 * numero2
    return jsonify({"resultado": resultado}) 


