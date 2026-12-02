from flask import Flask, jsonify, request, render_template
from calculos import calcular_consumo, calcular_emissao, FATOR_EMISSAO
from banco import salvar_calculo
from math import isfinite
import mysql.connector

app = Flask(__name__)

POTENCIA_MAXIMA = 100_000_000
HORAS_MAXIMAS = 744
CONSUMO_MAXIMO = 99_999_999
EMISSAO_MAXIMA = 99_999_999



@app.route("/")
def inicio():
    return render_template("index.html")


# Rota de ar-condicionado
@app.route("/calcular/ar-condicionado", methods=["POST"])
def calcular_ar_condicionado():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em JSON."}), 400

    try:
        potencia = float(dados["potencia"])
        horas = float(dados["horas"])
        fator = FATOR_EMISSAO

        if not all(isfinite(v) and v >= 0
                   for v in (potencia, horas, fator)):
            return jsonify({"erro": "Valores inválidos."}), 400

    except (KeyError, TypeError, ValueError, OverflowError):
        return jsonify({"erro": "Dados inválidos ou incompletos."}), 400

    if potencia > POTENCIA_MAXIMA or horas > HORAS_MAXIMAS:
        return jsonify({
            "erro": "Potência ou horas acima do limite permitido."
        }), 400
    
    consumo = calcular_consumo(potencia, horas)
    emissao = calcular_emissao(consumo, fator)

    if not isfinite(consumo) or not isfinite(emissao):
        return jsonify({"erro": "Resultado inválido."}), 400

    if consumo > CONSUMO_MAXIMO or emissao > EMISSAO_MAXIMA:
        return jsonify({
        "erro": "Resultado acima do limite permitido."
    }), 400

    try:
        id_calculo = salvar_calculo(
            "ar_condicionado",
            fator,
            emissao,
            consumo,
            potencia,
            horas
        )

    except (mysql.connector.Error, KeyError):
        app.logger.exception("Erro ao salvar cálculo")
        return jsonify({"erro": "Erro ao salvar no banco."}), 500

    return jsonify({
        "id_calculo": id_calculo,
        "consumo_kwh": round(consumo, 4),
        "emissao_co2": round(emissao, 4),
        "mensagem": "Cálculo salvo com sucesso!"
    }), 201


# Rota de energia
@app.route("/calcular/energia", methods=["POST"])
def calcular_energia():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em JSON."}), 400

    try:
        consumo = float(dados["consumo_kwh"])
        fator = FATOR_EMISSAO

        if not all(isfinite(v) and v >= 0
                   for v in (consumo, fator)):
            return jsonify({"erro": "Valores inválidos."}), 400

    except (KeyError, TypeError, ValueError, OverflowError):
        return jsonify({"erro": "Dados inválidos ou incompletos."}), 400

    if consumo > CONSUMO_MAXIMO:
        return jsonify({
        "erro": "Consumo acima do limite permitido."
    }), 400

    emissao = calcular_emissao(consumo, fator)

    if not isfinite(emissao):
        return jsonify({"erro": "Resultado inválido."}), 400

    if emissao > EMISSAO_MAXIMA:
        return jsonify({
        "erro": "Emissão acima do limite permitido."
    }), 400

    try:
        id_calculo = salvar_calculo(
            "energia",
            fator,
            emissao,
            consumo
        )

    except (mysql.connector.Error, KeyError):
        app.logger.exception("Erro ao salvar cálculo")
        return jsonify({"erro": "Erro ao salvar no banco."}), 500

    return jsonify({
        "id_calculo": id_calculo,
        "consumo_kwh": round(consumo, 4),
        "emissao_co2": round(emissao, 4),
        "mensagem": "Cálculo salvo com sucesso!"
    }), 201


if __name__ == "__main__":
    app.run(debug=False)
