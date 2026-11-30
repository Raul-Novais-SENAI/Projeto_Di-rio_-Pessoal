# Importa a classe Conexao responsável por abrir a comunicação com o banco de dados
from src.database.conexao import Conexao

# Define a classe Usuario que reúne as operações de banco de dados ligadas ao usuário
class Login:
    # Método construtor da classe; não inicializa nenhum atributo (pass = vazio)
    def __init__(self):
        pass


    # Decorador que permite chamar Usuario.cadastrar(...) direto pela classe, sem precisar criar um objeto antes
    @staticmethod
    # Método para inserir um novo usuário no banco; recebe login e senha (strings) e retorna True ou False (bool)
    def cadastrar(login: str, senha: str) -> bool:
        # Abre a conexão com o banco e obtém o objeto de conexão e o cursor (que executa os comandos SQL)
        conexao, cursor = Conexao().conectar()


        # Verifica se a conexão falhou (retornou None)
        if conexao == None:
            print("Erro ao tentar conectar!")
            return False  # Encerra a função indicando que o cadastro falhou


        # Bloco try/except para capturar e tratar possíveis erros na execução do SQL
        try:
            # Executa o comando SQL de inserção na tabela tb_usuarios
            # Os '%s' são marcadores de segurança (placeholders) substituídos pelos valores da lista [login, senha]
            cursor.execute(
                """
                        INSERT INTO tb_cadastros(login, senha)
                       VALUES (%s, %s)
                       """,
                [login, senha],
            )
            # Confirma e salva permanentemente a alteração (INSERT) no banco de dados
            conexao.commit()
            # Fecha a conexão com o banco para liberar recursos
            conexao.close()
            # Retorna True indicando que o cadastro foi realizado com sucesso
            return True


        # Caso ocorra qualquer erro durante o INSERT (ex: usuário duplicado, falha no banco)
        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")  # Exibe a mensagem detalhada do erro no terminal
            return False  # Retorna False indicando que o cadastro falhou


    # Decorador que permite chamar Usuario.verificar(...) direto pela classe, sem instanciar Usuario()
    @staticmethod
    # Método para validar o login; recebe login e senha (strings) e retorna os dados encontrados (dict) ou None
    def verificar(login: str, senha: str) -> dict:
        # Abre a conexão com o banco e obtém a conexão e o cursor
        conexao, cursor = Conexao().conectar()


        # Verifica se a conexão falhou
        if conexao == None:
            print("Erro ao tentar conectar!")
            return None  # Retorna None pois não foi possível consultar o banco


        # Executa a consulta SQL buscando id_usuario, usuario e senha onde o usuário e a senha batem com os informados
        cursor.execute(
            """
                        SELECT login, senha FROM tb_cadastros
                       WHERE login = %s
                       AND senha = %s;
                       """,
            [login, senha],
        )
        # Busca apenas o primeiro registro encontrado pela consulta (ou None, se não encontrar ninguém)
        resultado = cursor.fetchone()


        # Fecha a conexão com o banco de dados
        conexao.close()
        # Retorna o registro do usuário encontrado (ou None, caso login/senha estejam incorretos)
        return resultado