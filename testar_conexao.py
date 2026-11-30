from src.database.conexao import Conexao

objeto_conexao = Conexao()
conexao, cursor = Conexao().conectar()

print(conexao)