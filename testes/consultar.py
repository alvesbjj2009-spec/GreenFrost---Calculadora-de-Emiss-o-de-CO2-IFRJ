import mysql.connector
from getpass import getpass

senha = getpass("Digite a senha do MySQL: ")

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password=senha,
    database="calculadora_ifrj"
)

cursor = conexao.cursor()

cursor.execute("SELECT * FROM calculo_ar_condicionado")

resultados = cursor.fetchall()

for registro in resultados:
    print(registro)

cursor.close()
conexao.close()
