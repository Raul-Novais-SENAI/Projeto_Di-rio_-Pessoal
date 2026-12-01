from src.database.conexao import Conexao


class DiarioModel:
    @staticmethod
    def _proximo_id(cursor) -> int:
        cursor.execute("SELECT COALESCE(MAX(id_diario), 0) + 1 AS proximo_id FROM tb_diario")
        linha = cursor.fetchone()
        if isinstance(linha, dict):
            return int(linha["proximo_id"])
        return int(linha[0]) if linha else 1

    @staticmethod
    def criar(login: str, titulo: str, data: str, conteudo: str) -> bool:
        conexao, cursor = Conexao().conectar()
        if conexao is None:
            return False
        try:
            novo_id = DiarioModel._proximo_id(cursor)
            cursor.execute(
                """
                INSERT INTO tb_diario (id_diario, titulo, data, conteudo, login)
                VALUES (%s, %s, %s, %s, %s)
                """,
                [novo_id, titulo, data, conteudo, login],
            )
            conexao.commit()
            return True
        except Exception as e:
            print(f"Erro ao inserir em tb_diario: {e}")
            return False
        finally:
            if conexao:
                conexao.close()

    @staticmethod
    def listar(login: str, palavra_chave: str = "") -> list:
        conexao, cursor = Conexao().conectar()
        if conexao is None:
            return []
        try:
            if palavra_chave.strip():
                termo = f"%{palavra_chave.strip()}%"
                cursor.execute(
                    """
                    SELECT id_diario, titulo, data, conteudo, login
                    FROM tb_diario
                    WHERE login = %s
                      AND (titulo LIKE %s OR conteudo LIKE %s)
                    ORDER BY data DESC, id_diario DESC
                    """,
                    [login, termo, termo],
                )
            else:
                cursor.execute(
                    """
                    SELECT id_diario, titulo, data, conteudo, login
                    FROM tb_diario
                    WHERE login = %s
                    ORDER BY data DESC, id_diario DESC
                    """,
                    [login],
                )
            return cursor.fetchall() or []
        except Exception as e:
            print(f"Erro ao consultar tb_diario: {e}")
            return []
        finally:
            if conexao:
                conexao.close()

    @staticmethod
    def atualizar(id_diario: int, login: str, titulo: str, data: str, conteudo: str) -> bool:
        conexao, cursor = Conexao().conectar()
        if conexao is None:
            return False
        try:
            cursor.execute(
                """
                UPDATE tb_diario
                SET titulo = %s, data = %s, conteudo = %s
                WHERE id_diario = %s AND login = %s
                """,
                [titulo, data, conteudo, id_diario, login],
            )
            conexao.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Erro ao atualizar tb_diario: {e}")
            return False
        finally:
            if conexao:
                conexao.close()

    @staticmethod
    def excluir(id_diario: int, login: str) -> bool:
        conexao, cursor = Conexao().conectar()
        if conexao is None:
            return False
        try:
            cursor.execute(
                """
                DELETE FROM tb_diario
                WHERE id_diario = %s AND login = %s
                """,
                [id_diario, login],
            )
            conexao.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Erro ao excluir de tb_diario: {e}")
            return False
        finally:
            if conexao:
                conexao.close()