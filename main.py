import flet as ft
from src.view.cadastro_login_view import CadastroLoginView
from src.view.principal_view import PrincipalView

def main(pagina: ft.Page):

    def roteamento(e=None):
        pagina.views.clear()

        if pagina.route == "/cadastro":
            tela_cadastro_usuario= CadastroLoginView(pagina)
            pagina.views.append(tela_cadastro_usuario)

        elif pagina.route == "/login":
            tela_login_usuario = PrincipalView (pagina)
            pagina.views.append(tela_login_usuario)

        pagina.update()

    pagina.on_route_change = roteamento

    roteamento()    

    pagina.navigate("/cadastro")

ft.run(main)