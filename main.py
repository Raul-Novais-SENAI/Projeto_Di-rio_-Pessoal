
# Importa a biblioteca Flet, responsável pela criação da interface gráfica
import flet as ft

# Importa a tela de cadastro e login do usuário
from src.view.cadastro_login_view import CadastroLoginView

# Importa a tela principal da aplicação
from src.view.principal_view import PrincipalView


# Função principal da aplicação, que recebe o objeto pagina do Flet
def main(pagina: ft.Page):

    # Função responsável por controlar a navegação entre as telas do aplicativo
    def roteamento(e=None):

        # Limpa as telas anteriores para evitar sobreposição de conteúdo
        pagina.views.clear()

        # Verifica se a rota atual corresponde à tela de cadastro
        if pagina.route == "/cadastro":

            # Cria uma instância da tela de cadastro do usuário
            tela_cadastro_usuario= CadastroLoginView(pagina)

            # Adiciona a tela de cadastro à página
            pagina.views.append(tela_cadastro_usuario)

        # Verifica se a rota atual corresponde à tela de login
        elif pagina.route == "/login":

            # Cria uma instância da tela principal
            tela_login_usuario = PrincipalView (pagina)

            # Adiciona a tela principal à página
            pagina.views.append(tela_login_usuario)
       
       

    # Cria a barra de navegação inferior do aplicativo
    barra_navegacao = ft.NavigationBar(

           # Define os botões disponíveis na barra de navegação
           destinations=[

            # Cria o botão de sair com seu respectivo ícone e texto
            ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, label="Sair"),

        ], on_change= barra_navegacao, # Define a função executada quando houver mudança na navegação
    )
    

    # Atualiza a interface gráfica da aplicação
    pagina.update()

    # Define a função de roteamento para ser executada quando a rota mudar
    pagina.on_route_change = roteamento

    # Executa o roteamento inicial para exibir a tela correspondente
    roteamento()    

    # Direciona o usuário para a tela de cadastro
    pagina.navigate("/cadastro")


# Inicia a execução da aplicação Flet
ft.run(main)
