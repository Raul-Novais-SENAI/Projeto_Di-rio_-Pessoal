import mysql.connector

class Conexao:
    def __init__(self):
        pass

    @staticmethod
    def conectar():
        try:
            conexao = mysql.connector.connect(
                host="localhost",
                port="3306",
                user="root",
                password="root",
                database="diario_raul")
            cursor = conexao.cursor(dictionary=True)
            return conexao, cursor
        except Exception as e:
            print(f"erro ao conectar ao banco: {e} ")
            return None,None