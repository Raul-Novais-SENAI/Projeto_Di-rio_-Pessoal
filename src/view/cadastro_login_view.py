import flet as ft
from src.model.login_model import Login


class CadastroLoginView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/cadastro"
        self.bgcolor = "#BABACA"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        titulo = ft.Text(
            value="Cadastro e Acesso — Diário Pessoal",
            size=18,
            weight=ft.FontWeight.BOLD,
        )

        self.campo_login = ft.TextField(label="Login", width=250)

        self.campo_senha = ft.TextField(
            label="Senha",
            width=250,
            password=True,
            can_reveal_password=True,
            obscuring_character="🌹",
        )

        botao_cadastrar = ft.Button(
            content="CADASTRAR",
            width=250,
            on_click=self.cadastrar,
        )

        botao_entrar = ft.Button(
            content="ENTRAR (JÁ TENHO CADASTRO)",
            width=250,
            on_click=self.entrar,
        )

        botao_ir_diario = ft.Button(
            content="IR PARA O DIÁRIO",
            width=250,
            on_click=self.ir_para_diario,
        )

        self.controls = [
            titulo,
            self.campo_login,
            self.campo_senha,
            botao_cadastrar,
            botao_entrar,
            botao_ir_diario,
        ]

    def _avisar(self, mensagem: str, cor: str = "#333333"):
        snackbar = ft.SnackBar(content=ft.Text(mensagem), bgcolor=cor)
        self.pagina.overlay.append(snackbar)
        snackbar.open = True
        self.pagina.update()

    def _salvar_sessao_e_abrir_diario(self, login: str):
        self.pagina.session.store.set("usuario_logado", {"login": login})
        self.pagina.navigate("/principal")

    def cadastrar(self, e):
        login = (self.campo_login.value or "").strip()
        senha = (self.campo_senha.value or "").strip()

        if not login or not senha:
            self._avisar("Preencha todos os campos!", "#901aa0")
            return

        resultado = Login().cadastrar(login, senha)

        if resultado:
            self._avisar("Cadastro efetuado com sucesso!", "#1aa01a")
            self._salvar_sessao_e_abrir_diario(login)
        else:
            self._avisar(
                "Erro ao cadastrar. Verifique se o login já existe ou a conexão com o banco.",
                "#a02a1a",
            )

    def entrar(self, e):
        login = (self.campo_login.value or "").strip()
        senha = (self.campo_senha.value or "").strip()

        if not login or not senha:
            self._avisar("Informe login e senha para entrar!", "#901aa0")
            return

        usuario = Login().verificar(login, senha)
        if usuario:
            login_confirmado = usuario.get("login") if isinstance(usuario, dict) else login
            self._avisar("Login realizado com sucesso!", "#1aa01a")
            self._salvar_sessao_e_abrir_diario(login_confirmado)
        else:
            self._avisar("Login ou senha inválidos.", "#a02a1a")

    def ir_para_diario(self, e):
        self.pagina.navigate("/principal")