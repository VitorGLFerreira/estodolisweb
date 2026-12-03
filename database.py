
# Importa a biblioteca responsável pela conexão com o MySQL
import mysql.connector

# Importa a classe Error para tratar erros relacionados ao MySQL
from mysql.connector import Error


# FUNÇÃO DE CONEXÃO COM O BANCO DE DADOS
def conectar():
    try:
        # Tenta estabelecer uma conexão com o banco de dados
        conexao = mysql.connector.connect(
            host="localhost",       # Endereço do servidor MySQL
            user="root",            # Usuário do MySQL
            password="senai",       # Senha do MySQL
            database="estodolist"   # Nome do banco de dados
        )

        # Cria um cursor que retorna os resultados como dicionários
        # Assim podemos acessar os dados pelo nome das colunas
        cursor = conexao.cursor(dictionary=True)

        # Retorna a conexão e o cursor para serem utilizados
        return conexao, cursor

    except Error as erro:
        # Exibe uma mensagem caso aconteça algum erro na conexão
        print(f"ERRO! Falha ao se conectar com o banco de dados: {erro}")

        # Retorna valores vazios caso a conexão falhe
        return None, None


# FUNÇÃO PARA INSERIR UMA NOVA TAREFA
def inserir_tarefa(Nome_tarefa, Descricao, Categoria, Data_prazo, Prioridade):

    # Chama a função de conexão com o banco
    conexao, cursor = conectar()

    # Verifica se a conexão foi realizada corretamente
    if conexao is None:
        return False

    try:
        # Comando SQL para inserir uma nova tarefa na tabela
        # Os %s são parâmetros que recebem os valores enviados pela função
        sql = """
        INSERT INTO tarefa
        (nomeTarefa, descricao, categoria, dataPrazo, prioridade)
        VALUES (%s, %s, %s, %s, %s)
        """

        # Executa o comando SQL passando os dados recebidos
        cursor.execute(sql, (
            Nome_tarefa,
            Descricao,
            Categoria,
            Data_prazo,
            Prioridade
        ))

        # Confirma a inserção no banco de dados
        conexao.commit()

        # Informa que a operação foi realizada com sucesso
        return True

    except Error as erro:
        # Exibe o erro caso não consiga inserir a tarefa
        print(f"ERRO! Falha ao inserir a tarefa: {erro}")
        return False

    finally:
        # Fecha o cursor e a conexão, mesmo se ocorrer um erro
        cursor.close()
        conexao.close()


# FUNÇÃO PARA CONSULTAR TODAS AS TAREFAS
def consultar_tarefas():

    # Estabelece conexão com o banco de dados
    conexao, cursor = conectar()

    # Se a conexão falhar, retorna uma lista vazia
    if conexao is None:
        return []

    try:
        # Comando SQL que seleciona todas as informações das tarefas
        # AS cria apelidos para as colunas, facilitando o acesso no HTML
        sql = """
        SELECT
            idTarefa AS Idtarefa,
            dataPrazo AS Data_prazo,
            status,
            prioridade AS Prioridade,
            categoria AS Categoria,
            nomeTarefa AS Nome_tarefa,
            descricao AS Descricao
        FROM tarefa
        """

        # Executa a consulta SQL
        cursor.execute(sql)

        # Recupera todas as tarefas encontradas no banco
        tarefas = cursor.fetchall()

        # Retorna uma lista de dicionários com as tarefas
        return tarefas

    except Error as erro:
        # Exibe uma mensagem caso aconteça algum erro na consulta
        print(f"ERRO! Falha ao listar as tarefas: {erro}")
        return []

    finally:
        # Encerra o cursor e a conexão com o banco
        cursor.close()
        conexao.close()


# FUNÇÃO PARA CONCLUIR UMA TAREFA
def concluir_tarefa(idtarefa):

    # Conecta ao banco de dados
    conexao, cursor = conectar()

    # Verifica se a conexão funcionou
    if conexao is None:
        return False

    try:
        # Atualiza o status da tarefa para Concluída
        # WHERE identifica qual tarefa será modificada pelo ID
        sql = """
        UPDATE tarefa
        SET status = 'Concluída'
        WHERE idTarefa = %s
        """

        # Executa o comando utilizando o ID recebido
        cursor.execute(sql, (idtarefa,))

        # Salva a alteração no banco de dados
        conexao.commit()

        return True

    

    except Error as erro:
        # Exibe o erro caso não consiga concluir a tarefa
        print(f"ERRO! Falha ao listar as tarefas: {erro}")
        return False

    finally:
        # Fecha o cursor e a conexão
        cursor.close()
        conexao.close()

def desconcluir_tarefa(idtarefa):

    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = """
        UPDATE tarefa
        SET status = 'Pendente'
        WHERE idTarefa = %s
        """

        cursor.execute(sql, (idtarefa,))
        conexao.commit()

        return True

    except Error as erro:
        print(f"ERRO! Falha ao desconcluir a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()

        
# FUNÇÃO PARA ALTERAR UMA TAREFA
def alterar_tarefa(idtarefa, Nome_tarefa, Descricao, Categoria, Data_prazo, Prioridade):

    # Conecta ao banco de dados
    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        # Comando SQL para atualizar os dados de uma tarefa
        sql = """
        UPDATE tarefa
        SET
            nomeTarefa = %s,
            descricao = %s,
            categoria = %s,
            dataPrazo = %s,
            prioridade = %s
        WHERE idtarefa = %s
        """

        # Envia os novos valores e identifica a tarefa pelo ID
        cursor.execute(sql, (
            Nome_tarefa,
            Descricao,
            Categoria,
            Data_prazo,
            Prioridade,
            idtarefa
        ))

        # Confirma as alterações no banco
        conexao.commit()

        return True

    except Error as erro:
        # Exibe o erro caso a alteração não seja realizada
        print(f"ERRO! Falha ao editar as tarefas: {erro}")
        return False

    finally:
        # Fecha o cursor e a conexão
        cursor.close()
        conexao.close()


# FUNÇÃO PARA APAGAR UMA TAREFA
def apagar_tarefa(idtarefa):

    # Conecta ao banco de dados
    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        # Comando SQL para excluir uma tarefa pelo ID
        sql = "DELETE FROM tarefa WHERE idtarefa = %s"

        # Executa a exclusão utilizando o ID recebido
        cursor.execute(sql, (idtarefa,))

        # Confirma a exclusão no banco
        conexao.commit()

        return True

    except Error as erro:
        # Exibe o erro caso não consiga excluir a tarefa
        print(f"ERRO! Falha ao excluir a tarefa: {erro}")
        return False

    finally:
        # Fecha o cursor e a conexão
        cursor.close()
        conexao.close()


# FUNÇÃO PARA BUSCAR UMA TAREFA ESPECÍFICA
def buscar_tarefa(idtarefa):

    # Estabelece conexão com o banco
    conexao, cursor = conectar()

    # Verifica se a conexão falhou
    if conexao is None:
        return None

    try:
        # Seleciona os dados de uma tarefa específica
        # WHERE procura a tarefa que possui o ID informado
        sql = """
        SELECT
            idTarefa AS idtarefa,
            dataPrazo AS data_prazo,
            nomeTarefa AS nome_tarefa,
            status,
            descricao,
            categoria,
            prioridade
        FROM tarefa
        WHERE idTarefa = %s
        """

        # Executa a consulta passando o ID da tarefa
        cursor.execute(sql, (idtarefa,))

        # Retorna somente uma tarefa encontrada
        # Retorna None caso não exista nenhuma tarefa com esse ID
        return cursor.fetchone()

    except Error as erro:
        # Exibe o erro caso a busca não funcione
        print(f"ERRO! Falha ao buscar a tarefa: {erro}")
        return None

    finally:
        # Fecha o cursor e a conexão
        cursor.close()
        conexao.close()
