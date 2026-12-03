
from flask import Flask, render_template, request, session, redirect, flash
from datetime import date

# Importa as funções responsáveis pelas operações no banco de dados
from database import (
    consultar_tarefas,
    inserir_tarefa,
    buscar_tarefa,
    concluir_tarefa,
    alterar_tarefa,
    apagar_tarefa,
    reabrir_tarefa
)

# Cria a aplicação Flask
app = Flask(__name__)

# Chave secreta utilizada para proteger os dados da sessão
app.secret_key = 'senai'

# Dados de acesso do administrador
ADMIN_EMAIL = 'davi.mendes.senai@gmail.com'
ADMIN_SENHA = 'enter'

# Lista de categorias disponíveis para as tarefas
CATEGORIAS = ['Escola', 'Trabalho', 'Projetos', 'Pessoal', 'Saúde', 'Outros']


# Função responsável por validar os dados de uma tarefa
def validar_tarefa(nome, descricao, categoria, prazo, prioridade, prazo_atual=None):
    erros = []  # Lista que armazena as mensagens de erro

    # Verifica se o nome possui entre 5 e 30 caracteres e não contém apenas números
    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append('Nome: de 5 a 30 caracteres, não só números.')

    # Verifica se a descrição ultrapassa o limite de 100 caracteres
    if len(descricao) > 100:
        erros.append('Descrição: no max 100 caracteres.')

    # Verifica se a categoria possui entre 5 e 30 caracteres e não contém apenas números
    if len(categoria) < 5 or len(categoria) > 30 or categoria.isdigit():
        erros.append('Categoria: 5 a 30 caracters, não só números.')

    # Verifica se a prioridade corresponde a uma das opções permitidas
    if prioridade not in ('ALTA', 'MEDIA', 'BAIXA'):
        erros.append('Prioridade inválida')

    # Tenta converter o prazo para uma data válida
    try:
        data = date.fromisoformat(prazo)

        # Impede que o usuário informe uma data anterior ao dia atual
        if data < date.today() and prazo != prazo_atual:
            erros.append('Prazo: a data não pode ser no passado.')

    # Caso a data não esteja no formato esperado, adiciona um erro
    except ValueError:
        erros.append('Prazo: informe uma data válida.')

    # Retorna a lista de erros encontrados
    return erros


# ROTA PRINCIPAL: exibe a página inicial com todas as tarefas
@app.route("/")
def home():
    # Consulta as tarefas cadastradas no banco de dados
    tarefas = consultar_tarefas()

    # Envia as tarefas para o template index.html
    return render_template("index.html", tarefas=tarefas)


# ROTA DE ADICIONAR: permite cadastrar uma nova tarefa
# Aceita GET para exibir o formulário e POST para receber os dados
@app.route('/adicionar', methods=["GET", "POST"])
def adicionar():

    # GET: abre o formulário de cadastro
    if request.method == 'GET':
        return render_template(
            'formulario.html',
            categorias=CATEGORIAS,
            dados={},
            erros={}
        )

    # POST: lê os campos enviados pelo formulário
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    data_prazo = request.form.get("data_prazo", "")
    prioridade = request.form.get("prioridade", "")

    # Chama a função de validação e recebe os possíveis erros
    erros = validar_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    )

    # Se houver erros, retorna ao formulário mostrando as mensagens
    if erros:
        return render_template(
            'formulario.html',
            categorias=CATEGORIAS,
            dados=request.form,
            erros=erros
        )

    # Tenta inserir a tarefa no banco de dados
    if inserir_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade):
        flash('Tarefa adicionada com sucesso!')
    else:
        flash('Não foi possível salvar. Confira a conexão com o banco.')

    # Redireciona o usuário para a página inicial
    return redirect('/')


# ROTA DE LOGIN: realiza a autenticação do administrador
@app.route('/login', methods=["GET", "POST"])
def login():

    # GET: apresenta a página de login
    if request.method == 'GET':
        return render_template('login.html')

    # POST: lê os dados enviados pelo formulário
    email = request.form.get('email')
    senha = request.form.get('senha')

    # Verifica se o e-mail e a senha correspondem aos dados do administrador
    if email == ADMIN_EMAIL and senha == ADMIN_SENHA:

        # Armazena na sessão que o usuário está autenticado
        session['logado'] = True

        # Redireciona para a página inicial
        return redirect('/')

    else:
        # Retorna ao login exibindo uma mensagem de erro
        return render_template(
            'login.html',
            msgerro="E-mail ou senha incorretos"
        )


# TRATAMENTO DE ERRO 404: executado quando uma página não é encontrada
@app.errorhandler(404)
def not_found(erro):

    # Exibe a página personalizada de erro 404
    return render_template('erro404.html')


# ROTA DE CONCLUIR: altera o status de uma tarefa para concluída
# Recebe o ID da tarefa pela URL e aceita somente POST
@app.route("/concluir/<int:idtarefa>", methods=["POST"])
def concluir(idtarefa):

    # Procura a tarefa no banco utilizando seu ID
    tarefa = buscar_tarefa(idtarefa)

    # Verifica se a tarefa não existe ou já está concluída
    if tarefa is None or tarefa["status"] == "CONCLUIDA":
        flash("Não há o que concluir nessa tarefa.")

    # Se a tarefa existir e não estiver concluída, tenta atualizar seu status
    elif concluir_tarefa(idtarefa):
        flash("Tarefa concluída. Bom trabalho!")

    else:
        # Informa que ocorreu uma falha na atualização
        flash("Não foi possível concluir a tarefa.")

    # Retorna para a página inicial
    return redirect("/")


# ROTA DE EXCLUIR: permite excluir uma tarefa com confirmação
# Recebe o ID da tarefa pela URL e aceita GET e POST
@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):

    # Procura a tarefa no banco de dados pelo ID
    tarefa = buscar_tarefa(idtarefa)

    # Verifica se a tarefa existe
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")

    # GET: apresenta a página de confirmação antes de excluir
    if request.method == "GET":
        return render_template(
            "confirmar_exclusao.html",
            tarefa=tarefa
        )

    # POST: executa a exclusão da tarefa no banco de dados
    apagar_tarefa(idtarefa)

    # Exibe uma mensagem informando que a tarefa foi excluída
    flash("Tarefa excluída.")

    # Redireciona para a página inicial
    return redirect("/")

@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):
    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")
    
    if request.method == "GET":
        return render_template("formulario.html", categorias=CATEGORIAS, 
                            dados=tarefa, erros=[])

    # Post: nome vazio mantém o valor atual
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    nome_tarefa = nome_tarefa or tarefa ['nome_tarefa']
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get('categoria',"").strip()
    prazo_atual = tarefa["data_prazo"].isoformat()
    data_prazo = request.form.get("data_prazo", "") or prazo_atual
    prioridade = request.form.get("prioridade", "")

    erros = validar_tarefa(nome_tarefa,descricao,categoria,data_prazo,
                           prioridade,prazo_atual)

    if erros:
        return render_template("formulario.html", categorias=CATEGORIAS,
                               dados=request.form, erros=erros)

    if alterar_tarefa(idtarefa, nome_tarefa, descricao, categoria,
                      data_prazo, prioridade):
        flash("Tarefa atualizada.")
    else:
        flash("Não foi possível atualizar a tarefa.")
    return redirect("/")

# ROTA DE LOGOUT: encerra a sessão do administrador
@app.route("/logout")
def logout():

    # Limpa todos os dados armazenados na sessão do usuário
    session.clear()

    # Exibe uma mensagem informando que o usuário saiu do sistema
    flash("Você saiu do sistema.")

    # Redireciona o usuário para a página de login
    return redirect("/login")


# PROTEÇÃO DE ROTAS: verifica se o usuário está autenticado antes de acessar as páginas
@app.before_request
def proteger_rotas():

    # Define as rotas que podem ser acessadas sem realizar login
    publicas = ("login", "static")

    # Verifica se a rota atual não é pública e se o usuário não está autenticado
    if request.endpoint not in publicas and not session.get("logado"):

        # Redireciona o usuário para a página de login
        return redirect("/login")


@app.route("/PENDENTE/<int:idtarefa>", methods=["POST"])
def reabrir(idtarefa):

    # Procura a tarefa no banco utilizando seu ID
    tarefa = buscar_tarefa(idtarefa)

    # Verifica se a tarefa não existe ou já está pendente
    if tarefa is None or tarefa["status"] == "PENDENTE":
        flash("Não há o que reabrir nessa tarefa.")

    # Se a tarefa existir e estiver concluída, tenta reabrir
    elif reabrir_tarefa(idtarefa):
        flash("Tarefa reaberta. Bom trabalho!")

    else:
        # Informa que ocorreu uma falha na atualização
        flash("Não foi possível reabrir a tarefa.")

    # Retorna para a página inicial
    return redirect("/")


# Verifica se este arquivo está sendo executado diretamente
if __name__ == "__main__":

    # Inicia o servidor Flask na porta 5000 com modo de depuração ativado
    app.run(debug=True, port=5000)
