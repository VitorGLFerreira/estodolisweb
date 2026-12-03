# EsToDoList

> Sistema web para organizar tarefas escolares, permitindo cadastrar, editar, concluir e excluir atividades com categorias, prazos e prioridades.

**Autor:** Vitor Gabriel Lopes Ferreira  
**Turma:** 2ºB  
**Unidades curriculares:** Projetos de Software I - Programação Back-end - Banco de Dados  
**Professores:** João Paulo Lepinsk de Macedo | Rafael Ribas de Lima  
**Escola:** SENAI/SESI Itapeva

---

## Sobre o projeto

O EsToDoList é um sistema desenvolvido para ajudar estudantes a organizar suas tarefas escolares e acompanhar suas atividades. Nele, é possível cadastrar tarefas com nome, descrição, categoria, prazo e prioridade. O usuário também pode editar, excluir e marcar tarefas como concluídas. Caso conclua uma tarefa por engano, pode reabri-la para que volte ao status de pendente.

## Funcionalidades

- [x] Entrar no sistema com login e sair (logout).
- [x] Proteger as páginas: sem login, o sistema redireciona para a tela de entrada.
- [x] Cadastrar tarefas com nome, descrição, categoria, prazo e prioridade.
- [x] Listar as tarefas com prioridade e status.
- [x] Validar o formulário e os campos obrigatórios.
- [x] Concluir tarefas.
- [x] Editar tarefas.
- [x] Excluir tarefas com tela de confirmação.
- [x] Desconcluir tarefas já concluídas, retornando o status para Pendente.
- [ ] Publicar o sistema na internet (deploy).

## Telas

Adicione aqui as capturas de tela do sistema quando estiverem salvas na pasta `static/img`.

| Login | Lista de tarefas |
|---|---|
| ![Tela de login](static/img/login.png) | ![Lista de tarefas](static/img/lista_de_tarefa.png) |

| Nova tarefa | Tarefa concluída |
|---|---|
| ![Formulário de nova tarefa](static/img/Nova_tarefa.png) | ![Tarefa concluída](static/img/tarefa_concluida.png) |

## Tecnologias usadas

| Parte | Tecnologia |
|---|---|
| Linguagem | Python 3 |
| Framework web | Flask |
| Páginas (templates) | HTML com Jinja |
| Estilo | Tailwind CSS e CSS |
| Banco de dados | MySQL |
| Conexão com o banco | mysql-connector-python |
| Controle de versão | Git e GitHub |

## Como rodar no seu computador

### O que você precisa ter instalado

- Python 3
- MySQL Server e MySQL Workbench
- Git

### Passo a passo

**1. Baixe o projeto**

```bash
git clone https://github.com/VitorGLFerreira/NOME-DO-REPOSITORIO.git
cd NOME-DO-REPOSITORIO
```

**2. Instale as bibliotecas**

```bash
pip install flask mysql-connector-python
```

**3. Crie o banco de dados**

Abra o arquivo `scriptbd.sql` no MySQL Workbench e execute o script.

> Atenção: confira o conteúdo do script antes de executá-lo, pois ele pode apagar o banco `estodolist` e as tarefas cadastradas.

**4. Confira a conexão com o banco**

No arquivo `database.py`, dentro da função `conectar()`, confira se as informações de `host`, `user`, `password` e `database` correspondem às configurações do seu MySQL.

**5. Ligue o sistema**

```bash
python app.py
```

**6. Abra no navegador**

Acesse:

```text
http://localhost:5000
```

O login de teste está definido no início do arquivo `app.py`.

## Estrutura do projeto

```text
EsToDoList/
├── app.py
├── database.py
├── scriptbd.sql
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── _mensagens.html
│   ├── index.html
│   ├── formulario.html
│   ├── confirmar_exclusao.html
│   └── login.html
└── README.md
```

## Rotas do sistema

| Rota | Método | O que faz |
|---|---|---|
| `/` | GET | Mostra a lista de tarefas. |
| `/login` | GET e POST | Mostra o formulário e verifica o login. |
| `/logout` | GET | Encerra a sessão e volta para o login. |
| `/adicionar` | GET e POST | Mostra o formulário e cadastra uma tarefa. |
| `/editar/<id>` | GET e POST | Mostra o formulário preenchido e salva as alterações. |
| `/concluir/<id>` | POST | Muda o status da tarefa para Concluída. |
| `/desconcluir/<id>` | POST | Retorna o status da tarefa para Pendente. |
| `/excluir/<id>` | GET e POST | Mostra a confirmação e exclui a tarefa. |

## Banco de dados

Tabela `tarefa`:

| Coluna | Tipo | Observação |
|---|---|---|
| `idTarefa` | INT | Chave primária, numerada automaticamente pelo MySQL. |
| `nomeTarefa` | VARCHAR(30) | Obrigatório. |
| `descricao` | VARCHAR(100) | Opcional. |
| `categoria` | VARCHAR(30) | Obrigatório. |
| `dataPrazo` | DATE | Obrigatório. |
| `prioridade` | ENUM | `ALTA`, `MEDIA` ou `BAIXA`. |
| `status` | ENUM | `Pendente`, `Concluída` ou `Não realizada`. Padrão: Pendente. |

## Desafio da Aula 19: desconcluir tarefa

**O problema:**

O botão para desconcluir uma tarefa é útil porque permite corrigir uma conclusão feita por engano. Antes dessa funcionalidade, depois que uma tarefa era concluída, não havia uma opção para voltar seu status para Pendente.

**Como resolvi:**

- **Em `database.py`:** Criei a função `desconcluir_tarefa()`, que utiliza o comando SQL `UPDATE` para alterar o status da tarefa para `Pendente`, identificando a tarefa pelo seu ID.
- **Em `app.py`:** Criei a rota `/desconcluir/<id>`, que verifica se a tarefa existe e chama a função responsável por alterar seu status. Ela aceita somente o método POST porque realiza uma alteração no banco de dados.
- **Em `index.html`:** Utilizei uma condição do Jinja (`if`) para verificar o status da tarefa. Quando ela não está concluída, aparece o botão Concluir. Quando está concluída, aparece o botão Desconcluir.

**O que aprendi / maior dificuldade:**

Aprendi como utilizar o comando SQL `UPDATE` para modificar informações no banco de dados e como criar rotas no Flask para executar essas alterações. Minha maior dificuldade foi entender como conectar o botão do HTML com a rota do Flask e a função responsável por atualizar o banco de dados.

## Limitações conhecidas

- A chave secreta da sessão, a senha do MySQL e o login de teste ainda estão escritos dentro do código. Antes de publicar o sistema, essas informações devem ser protegidas utilizando variáveis de ambiente.
- Existe apenas um usuário de teste; ainda não há cadastro de usuários.
- O sistema ainda não foi publicado na internet.

## Próximos passos

- [ ] Publicar o sistema na internet (deploy).
- [ ] Mover os segredos do código para variáveis de ambiente.
- [ ] Implementar filtros para pesquisar tarefas por categoria.
- [ ] Melhorar a organização e a visualização das tarefas.

## Autor

**Vitor Gabriel Lopes Ferreira**

- GitHub: [https://github.com/VitorGLFerreira](https://github.com/VitorGLFerreira)
- E-mail: vithorgabriellopesferreira@gmail.com

---

Projeto desenvolvido para fins de estudo na disciplina de Projetos de Software I.