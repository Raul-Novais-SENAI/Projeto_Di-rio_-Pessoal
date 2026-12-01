from datetime import date
import flet as ft
from src.model.diario_model import DiarioModel


class PrincipalView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/principal"
        self.bgcolor = "#FF0000"
        self.scroll = ft.ScrollMode.AUTO

        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        self.login_atual = dados_usuario.get("login") or dados_usuario.get("usuario") or "Raul"
        self.id_editando = None

        self.campo_titulo = ft.TextField(label="Título", expand=True)
        self.campo_data = ft.TextField(
            label="Data (AAAA-MM-DD)",
            value=str(date.today()),
            width=180,
        )
        self.campo_conteudo = ft.TextField(
            label="Conteúdo",
            multiline=True,
            min_lines=3,
            max_lines=6,
        )

        self.btn_salvar = ft.Button(content="Salvar entrada", on_click=self.salvar)
        self.btn_limpar = ft.Button(content="Limpar", on_click=self.limpar)

        self.campo_busca = ft.TextField(
            label="Buscar palavra-chave (título ou conteúdo)",
            expand=True,
            on_submit=self.buscar,
        )
        self.btn_buscar = ft.Button(content="Buscar", on_click=self.buscar)
        self.btn_limpar_busca = ft.Button(content="Mostrar tudo", on_click=self.limpar_busca)

        self.lista_entradas = ft.Column(spacing=10)

        self.controls = [
            ft.Text(f"Diário Pessoal — {self.login_atual}", size=20, weight=ft.FontWeight.BOLD),
            ft.Row([self.campo_titulo, self.campo_data]),
            self.campo_conteudo,
            ft.Row([self.btn_salvar, self.btn_limpar]),
            ft.Divider(),
            ft.Row([self.campo_busca, self.btn_buscar, self.btn_limpar_busca]),
            self.lista_entradas,
        ]

        self.carregar_entradas()

    def _avisar(self, texto: str, cor: str = "#333333"):
        snackbar = ft.SnackBar(content=ft.Text(texto), bgcolor=cor)
        self.pagina.overlay.append(snackbar)
        snackbar.open = True
        self.pagina.update()

    def limpar(self, e=None):
        self.id_editando = None
        self.campo_titulo.value = ""
        self.campo_data.value = str(date.today())
        self.campo_conteudo.value = ""
        self.btn_salvar.content = "Salvar entrada"
        self.pagina.update()

    def salvar(self, e):
        titulo = (self.campo_titulo.value or "").strip()
        data_str = (self.campo_data.value or "").strip()
        conteudo = (self.campo_conteudo.value or "").strip()

        if not titulo or not data_str or not conteudo:
            self._avisar("Preencha título, data e conteúdo!", "#901aa0")
            return

        if self.id_editando is None:
            ok = DiarioModel.criar(self.login_atual, titulo, data_str, conteudo)
            msg = "Entrada cadastrada com sucesso!"
        else:
            ok = DiarioModel.atualizar(self.id_editando, self.login_atual, titulo, data_str, conteudo)
            msg = "Entrada atualizada com sucesso!"

        if ok:
            self._avisar(msg, "#1aa01a")
            self.limpar()
            self.carregar_entradas(self.campo_busca.value or "")
        else:
            self._avisar("Erro ao salvar no banco. Verifique data (AAAA-MM-DD) e conexão.", "#a02a1a")

    def buscar(self, e=None):
        self.carregar_entradas(self.campo_busca.value or "")

    def limpar_busca(self, e=None):
        self.campo_busca.value = ""
        self.carregar_entradas("")

    def preparar_edicao(self, registro: dict):
        self.id_editando = registro["id_diario"]
        self.campo_titulo.value = registro["titulo"] or ""
        self.campo_data.value = str(registro["data"])
        self.campo_conteudo.value = registro["conteudo"] or ""
        self.btn_salvar.content = "Atualizar entrada"
        self.pagina.update()

    def excluir(self, id_diario: int):
        if DiarioModel.excluir(id_diario, self.login_atual):
            self._avisar("Entrada excluída.", "#1aa01a")
            self.carregar_entradas(self.campo_busca.value or "")
        else:
            self._avisar("Erro ao excluir entrada.", "#a02a1a")

    def carregar_entradas(self, palavra_chave: str = ""):
        registros = DiarioModel.listar(self.login_atual, palavra_chave)
        self.lista_entradas.controls.clear()

        if not registros:
            self.lista_entradas.controls.append(
                ft.Text("Nenhuma entrada encontrada para esse filtro.", italic=True)
            )
        else:
            for reg in registros:
                id_atual = reg["id_diario"]
                card = ft.Card(
                    content=ft.Container(
                        padding=12,
                        content=ft.Column([
                            ft.Row(
                                [
                                    ft.Text(reg["titulo"] or "(Sem título)", weight=ft.FontWeight.BOLD, size=16),
                                    ft.Text(f"#{id_atual} | {reg['data']}", size=12),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            ft.Text(reg["conteudo"] or ""),
                            ft.Row([
                                ft.TextButton(
                                    "Editar",
                                    on_click=lambda e, item=reg: self.preparar_edicao(item),
                                ),
                                ft.TextButton(
                                    "Excluir",
                                    on_click=lambda e, eid=id_atual: self.excluir(eid),
                                ),
                            ]),
                        ]),
                    )
                )
                self.lista_entradas.controls.append(card)

        self.pagina.update()