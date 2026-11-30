# Importa a biblioteca Flet com o apelido 'ft' para construir os elementos visuais da tela
import flet as ft


# Define a classe PrincipalView herdando de ft.View, tornando-a uma tela navegável do aplicativo
class PrincipalView(ft.View):
    # Método construtor executado ao abrir a tela; recebe 'pagina' (ft.Page) como parâmetro
    def __init__(self,pagina : ft.Page):
        # Inicializa a classe mãe (ft.View) para herdar todos os recursos padrões de uma tela Flet
        super().__init__()


        # Guarda a referência da página principal dentro do objeto para usos futuros (navegação, alertas, etc.)
        self.pagina = pagina


        # Define o endereço (rota) desta tela no sistema de navegação
        self.route ="/principal"


        # Recupera da sessão do Flet o dicionário com os dados do usuário que fez login anteriormente
        dados_usuario = pagina.session.store.get("usuario_logado")
        # Extrai especificamente o valor da chave "usuario" (o nome/login) de dentro do dicionário
        nome_usuario = dados_usuario.get("usuario")


        # Define a cor de fundo da tela em formato hexadecimal (amarelo claro/creme)
        self.bgcolor = "#F1EEC9"
        # Centraliza os componentes da tela verticalmente (no eixo Y, de cima para baixo)
        self.vertical_alignment = "CENTER"
        # Centraliza os componentes da tela horizontalmente (no eixo X, da esquerda para a direita)
        self.horizontal_alignment = "CENTER"
        


        # Cria um texto dinâmico usando f-string para exibir uma saudação personalizada com o nome do usuário logado
        titulo = ft.Text(value=f"Seja bem vindo, {nome_usuario}!",
                         size=18)


        # Adiciona o título na lista 'controls' da View para que ele seja renderizado na tela
        self.controls = [titulo]