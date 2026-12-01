# Eco Score

Eco Score é uma aplicação web em desenvolvimento que combina registro de hábitos sustentáveis com acompanhamento de pontuação e questionários. O projeto usa Flask no servidor e SQLite para persistir usuários, cartões do diário e resultados de quizzes.

## Visão geral

- Cadastro e autenticação de usuários.
- Controle de sessão com o usuário conectado.
- Pontuação por meio de experiência (`xp`) e contagem de dias (`dias`).
- Diário com cartões associados ao e-mail do usuário.
- Questionários com temas definidos em `perguntas.py`.
- Banco SQLite criado automaticamente na pasta `instance`.
- Visualização administrativa básica: o usuário `admin@admin.com` pode listar todos os cartões.

## Funcionalidades implementadas

### Conta

- Tela de login na página inicial.
- Validação de e-mail e senha no servidor.
- Cadastro de usuários pela rota `/reg`.
- Registro de nome, e-mail e senha no banco de dados.
- Impedimento de cadastro com e-mail já existente.
- Armazenamento do e-mail do usuário autenticado na sessão.
- Redirecionamento do usuário para a página principal após o login.
- Mensagem de erro quando o e-mail ou a senha são inválidos.

### Diário

- Criação de entradas com título, subtítulo e texto.
- Rota dedicada para o envio dos dados do diário.
- Salvamento das entradas no banco SQLite.
- Associação dos cartões ao e-mail do usuário conectado.
- Listagem dos cartões na página principal.
- Ordenação das entradas pelo identificador.
- Remoção de entradas pelo identificador.
- Permissão especial para o administrador `admin@admin.com` visualizar todos os cartões.

### Pontuação

- Pontuação inicial de XP definida como zero no cadastro.
- Pontuação inicial de dias definida como zero no cadastro.
- Adição de 10 pontos de XP ao concluir um questionário.
- A quantidade de dias registrados pelo usuário é incrementada.
- Persistência da nota obtida no questionário.
- Persistência do tema respondido.
- Seleção e salvamento de uma ideia relacionada ao tema.
- Associação de cada resultado ao e-mail do usuário.

### Persistência e servidor

- Inicialização de uma aplicação Flask.
- Configuração do Flask-SQLAlchemy com SQLite.
- Criação automática das tabelas ao iniciar o servidor.
- Utilização da pasta `instance` para armazenar o banco `diary.db`.
- Tratamento das requisições de login, cadastro, diário e questionários.
- Uso de redirecionamentos entre as rotas da aplicação.

## Tecnologias

- Python
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- SQLite
- HTML
- CSS
- Jinja

## Estrutura do projeto

```text
M7L3 - TER15h/
├── instance/
│   └── diary.db
├── static/
│   └── css/
│       └── style.css
├── templates/
│   ├── index.html
│   ├── login.html
│   └── registration.html
├── main.py
├── perguntas.py
├── README.md
└── .venv/

O banco `instance/diary.db` é criado ou atualizado pelo método `db.create_all()` ao executar `main.py`.

## Estado atual

O projeto possui login, cadastro, sessão, diário, pontuação e persistência em SQLite.
