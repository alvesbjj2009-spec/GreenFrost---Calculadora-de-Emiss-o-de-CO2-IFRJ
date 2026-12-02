import mysql.connector
from getpass import getpass
from calculos import calcular_emissao

# Dados fictícios para teste
consumo = 500
fator = 0.0385

# Calcular emissão de CO2
emissao = calcular_emissao(consumo, fator)

# Conectar ao banco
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

    cursor.execute(sql, ("energia", fator, emissao))

    # Recuperar o ID
    id_calculo = cursor.lastrowid

    # Inserir o consumo de energia
    sql_energia = """
    INSERT INTO calculo_energia
    (id_calculo, consumo_kwh)
    VALUES (%s, %s)
    """

    cursor.execute(sql_energia, (id_calculo, consumo))

    conexao.commit()

    print("Cálculo de energia salvo com sucesso!")
    print(f"ID: {id_calculo}")
    print(f"Consumo: {consumo:.2f} kWh")
    print(f"Emissão de CO₂: {emissao:.4f} kg")

except mysql.connector.Error as erro:
    conexao.rollback()
    print("Erro ao salvar:", erro)

finally:
    cursor.close()
    conexao.close()