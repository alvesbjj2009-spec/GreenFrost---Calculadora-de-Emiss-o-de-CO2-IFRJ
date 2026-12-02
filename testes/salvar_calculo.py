import mysql.connector
from getpass import getpass
from calculos import calcular_consumo, calcular_emissao

# Dados de teste
potencia = 7780
horas = 156
fator = 0.0385  # Valor fictício

# Realizar os cálculos
consumo = calcular_consumo(potencia, horas)
emissao = calcular_emissao(consumo, fator)

# Conectar ao MySQL
senha = getpass("Digite a senha do MySQL: ")

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password=senha,
    database="calculadora_ifrj"
)

cursor = conexao.cursor()

try:
    # Inserir o cálculo principal
    sql = """
    INSERT INTO calculos
    (tipo, fator_emissao, emissao_co2)
    VALUES (%s, %s, %s)
    """

    cursor.execute(sql, ("ar_condicionado", fator, emissao))

    # Recuperar o ID gerado
    id_calculo = cursor.lastrowid

    # Inserir os dados do ar-condicionado
    sql_ar = """
    INSERT INTO calculo_ar_condicionado
    (id_calculo, potencia_total_w, horas_mes, consumo_kwh)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(sql_ar, (id_calculo, potencia, horas, consumo))

    # Confirmar as inserções
    conexao.commit()

    print("Cálculo salvo com sucesso!")
    print(f"ID do cálculo: {id_calculo}")
    print(f"Consumo: {consumo:.2f} kWh")
    print(f"Emissão de CO₂: {emissao:.4f} kg")

except mysql.connector.Error as erro:
    conexao.rollback()
    print("Erro ao salvar o cálculo:", erro)

finally:
    cursor.close()
    conexao.close()