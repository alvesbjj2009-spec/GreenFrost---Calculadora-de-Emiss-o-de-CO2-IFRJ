import mysql.connector  # type: ignore
from getpass import getpass

senha = getpass("Digite a senha do MySQL: ")

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password=senha,
    database="calculadora_ifrj"
)

print("Conexão realizada com sucesso!")

conexao.close()