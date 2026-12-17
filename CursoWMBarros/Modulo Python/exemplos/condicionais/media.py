from flask import request, jsonify, Blueprint

media_bp = Blueprint("media_bp", __name__)

@media_bp.post("/calculo_media")
def calcular_media():
    try:
        dados = request.get_json()
        nome = dados.get("nome").strip()
        nota1 = float(dados.get("nota1"))
        nota2 = float(dados.get("nota2"))
        nota3 = float(dados.get("nota3"))
        nota4 = float(dados.get("nota4"))

        if nome == "":
            return jsonify({"Resultado" : "O nome está vazio!Por favor preencher"}), 400
        
        if nota1 < 0 or nota1 > 100:
            return jsonify({"Resultado" : "A nota deve ser maior que zero e menor que cem!"}), 400

        if nota2 < 0 or nota2 > 100:
            return jsonify({"Resultado" : "A nota deve ser maior que zero e menor que cem!"}), 400
        
        if nota3 < 0 or nota3 > 100:
            return jsonify({"Resultado" : "A nota deve ser maior que zero e menor que cem!"}), 400
        
        if nota4 < 0 or nota4 > 100:
            return jsonify({"Resultado" : "A nota deve ser maior que zero e menor que cem!"}), 400

        media = (nota1 + nota2 + nota3 + nota4)/4

        if 0 <= media < 40:
            classificacao = "Reprovado"
        elif 40 <= media < 60:
            classificacao = "Exame"
        else:
            classificacao = "Aprovado"
        return jsonify({
            "Nome" : nome,
            "Média" : media,
            "Classificacao" : classificacao
        })

    except ValueError:
        return jsonify({"Resultado" : "As notas devem ser númericas"}), 400
    except Exception as e:
        return jsonify({"Resultado" : f"Ocorreu um erro: {str(e)}"}), 500