from flask import request, jsonify, Blueprint

calculadora_2_bp = Blueprint("calculadora_2", __name__)

@calculadora_2_bp.post("/calculadora_resposta")
def calcular():
    dados = request.get_json()
    numero1 = dados.get("n1")
    numero2 = dados.get("n2")
    operador = dados.get("op")

    if operador == "+":
        res = numero1 + numero2
    elif operador == "-":
        res = numero1 - numero2
    elif operador == "x":
        res = numero1 * numero2
    elif operador == "/":
        res = numero1 / numero2
    else:
        res = "Operador inexistente"

    return jsonify({"Resultado" : res})