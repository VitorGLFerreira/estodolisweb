
# Importa date para trabalhar com datas
from datetime import date

# Importa recursos do Flask
from flask import Flask, render_template, request, session, redirect, flash

# Importa as funções responsáveis pela comunicação com o banco
from database import (
    consultar_tarefas,
    inserir_tarefa,
    buscar_tarefa,
    concluir_tarefa,
    alterar_tarefa,
    apagar_tarefa,
    desconcluir_tarefa
)


# CRIAÇÃO DA APLICAÇÃO
app = Flask(__name__)

# Chave utilizada para proteger as sessões do Flask
app.secret_key = "vitorgabriel"


# DADOS DE ACESSO DO ADMINISTRADOR
ADMIN_EMAIL = "vithor@gmail.com"
ADMIN_SENHA = "141414"


# LISTA DE CATEGORIAS DISPONÍVEIS NO SISTEMA
CATEGORIAS = [
    "Escola",
    "Trabalho",
    "Projetos",
    "Pessoal",
    "Saúde",
    "Outros"
]


# FUNÇÃO PARA VALIDAR OS DADOS DA TAREFA
def validar_tarefa(Nome, Descricao, Categoria, Prazo, Prioridade, Prazo_atual=None):

    # Cria uma lista para armazenar possíveis erros
    erros = []

    # Verifica se o nome possui entre 5 e 30 caracteres
    # Também impede que o nome seja formado somente por números
    if len(Nome) < 5 or len(Nome) > 30 or Nome.isdigit():
        erros.append("Nome: de 5 a 30 caracteres, não só números.")

    # Verifica se a descrição ultrapassa 100 caracteres
    if len(Descricao) > 100:
        erros.append("Descrição: no máximo 100 caracteres.")

    # Verifica o tamanho e o conteúdo da categoria
    

    # Verifica se a prioridade é uma das opções permitidas
    if Prioridade not in ("ALTA", "MEDIA", "BAIXA"):
        erros.append("Prioridade inválida.")

    try:
        # Converte o texto recebido em uma data
        data = date.fromisoformat(Prazo)

        # Impede que o usuário escolha uma data passada
        if data < date.today() and Prazo != Prazo_atual:
            erros.append("Prazo: a data não pode ser no passado.")

    except ValueError:
        # Caso a data seja inválida, adiciona uma mensagem de erro
        erros.append("Prazo: informe uma data válida.")

    # Retorna a lista de erros encontrados
    return erros


# ROTA DA PÁGINA INICIAL
@app.route("/")
def index():

    # Verifica se o usuário está logado
    if "login" not in session:
        return redirect("/login")

    # Consulta todas as tarefas cadastradas no banco
    tarefas = consultar_tarefas()

    # Envia as tarefas para a página index.html
    return render_template("index.html", tarefas=tarefas)


# ROTA DE LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    # Se já estiver logado, redireciona para a página inicial
    if "login" in session:
        return redirect("/")

    # GET: mostra a página de login
    if request.method == "GET":
        return render_template("login.html")

    # POST: recebe os dados enviados pelo formulário
    email = request.form.get("email")
    senha = request.form.get("senha")

    # Compara os dados digitados com os dados do administrador
    if email == ADMIN_EMAIL and senha == ADMIN_SENHA:

        # Cria uma sessão indicando que o usuário está logado
        session["login"] = True

        # Redireciona para a página inicial
        return redirect("/")

    else:
        # Caso os dados estejam incorretos, exibe uma mensagem
        return render_template(
            "login.html",
            msgerro="E-mail ou senha estão errados! Seu animal, muito burro kkkkkkk"
        )



# TRATAMENTO DE ERRO 404
@app.errorhandler(404)
def not_found(erro):

    # Mostra uma página personalizada quando uma rota não existe
    return render_template("erro404.html"), 404


# ROTA PARA ADICIONAR UMA TAREFA
@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():

    # GET: abre o formulário de cadastro
    if request.method == "GET":
        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados={},
            erros=[]
        )

    # POST: recebe os dados preenchidos pelo usuário
    Nome_tarefa = request.form.get("Nome_tarefa", "").strip()
    Descricao = request.form.get("Descricao", "").strip()
    Categoria = request.form.get("Categoria", "").strip()
    Data_prazo = request.form.get("Data_prazo", "")
    Prioridade = request.form.get("Prioridade", "")

    # Chama a função que verifica se os dados são válidos
    erros = validar_tarefa(
        Nome_tarefa,
        Descricao,
        Categoria,
        Data_prazo,
        Prioridade
    )

    # Se houver erros, retorna ao formulário mostrando os problemas
    if erros:
        return render_template(
            "formulario.html",
            categoria=CATEGORIAS,
            dados=request.form,
            erros=erros
        )

    # Se os dados forem válidos, tenta inserir a tarefa no banco
    if inserir_tarefa(
        Nome_tarefa,
        Descricao,
        Categoria,
        Data_prazo,
        Prioridade
    ):
        flash("Tarefa adicionada com sucesso!")

    else:
        flash("Não foi possível salvar. Confira a conexão com o banco.")

    # Retorna para a página inicial
    return redirect("/")


# ROTA PARA CONCLUIR UMA TAREFA
@app.route("/concluir/<int:idtarefa>", methods=["POST"])
def concluir(idtarefa):

    # Busca a tarefa no banco pelo seu ID
    tarefa = buscar_tarefa(idtarefa)

    # Verifica se a tarefa não existe ou já foi concluída
    if tarefa is None or tarefa["status"] == "Concluída":
        flash("Não há o que concluir nessa tarefa.")

    # Se existir e ainda não estiver concluída, altera seu status
    elif concluir_tarefa(idtarefa):
        flash("Tarefa concluída. Bom trabalho!")

    else:
        # Caso aconteça algum erro na atualização
        flash("Não foi possível concluir a tarefa.")

    # Volta para a página inicial
    return redirect("/")

# ROTA PARA DESCONCLUIR UMA TAREFA
@app.route("/desconcluir/<int:idtarefa>", methods=["POST"])
def desconcluir(idtarefa):

    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None or tarefa["status"] == "Pendente":
        flash("Tarefa não encontrada.")

    elif desconcluir_tarefa(idtarefa):
        flash("Tarefa voltou para Pendente.")

    else:
        flash("Não foi possível desconcluir a tarefa.")

    return redirect("/")


# ROTA PARA EXCLUIR UMA TAREFA
@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):

    # Procura a tarefa que será excluída
    tarefa = buscar_tarefa(idtarefa)

    # Se não encontrar a tarefa, mostra uma mensagem
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")

    # GET: abre a página de confirmação de exclusão
    if request.method == "GET":
        return render_template(
            "confirmar_exclusao.html",
            tarefa=tarefa
        )

    # POST: executa a exclusão da tarefa
    apagar_tarefa(idtarefa)

    # Exibe uma mensagem de confirmação
    flash("Tarefa excluída.")

    # Retorna para a página inicial
    return redirect("/")


@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):
    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")

    if request.method == "GET":

        dados = {
            "Nome_tarefa": tarefa["nome_tarefa"],
            "Descricao": tarefa["descricao"],
            "Categoria": tarefa["categoria"],
            "Data_prazo": tarefa["data_prazo"].isoformat(),
            "Prioridade": tarefa["prioridade"]
        }

        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados=dados,
            erros=[]
        )

    # POST: recebe os dados do formulário
    Nome_tarefa = request.form.get("Nome_tarefa", "").strip()
    Nome_tarefa = Nome_tarefa or tarefa["nome_tarefa"]

    Descricao = request.form.get("Descricao", "").strip()

    Categoria = request.form.get("Categoria", "").strip()
    Categoria = Categoria or tarefa["categoria"]

    Prazo_atual = tarefa["data_prazo"].isoformat()
    Data_prazo = request.form.get("Data_prazo", "") or Prazo_atual

    Prioridade = request.form.get("Prioridade", "") or tarefa["prioridade"]

    erros = validar_tarefa(
        Nome_tarefa,
        Descricao,
        Categoria,
        Data_prazo,
        Prioridade,
        Prazo_atual
    )

    if erros:
        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados=request.form,
            erros=erros
        )

    if alterar_tarefa(
        idtarefa,
        Nome_tarefa,
        Descricao,
        Categoria,
        Data_prazo,
        Prioridade
    ):
        flash("Tarefa atualizada.")
    else:
        flash("Não foi possível atualizar a tarefa.")

    return redirect("/")


@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu do sistema.")
    return redirect("/login")

@app.before_request
def proteger_rotas():
    publicas = ("login", "static")
    if request.endpoint not in publicas and not session.get("login"):
        return redirect("/login")

# EXECUTA A APLICAÇÃO
if __name__ == "__main__":

    # Inicia o servidor Flask na porta 5000
    app.run(debug=True, port=5000)
