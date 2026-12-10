from flask import Flask, request, jsonify
from exemplos.calculos.calculadora import calculadora_bp

app = Flask(__name__) # __name__ entrega o caminho para localizar esse arquivo atual 

app.register_blueprint(calculadora_bp)

@app.get("/estou-aqui")
def inicial():
    return "Seja bem-vindo ao módulo Python!"