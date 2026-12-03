# EsToDoList

> Organize suas tarefas, acompanhe seus prazos e transforme suas responsabilidades em conquistas.

**Autor:** Davi Mendes Leite da Silva  
**Turma:** Técnico em Desenvolvimento de Sistemas – SENAI 2026  
**Unidades curriculares:** Projetos de Software I – Programação Back-end – Banco de Dados  
**Professores:** João Paulo Lepinsk de Macedo | Rafael Ribas de Lima  
**Escola:** SENAI/SESI Itapeva

---

## Sobre o projeto

O EsToDoList é um sistema web desenvolvido para auxiliar estudantes na organização de suas atividades escolares e pessoais. A proposta surgiu da necessidade de centralizar tarefas, prazos e prioridades em um único ambiente, reduzindo esquecimentos e facilitando o acompanhamento das responsabilidades diárias.

Por meio de uma interface simples e intuitiva, o usuário pode cadastrar, visualizar, editar, concluir, reabrir e excluir tarefas. Cada atividade possui informações como nome, descrição, categoria, data de entrega e prioridade, permitindo um gerenciamento mais eficiente da rotina.

## Funcionalidades

- [x] Entrar no sistema com login e sair (logout).
- [x] Proteger as páginas por meio de autenticação de sessão.
- [x] Cadastrar tarefas com nome, descrição, categoria, prazo e prioridade.
- [x] Listar tarefas com informações de prioridade e status.
- [x] Validar os campos do formulário e a data de entrega.
- [x] Concluir tarefas.
- [x] Editar tarefas cadastradas.
- [x] Excluir tarefas com tela de confirmação.
- [x] Reabrir tarefas concluídas.
- [x] Exibir mensagens de feedback para as ações realizadas.
- [x] Organizar tarefas por status.
- [x] Publicar o sistema na internet (deploy).

## Telas

Os prints abaixo devem ser adicionados à pasta `docs/prints/` após serem capturados.

| Login | Lista de tarefas |
|---|---|
| ![Tela de login](docs/prints/login.png) | ![Lista de tarefas](docs/prints/lista.png) |

| Nova tarefa | Tarefa concluída e botão Reabrir |
|---|---|
| ![Formulário de nova tarefa](docs/prints/formulario.png) | ![Tarefa concluída com botão Reabrir](docs/prints/reabrir.png) |

## Tecnologias utilizadas

| Parte | Tecnologia |
|---|---|
| Linguagem de programação | Python 3 |
| Framework back-end | Flask |
| Templates | HTML e Jinja2 |
| Estilização | Tailwind CSS e CSS |
| Banco de dados | MySQL |
| Conexão com banco | mysql-connector-python |
| Controle de versão | Git e GitHub |

## Como executar o projeto

### Pré-requisitos

Antes de iniciar, é necessário possuir:

- Python 3 instalado.
- MySQL Server.
- MySQL Workbench.
- Git.

### 1. Clonar o repositório

```bash
git clone https://github.com/Davimendesleitedasilva/EstoDoList.git
cd EstoDoList
```

### 2. Instalar as dependências

```bash
pip install flask mysql-connector-python
```

### 3. Criar o banco de dados

Abra o arquivo `scriptbd.sql` no MySQL Workbench e execute o script para criar o banco de dados e suas respectivas tabelas.

**Atenção:** confira o conteúdo do script antes de executá-lo. Caso ele contenha comandos `DROP DATABASE` ou `DROP TABLE`, os dados existentes poderão ser apagados.

### 4. Configurar a conexão

No arquivo `database.py`, localize a função `conectar()` e configure os seguintes parâmetros conforme seu ambiente MySQL:

- `host`
- `user`
- `password`
- `database`

### 5. Executar o sistema

No terminal, dentro da pasta principal do projeto, execute:

```bash
python app.py
```

### 6. Acessar no navegador

Abra o navegador e acesse:

```text
http://localhost:5000
```

As credenciais de teste estão definidas no início do arquivo `app.py`, nas variáveis `ADMIN_EMAIL` e `ADMIN_SENHA`.

## Estrutura do projeto

```text
EsToDoList/
├── app.py                      # Rotas e lógica da aplicação Flask
├── database.py                 # Funções de conexão e operações SQL
├── scriptbd.sql                # Script de criação do banco de dados
├── static/
│   └── style.css               # Estilos personalizados
├── templates/
│   ├── base.html               # Template base das páginas
│   ├── _mensagens.html         # Exibição de mensagens flash
│   ├── index.html              # Listagem das tarefas
│   ├── formulario.html         # Cadastro e edição de tarefas
│   ├── confirmar_exclusao.html # Confirmação de exclusão
│   └── login.html              # Tela de autenticação
└── README.md                   # Documentação do projeto
```

## Rotas do sistema

| Rota | Método HTTP | Funcionalidade |
|---|---|---|
| `/` | GET | Exibe a lista de tarefas. |
| `/login` | GET e POST | Exibe o login e valida as credenciais. |
| `/logout` | GET | Encerra a sessão do usuário. |
| `/adicionar` | GET e POST | Exibe o formulário e cadastra uma tarefa. |
| `/editar/<id>` | GET e POST | Carrega e salva alterações de uma tarefa. |
| `/concluir/<id>` | POST | Altera o status da tarefa para concluída. |
| `/PENDENTE/<id>` | POST | Reabre uma tarefa, alterando seu status para pendente. |
| `/excluir/<id>` | GET e POST | Exibe a confirmação e realiza a exclusão. |

## Banco de dados

O projeto utiliza o MySQL para armazenar e gerenciar as tarefas cadastradas.

**Tabela principal: `tarefa`**

| Coluna | Tipo | Descrição |
|---|---|---|
| `idTarefa` | INT | Chave primária e identificador da tarefa. |
| `nome_tarefa` | VARCHAR(30) | Nome da atividade. |
| `descricao` | VARCHAR(100) | Descrição da tarefa. |
| `categoria` | VARCHAR(30) | Categoria da atividade. |
| `data_prazo` | DATE | Data limite para conclusão. |
| `prioridade` | ENUM | Nível de prioridade: ALTA, MEDIA ou BAIXA. |
| `status` | ENUM | Situação da tarefa: PENDENTE, CONCLUIDA ou outros valores definidos no banco. |

## Desafio da Aula 19: Reabrir tarefa

O desafio da Aula 19 foi implementar a funcionalidade de reabrir uma tarefa já concluída no EsToDoList.

O objetivo era permitir que o usuário alterasse o status de uma tarefa de CONCLUIDA para PENDENTE, sem precisar excluir ou cadastrar a atividade novamente.

### O problema

Inicialmente, o sistema permitia concluir uma tarefa, mas não oferecia uma maneira de retornar uma atividade concluída para o estado pendente. Isso limitava a flexibilidade do gerenciamento, principalmente quando uma tarefa era concluída por engano ou precisava ser realizada novamente.

### Como resolvi

- Em database.py: desenvolvi a função reabrir_tarefa(), responsável por atualizar o status da atividade no banco de dados utilizando o comando SQL UPDATE, definindo o novo estado como PENDENTE.

- Em app.py: implementei a rota /PENDENTE/<id>, que recebe o identificador da tarefa pelo método POST, verifica sua existência e seu status antes de solicitar a atualização no banco.

- Em index.html: utilizei condicionais do Jinja2 para alternar os botões. Quando a tarefa não está concluída, aparece a opção de concluir; quando está concluída, aparece a opção de reabrir.

### O que aprendi

Com esse desafio, compreendi melhor como integrar as rotas do Flask às funções de manipulação do banco de dados. Também reforcei o uso dos métodos HTTP, das condicionais Jinja2 e dos comandos SQL para atualizar informações sem precisar excluir e cadastrar novamente uma tarefa.

### Limitações conhecidas

[] A chave secreta da sessão, a senha do MySQL e as credenciais de teste ainda estão configuradas diretamente no código. Antes da publicação, esses dados deverão ser transferidos para variáveis de ambiente.

[] O sistema possui apenas um usuário de teste e ainda não oferece cadastro individual de usuários.

[] A aplicação ainda não está publicada em um servidor de produção.

[] O sistema depende de uma conexão ativa com o banco de dados MySQL para funcionar corretamente.

### Próximos passos

Publicar o sistema na internet (deploy).

Transferir informações sensíveis para variáveis de ambiente.

Implementar cadastro de usuários.

Desenvolver filtros por categoria e ordenação por prazo.

Aprimorar o acompanhamento de tarefas e a organização da rotina.

Autor

Davi Mendes Leite da Silva

GitHub: https://github.com/Davimendesleitedasilva

E-mail: davi.mendes.senai@gmail.com

Projeto desenvolvido para fins educacionais nas unidades curriculares de Projetos de Software I, Programação Back-end e Banco de Dados – SENAI/SESI Itapeva.