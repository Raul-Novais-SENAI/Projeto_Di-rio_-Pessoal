# Importa a biblioteca Flet com o apelido 'ft' para construir a interface gráfica
import flet as ft
# Importa a classe Usuario (model) responsável por salvar os dados do usuário no banco
from src.model.login_model import Login




# Define a classe CadastroUsuarioView herdando de ft.View, tornando-a uma tela navegável
class CadastroLoginView(ft.View):
    # Método construtor executado ao instanciar a tela; recebe 'pagina' (ft.Page) como parâmetro
    def __init__(self, pagina:ft.Page):
        # Inicializa a classe mãe (ft.View) para herdar os recursos básicos de uma tela Flet
        super().__init__()


        # Armazena a referência da página principal para permitir exibir alertas (SnackBar) e mudar de rota
        self.pagina = pagina


        # Define o endereço (rota) desta tela no sistema de navegação
        self.route ="/cadastro"


        # Define a cor de fundo da tela em hexadecimal (cinza-lilás claro)
        self.bgcolor = "#BABACA"
        # Centraliza os componentes da tela verticalmente (eixo Y)
        self.vertical_alignment = "CENTER"
        # Centraliza os componentes da tela horizontalmente (eixo X)
        self.horizontal_alignment = "CENTER"
        


        # Cria o texto de título da tela com tamanho de fonte 18
        titulo = ft.Text(value="Cadastro de Usuario",
                         size=18)
        
        # Cria a caixa de texto para digitar o nome de usuário; usa 'self.' para poder ler o valor digitado depois
        self.campo_login = ft.TextField(label="Login")


        # Cria a caixa de texto para digitar a senha
        self.campo_senha = ft.TextField(label="Senha",
                                   password=True,  # Oculta os caracteres digitados como senha
                                   can_reveal_password=True,  # Adiciona o ícone de "olho" para revelar/ocultar a senha
                                   obscuring_character="🌹")  # Substitui os pontos padrão de senha pelo caractere '🌹'
        
        # Cria o botão "CADASTRAR" e conecta o clique dele ao método self.cadastrar
        botao_cadastrar = ft.Button(content="CADASTRAR",
                                    width=250,
                                    on_click=self.cadastrar)
        
        # Cria o botão "VOLTE PARA O LOGIN" e conecta o clique dele ao método assíncrono self.ir_para_login
        botao_voltar = ft.Button(content="VOLTE PARA O LOGIN",
                                    width=250,
                                    on_click=self.ir_para_login)


        # Adiciona todos os elementos visuais na lista 'controls' para serem exibidos na tela na ordem definida
        self.controls = [titulo,
                         self.campo_login,
                         self.campo_senha,
                         botao_cadastrar,
                         botao_voltar]




    # Método executado quando o usuário clica no botão "CADASTRAR"
    def cadastrar(self):
        # Captura o texto que o usuário digitou no campo de usuário
        login = self.campo_usuario.value
        # Captura o texto que o usuário digitou no campo de senha
        senha = self.campo_senha.value


        # Verifica se algum dos dois campos está vazio
        if login == "" or senha == "":
            # Exibe uma barra de aviso roxa na parte inferior da tela pedindo para preencher os campos
            self.pagina.show_dialog(ft.SnackBar(content="Preencha todos os campos!", bgcolor="#901aa0"))
            return  # Interrompe a execução do método para não tentar salvar dados vazios no banco


        # Chama o método cadastrar da classe Usuario passando o login e a senha digitados; guarda True ou False
        resultado = Login().cadastrar(login,senha)


        # Verifica se o cadastro no banco de dados retornou True (sucesso)
        if resultado == True:
            # Exibe uma mensagem verde de confirmação na tela
            self.pagina.show_dialog(ft.SnackBar(content="Cadastro efetuado com sucesso!", bgcolor="#1aa01a"))
        else:
            # Exibe uma mensagem vermelha informando que houve falha ao gravar no banco
            self.pagina.show_dialog(ft.SnackBar(content="Erro ao cadastrar. Entre em contato com o administrador.", bgcolor="#a02a1a"))




    # Método assíncrono executado ao clicar em "VOLTE PARA O LOGIN"
    def ir_para_login(self, e):
        self.pagina.navigate("/login")