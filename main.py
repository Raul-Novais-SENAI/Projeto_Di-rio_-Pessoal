import flet as ft
from src.view.cadastro_login_view import CadastroLoginView
from src.view.principal_view import PrincipalView


def main(pagina: ft.Page):
    def ao_mudar_navegacao(evento):
        indice = evento.control.selected_index
        if indice == 0:
            pagina.navigate("/cadastro")
        elif indice == 1:
            pagina.navigate("/principal")
        elif indice == 2:
            pagina.session.store.set("usuario_logado", None)
            pagina.navigate("/cadastro")

    barra_navegacao = ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.PERSON_ADD, label="Cadastro"),
            ft.NavigationBarDestination(icon=ft.Icons.BOOK, label="Diário"),
            ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, label="Sair"),
        ],
        on_change=ao_mudar_navegacao,
    )

    def roteamento(e=None):
        pagina.views.clear()

        if pagina.route == "/cadastro":
            view = CadastroLoginView(pagina)
            view.navigation_bar = barra_navegacao
            pagina.views.append(view)
        elif pagina.route in ("/login", "/principal"):
            view = PrincipalView(pagina)
            view.navigation_bar = barra_navegacao
            pagina.views.append(view)
        else:
            view = CadastroLoginView(pagina)
            view.navigation_bar = barra_navegacao
            pagina.views.append(view)

        pagina.update()

    pagina.on_route_change = roteamento
    roteamento()
    pagina.navigate("/cadastro")


ft.run(main)