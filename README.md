# Eco Score

### Desenvolvido por:

<table>
<tr>
<td align="center">
<a href="https://github.com/Felip3Carneiro">
<img src="https://avatars.githubusercontent.com/u/214261573?v=4" width="100" height="100" alt="Felipe">
<br>
Felipe Carneiro
</a>
</td>
<td align="center">
<a href="https://github.com/luishenriquel-bot">
<img src="https://avatars.githubusercontent.com/u/260744981?v=4" width="100" height="100" alt="Nome do colaborador">
<br>
Luis
</a>
</td>
</tr>
</table>

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Flask](https://img.shields.io/badge/flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)
![HTML5](https://img.shields.io/badge/html5-%23E34F26.svg?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/css3-%231572B6.svg?style=for-the-badge&logo=css3&logoColor=white)

## Descrição do Projeto

O **Eco Score** é uma aplicação web desenvolvida com o objetivo de incentivar a adoção de hábitos sustentáveis por meio de uma experiência interativa de acompanhamento e gamificação.

A plataforma combina questionários sobre sustentabilidade com um sistema de pontuação e um diário pessoal, permitindo que os usuários registrem suas atividades, acompanhem seu progresso e desenvolvam maior consciência sobre questões ambientais.

A proposta central é transformar o aprendizado e a prática de ações sustentáveis em uma experiência contínua, utilizando elementos de gamificação para estimular o engajamento dos usuários.

## Visual Preview

<!-- Adicionar vídeo depois  -->

## Tech Stack

As seguintes tecnologias e ferramentas foram utilizadas no desenvolvimento:

- [Python](https://www.python.org/) — Linguagem principal utilizada na aplicação.
- [Flask](https://flask.palletsprojects.com/) — Framework responsável pela estrutura do servidor e gerenciamento das rotas.
- [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/) — Integração entre Flask e SQLAlchemy para gerenciamento do banco de dados.
- [SQLAlchemy](https://www.sqlalchemy.org/) — ORM utilizado para abstrair as operações de persistência de dados.
- [SQLite](https://www.sqlite.org/) — Banco de dados relacional utilizado para armazenar as informações da aplicação.
- [HTML5](https://developer.mozilla.org/pt-BR/docs/Web/HTML) — Estruturação das páginas.
- [CSS3](https://developer.mozilla.org/pt-BR/docs/Web/CSS) — Estilização e organização visual da interface.

## Principais Funcionalidades

### Autenticação e gerenciamento de usuários

- Cadastro de novos usuários com nome, e-mail e senha.
- Validação de credenciais durante o processo de login.
- Verificação de e-mails já cadastrados para evitar duplicidade.
- Gerenciamento de sessões utilizando o sistema de sessões do Flask.
- Redirecionamento automático após a autenticação.
- Exibição de mensagens de erro em situações de credenciais inválidas.

### Diário de sustentabilidade

- Criação de registros personalizados com título, subtítulo e descrição.
- Associação automática dos registros ao usuário autenticado.
- Armazenamento persistente das entradas no banco de dados.
- Exibição dos cartões na página principal.
- Organização dos registros por identificador.
- Exclusão de entradas específicas por meio de seus identificadores.

### Questionários interativos

- Questionários organizados por diferentes temas ambientais.
- Banco de perguntas e conteúdos centralizado no módulo `perguntas.py`.
- Registro das respostas e das notas obtidas pelos usuários.
- Associação dos resultados aos respectivos temas.
- Seleção e armazenamento de ideias relacionadas aos assuntos abordados.

### Sistema de pontuação e gamificação

- Sistema de experiência (XP) para recompensar a participação.
- Concessão de 10 pontos de XP pela conclusão de um questionário.
- Contabilização dos dias registrados na plataforma.
- Persistência das pontuações e dos resultados individuais.
- Acompanhamento do progresso do usuário ao longo da utilização da aplicação.

## O Processo de Desenvolvimento

A aplicação foi estruturada utilizando a arquitetura cliente-servidor, com o Flask atuando no processamento das requisições e no gerenciamento da lógica de negócio.

O sistema utiliza o Flask-SQLAlchemy para integrar os modelos da aplicação ao banco de dados SQLite, permitindo operações de criação, consulta, atualização e exclusão de registros por meio de uma interface orientada a objetos.

A organização do projeto separa os arquivos responsáveis pelo processamento da aplicação, pela apresentação das páginas e pelos recursos estáticos.

### Organização da arquitetura

- **Backend:** processamento das requisições, autenticação, regras de negócio e gerenciamento das funcionalidades.
- **Frontend:** construção das páginas utilizando templates HTML e estilização com CSS.
- **Banco de dados:** persistência das informações dos usuários, registros do diário e resultados dos questionários.
- **Gerenciamento de conteúdo:** centralização das perguntas, descrições, ideias e exemplos em um módulo Python independente.

Um dos pontos importantes do desenvolvimento foi implementar a associação dos registros ao usuário autenticado, garantindo que cada pessoa tenha acesso aos seus próprios dados.

## O Que Aprendi

Durante o desenvolvimento do Eco Score, foram aprofundados conhecimentos em desenvolvimento web com Python e na integração entre diferentes componentes de uma aplicação.

Entre os principais conceitos trabalhados estão:

- Desenvolvimento de aplicações web utilizando Flask.
- Criação e gerenciamento de rotas HTTP.
- Manipulação de requisições e respostas.
- Gerenciamento de sessões e autenticação de usuários.
- Modelagem de dados relacionais.
- Utilização de ORM com SQLAlchemy.
- Operações CRUD (Create, Read, Update e Delete).
- Integração entre templates HTML e backend Python.
- Organização e modularização de código.
- Persistência de dados utilizando SQLite.
- Implementação de sistemas de pontuação e gamificação.

## Melhorias Futuras

- [x] Implementar sistema de cadastro e autenticação.
- [x] Desenvolver o diário pessoal de sustentabilidade.
- [x] Implementar armazenamento persistente com SQLite.
- [x] Desenvolver questionários interativos.
- [x] Implementar sistema de XP e acompanhamento de dias.
- [ ] Aprimorar o sistema de acompanhamento de progresso.
- [ ] Expandir a variedade de questionários e conteúdos ambientais.
- [ ] Implementar gráficos e estatísticas de desempenho.
- [ ] Melhorar a responsividade para dispositivos móveis.
- [ ] Aprimorar a segurança do sistema de autenticação.
- [ ] Sistema contra burlo quando alterando o url.

## Estrutura do Projeto

```text
M7L3 - TER15h/
│
├── instance/
│   └── diary.db
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── index.html
│   ├── login.html
│   └── registration.html
│
├── main.py
├── perguntas.py
├── requirements.txt
└── README.md
```

### Organização dos arquivos

| Arquivo/Diretório | Responsabilidade |
|---|---|
| `main.py` | Inicialização do Flask, rotas, modelos e lógica da aplicação. |
| `perguntas.py` | Centralização das perguntas e conteúdos dos questionários. |
| `templates/` | Armazenamento dos templates HTML. |
| `static/` | Recursos estáticos, como arquivos CSS e imagens. |
| `instance/` | Armazenamento dos dados locais da aplicação. |
| `diary.db` | Banco de dados SQLite. |
| `requirements.txt` | Dependências Python do projeto. |

O banco de dados é inicializado por meio do método `db.create_all()`, que cria as tabelas definidas nos modelos quando ainda não existem.

## Como Executar o Projeto

### Pré-requisitos

Antes de executar a aplicação localmente, é necessário ter instalado:

- [Python 3.11 ou superior](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
- [Visual Studio Code](https://code.visualstudio.com/) (opcional)

### Instalação

Clone o repositório:

```bash
git clone https://github.com/Felip3Carneiro/Eco-Score.git
```

Entre no diretório do projeto:

```bash
cd Eco-Score
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual:

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r bibliotecas.txt
```

Execute a aplicação:

```bash
python main.py
```

Acesse o endereço local disponibilizado pelo Flask no terminal.

---

**Eco Score — Pequenas atitudes, grandes mudanças.**
