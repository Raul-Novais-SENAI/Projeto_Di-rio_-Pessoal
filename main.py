
# Importa a biblioteca Flet, responsável pela criação da interface gráfica
import flet as ft

# Importa a tela de cadastro e login do usuário
from src.view.cadastro_login_view import CadastroLoginView

# Importa a tela principal da aplicação
from src.view.principal_view import PrincipalView


# Função principal da aplicação, que recebe o objeto pagina do Flet
def main(pagina: ft.Page):

     # Função chamada toda vez que o usuário clica em algum botão da barra de navegação inferior
    def barra_navegacao(componente):
        item_clicado = componente.control.selected_index
        if item_clicado == 1:
        elif item_clicado == 4:
            pagina.navigate("/sair") 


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
    

    
        # Atualiza a interface gráfica para mostrar na janela as alterações feitas
    pagina.update()




    # Define que toda vez que a rota da página mudar, a função 'roteamento' deve ser executada
    pagina.on_route_change = roteamento




    # Executa o roteamento uma primeira vez ao abrir o programa para carregar a tela inicial
    roteamento()


    # Força o aplicativo a iniciar diretamente na rota "/login"
    pagina.navigate("/cadastro")


# Inicia e executa o aplicativo Flet chamando a função 'main'
ft.run(main)