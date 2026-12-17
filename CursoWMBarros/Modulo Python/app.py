from flask import Flask, request, jsonify
from exemplos.calculos.calculadora import calculadora_bp
from exemplos.condicionais.calculadora_2 import calculadora_2_bp
from exemplos.condicionais.media import media_bp

app = Flask(__name__)

app.register_blueprint(calculadora_bp)
app.register_blueprint(calculadora_2_bp)
app.register_blueprint(media_bp)

@app.get("/estou-aqui")
def inicial():
    return "Seja bem-vindo ao módulo Python!"