import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def salvar_calculo(tipo, fator, emissao, consumo,
                   potencia=None, horas=None):

    conexao = mysql.connector.connect(
    host=os.environ["MYSQL_HOST"],
    port=int(os.environ["MYSQL_PORT"]),
    user=os.environ["MYSQL_USER"],
    password=os.environ["MYSQL_PASSWORD"],
    database=os.environ["MYSQL_DATABASE"]
)

    cursor = conexao.cursor()

    try:
        sql = """
        INSERT INTO calculos
        (tipo, fator_emissao, emissao_co2)
        VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (tipo, fator, emissao))
        id_calculo = cursor.lastrowid

        if tipo == "energia":
            sql = """
            INSERT INTO calculo_energia
            (id_calculo, consumo_kwh)
            VALUES (%s, %s)
            """

            cursor.execute(sql, (id_calculo, consumo))

        elif tipo == "ar_condicionado":
            sql = """
            INSERT INTO calculo_ar_condicionado
            (id_calculo, potencia_total_w,
             horas_mes, consumo_kwh)
            VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                sql, (id_calculo, potencia, horas, consumo)
            )

        conexao.commit()
        return id_calculo

    except mysql.connector.Error:
        conexao.rollback()
        raise

    finally:
        cursor.close()
        conexao.close()
