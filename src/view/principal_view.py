from datetime import date
import flet as ft
from src.model.diario_model import DiarioModel


# Tela principal do diário no padrão rústico da imagem de referência
class PrincipalView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/principal"
        # Fundo rústico oliva/mostarda envelhecido igual à imagem de referência
        self.bgcolor = "#A99E6B"
        self.scroll = ft.ScrollMode.AUTO
        self.padding = 24

        # Recupera o usuário logado na sessão (com fallback para "Raul")
        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        self.login_atual = dados_usuario.get("login") or dados_usuario.get("usuario") or "Raul"
        # None = criando nova entrada; int = editando uma entrada existente
        self.id_editando = None

        # Campo de título integrado ao fundo rústico com borda preta grossa e texto cursivo tamanho 30
        self.campo_titulo = ft.TextField(
            label="Título",
            expand=True,
            bgcolor="transparent",
            color="#1C1C1C",
            border_width=3,
            focused_border_width=4,
            border_radius=4,
            border_color="#1C1C1C",
            focused_border_color="#1C1C1C",
            text_style=ft.TextStyle(color="#1C1C1C", size=30, font_family="CursivaRefinada"),
            label_style=ft.TextStyle(color="#3A3624", size=30, font_family="CursivaRefinada"),
        )

        # Campo de data no padrão AAAA-MM-DD com a mesma estética rústica
        self.campo_data = ft.TextField(
            label="Data (AAAA-MM-DD)",
            value=str(date.today()),
            width=260,
            bgcolor="transparent",
            color="#1C1C1C",
            border_width=3,
            focused_border_width=4,
            border_radius=4,
            border_color="#1C1C1C",
            focused_border_color="#1C1C1C",
            text_style=ft.TextStyle(color="#1C1C1C", size=30, font_family="CursivaRefinada"),
            label_style=ft.TextStyle(color="#3A3624", size=30, font_family="CursivaRefinada"),
        )

        # Campo de conteúdo expandido na largura e com várias linhas para escrever confortavelmente
        self.campo_conteudo = ft.TextField(
            label="Conteúdo",
            expand=True,
            multiline=True,
            min_lines=5,
            max_lines=9,
            bgcolor="transparent",
            color="#1C1C1C",
            border_width=3,
            focused_border_width=4,
            border_radius=4,
            border_color="#1C1C1C",
            focused_border_color="#1C1C1C",
            text_style=ft.TextStyle(color="#1C1C1C", size=30, font_family="CursivaRefinada"),
            label_style=ft.TextStyle(color="#3A3624", size=30, font_family="CursivaRefinada"),
        )

        # Botão branco arredondado para salvar ou atualizar entrada (mesmo estilo dos botões da imagem)
        self.btn_salvar = ft.Button(
            content=ft.Text(
                "Salvar entrada",
                color="#1C1C1C",
                size=30,
                font_family="CursivaRefinada",
                text_align=ft.TextAlign.CENTER,
            ),
            bgcolor="#F4F4F2",
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=25),
            ),
            on_click=self.salvar,
        )

        # Botão branco arredondado para limpar o formulário
        self.btn_limpar = ft.Button(
            content=ft.Text(
                "Limpar",
                color="#1C1C1C",
                size=30,
                font_family="CursivaRefinada",
                text_align=ft.TextAlign.CENTER,
            ),
            bgcolor="#F4F4F2",
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=25),
            ),
            on_click=self.limpar,
        )

        # Campo de busca por palavra-chave no título ou conteúdo
        self.campo_busca = ft.TextField(
            label="Buscar palavra-chave (título ou conteúdo)",
            expand=True,
            on_submit=self.buscar,
            bgcolor="transparent",
            color="#1C1C1C",
            border_width=3,
            focused_border_width=4,
            border_radius=4,
            border_color="#1C1C1C",
            focused_border_color="#1C1C1C",
            text_style=ft.TextStyle(color="#1C1C1C", size=30, font_family="CursivaRefinada"),
            label_style=ft.TextStyle(color="#3A3624", size=30, font_family="CursivaRefinada"),
        )

        # Botão branco arredondado para buscar entradas
        self.btn_buscar = ft.Button(
            content=ft.Text(
                "Buscar",
                color="#1C1C1C",
                size=30,
                font_family="CursivaRefinada",
                text_align=ft.TextAlign.CENTER,
            ),
            bgcolor="#F4F4F2",
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=25),
            ),
            on_click=self.buscar,
        )

        # Botão branco arredondado para mostrar todas as entradas
        self.btn_limpar_busca = ft.Button(
            content=ft.Text(
                "Mostrar tudo",
                color="#1C1C1C",
                size=30,
                font_family="CursivaRefinada",
                text_align=ft.TextAlign.CENTER,
            ),
            bgcolor="#F4F4F2",
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=25),
            ),
            on_click=self.limpar_busca,
        )

        # Coluna que receberá os cartões das entradas salvas no banco
        self.lista_entradas = ft.Column(spacing=14)

        # Estrutura visual da tela principal
        self.controls = [
            ft.Text(
                f"Diário do Raul — {self.login_atual} 📔🖊",
                size=30,
                weight=ft.FontWeight.BOLD,
                color="#1C1C1C",
                font_family="CursivaRefinada",
            ),
            ft.Row([self.campo_titulo, self.campo_data]),
            # Row com expand=True para o campo de conteúdo ocupar toda a largura disponível
            ft.Row([self.campo_conteudo], expand=True),
            ft.Row([self.btn_salvar, self.btn_limpar], spacing=12),
            ft.Divider(color="#1C1C1C", thickness=2),
            ft.Row([self.campo_busca, self.btn_buscar, self.btn_limpar_busca], spacing=12),
            self.lista_entradas,
        ]

        # Carrega as entradas do usuário ao abrir a tela
        self.carregar_entradas()

    # Exibe mensagens de aviso em SnackBar
    def _avisar(self, texto: str, cor: str = "#1C1C1C"):
        snackbar = ft.SnackBar(
            content=ft.Text(
                texto,
                color="#F4F4F2",
                size=30,
                font_family="CursivaRefinada",
            ),
            bgcolor=cor,
        )
        self.pagina.overlay.append(snackbar)
        snackbar.open = True
        self.pagina.update()

    # Limpa os campos do formulário e volta o botão para "Salvar entrada"
    def limpar(self, e=None):
        self.id_editando = None
        self.campo_titulo.value = ""
        self.campo_data.value = str(date.today())
        self.campo_conteudo.value = ""
        self.btn_salvar.content = ft.Text(
            "Salvar entrada",
            color="#1C1C1C",
            size=30,
            font_family="CursivaRefinada",
            text_align=ft.TextAlign.CENTER,
        )
        self.pagina.update()

    # Cria uma nova entrada ou atualiza uma já existente no banco de dados
    def salvar(self, e):
        titulo = (self.campo_titulo.value or "").strip()
        data_str = (self.campo_data.value or "").strip()
        conteudo = (self.campo_conteudo.value or "").strip()

        if not titulo or not data_str or not conteudo:
            self._avisar("Preencha título, data e conteúdo!", "#5C2A2A")
            return

        if self.id_editando is None:
            ok = DiarioModel.criar(self.login_atual, titulo, data_str, conteudo)
            msg = "Entrada cadastrada com sucesso!"
        else:
            ok = DiarioModel.atualizar(self.id_editando, self.login_atual, titulo, data_str, conteudo)
            msg = "Entrada atualizada com sucesso!"

        if ok:
            self._avisar(msg, "#2E5A36")
            self.limpar()
            self.carregar_entradas(self.campo_busca.value or "")
        else:
            self._avisar("Erro ao salvar no banco. Verifique data (AAAA-MM-DD) e conexão.", "#7A2828")

    # Filtra as entradas usando a palavra-chave informada
    def buscar(self, e=None):
        self.carregar_entradas(self.campo_busca.value or "")

    # Limpa a busca e exibe todas as entradas novamente
    def limpar_busca(self, e=None):
        self.campo_busca.value = ""
        self.carregar_entradas("")

    # Preenche o formulário com os dados da entrada selecionada para edição
    def preparar_edicao(self, registro: dict):
        self.id_editando = registro["id_diario"]
        self.campo_titulo.value = registro["titulo"] or ""
        self.campo_data.value = str(registro["data"])
        self.campo_conteudo.value = registro["conteudo"] or ""
        self.btn_salvar.content = ft.Text(
            "Atualizar entrada",
            color="#1C1C1C",
            size=30,
            font_family="CursivaRefinada",
            text_align=ft.TextAlign.CENTER,
        )
        self.pagina.update()

    # Exclui uma entrada pelo id_diario e atualiza a lista
    def excluir(self, id_diario: int):
        if DiarioModel.excluir(id_diario, self.login_atual):
            self._avisar("Entrada excluída.", "#2E5A36")
            self.carregar_entradas(self.campo_busca.value or "")
        else:
            self._avisar("Erro ao excluir entrada.", "#7A2828")

    # Busca as entradas no banco e monta os cartões rústicos na tela
    def carregar_entradas(self, palavra_chave: str = ""):
        registros = DiarioModel.listar(self.login_atual, palavra_chave)
        self.lista_entradas.controls.clear()

        if not registros:
            self.lista_entradas.controls.append(
                ft.Text(
                    "Nenhuma entrada encontrada para esse filtro.",
                    italic=True,
                    color="#1C1C1C",
                    size=30,
                    font_family="CursivaRefinada",
                )
            )
        else:
            for reg in registros:
                id_atual = reg["id_diario"]
                # Cartão rústico no mesmo tom oliva com borda preta grossa e texto escuro
                card = ft.Card(
                    bgcolor="#A99E6B",
                    content=ft.Container(
                        padding=16,
                        bgcolor="#A99E6B",
                        border=ft.Border.all(3, "#1C1C1C"),
                        border_radius=6,
                        content=ft.Column([
                            ft.Row(
                                [
                                    ft.Text(
                                        reg["titulo"] or "(Sem título)",
                                        weight=ft.FontWeight.BOLD,
                                        size=30,
                                        color="#1C1C1C",
                                        font_family="CursivaRefinada",
                                    ),
                                    ft.Text(
                                        f"#{id_atual} | {reg['data']}",
                                        size=30,
                                        color="#3A3624",
                                        font_family="CursivaRefinada",
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            ft.Text(
                                reg["conteudo"] or "",
                                color="#1C1C1C",
                                size=30,
                                font_family="CursivaRefinada",
                            ),
                            ft.Row([
                                ft.Button(
                                    content=ft.Text(
                                        "Editar",
                                        color="#1C1C1C",
                                        size=30,
                                        font_family="CursivaRefinada",
                                    ),
                                    bgcolor="#F4F4F2",
                                    style=ft.ButtonStyle(
                                        shape=ft.RoundedRectangleBorder(radius=25),
                                    ),
                                    on_click=lambda e, item=reg: self.preparar_edicao(item),
                                ),
                                ft.Button(
                                    content=ft.Text(
                                        "Excluir",
                                        color="#1C1C1C",
                                        size=30,
                                        font_family="CursivaRefinada",
                                    ),
                                    bgcolor="#F4F4F2",
                                    style=ft.ButtonStyle(
                                        shape=ft.RoundedRectangleBorder(radius=25),
                                    ),
                                    on_click=lambda e, eid=id_atual: self.excluir(eid),
                                ),
                            ], spacing=12),
                        ]),
                    ),
                )
                self.lista_entradas.controls.append(card)

        self.pagina.update()