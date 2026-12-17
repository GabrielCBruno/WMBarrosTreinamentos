from flask import request, jsonify, Blueprint

calculadora_2_bp = Blueprint("calculadora_2", __name__)

@calculadora_2_bp.post("/calculadora_resposta")
def calcular():
    try:
        dados = request.get_json()
        numero1 = float(dados.get("n1"))
        numero2 = float(dados.get("n2"))
        operador = dados.get("op")
        
        if operador == "+":
            res = numero1 + numero2
        elif operador == "-":
            res = numero1 - numero2
        elif operador == "x":
            res = numero1 * numero2
        elif operador == "/":
            if numero2 == 0:
                return jsonify({"Resultado" : "Nenhum número pode ser dividido por zero!"}), 400
            res = numero1 / numero2
        else:
            res = "Operador inexistente"
        
        return jsonify({"Resultado" : res})
    except ValueError:
        return jsonify({"Resultado" : "Revise as informações, os valores devem ser númericos!"}), 400
    except Exception as e:
        return jsonify({"Resultado" : f"Ocorreu um erro no código! {str(e)}"}), 500
    