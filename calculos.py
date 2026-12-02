# Fator medio de emissao do SIN de 2025.
# Unidade: kg CO2/kWh.
# Referencia: PNAR - Brasil Participativo.

FATOR_EMISSAO = 0.0461

def calcular_consumo(potencia_w, horas_mes):
    consumo_kwh = (potencia_w * horas_mes) / 1000
    return consumo_kwh


def calcular_emissao(consumo_kwh, fator_emissao):
    emissao_co2 = consumo_kwh * fator_emissao
    return emissao_co2