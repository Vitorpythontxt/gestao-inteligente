# Gestão Inteligente

Sistema de análise de dados desenvolvido em Python, Flask e PostgreSQL, com o objetivo de auxiliar pequenos negócios na organização de informações, análise de indicadores e tomada de decisões.

## Sobre o projeto

O Gestão Inteligente faz parte de um projeto de extensão voltado à capacitação de pequenos empresários em análise de dados.

A aplicação permite registrar e consultar informações dos estabelecimentos participantes, organizar respostas de questionários e visualizar indicadores de gestão por meio de um dashboard.

## Tecnologias utilizadas

- **Python:** linguagem principal do projeto.
- **Flask:** desenvolvimento da aplicação web.
- **PostgreSQL:** gerenciamento e armazenamento dos dados.
- **Psycopg2:** conexão entre Python e PostgreSQL.
- **HTML5:** estrutura das páginas.
- **CSS3:** estilização e identidade visual.
- **JavaScript:** interatividade e funcionalidades de busca.
- **Git e GitHub:** versionamento e gerenciamento do código.

## Funcionalidades

- Cadastro e consulta de informações das empresas.
- Armazenamento de respostas em banco de dados PostgreSQL.
- Dashboard com indicadores de desempenho.
- Acompanhamento da satisfação dos participantes.
- Análise de faturamento e despesas.
- Comparação de indicadores antes e depois das avaliações.
- Acompanhamento da participação na rede de apoio.
- Pesquisa e filtragem de registros.
- Atualização de informações de gestão das empresas.

## Empresas participantes

1. Zelopet — Pet shop.
2. GF - Georgia Fernandes Salão — Beleza e estética.
3. Sampa Mix — Comércio e varejo.
4. Lave Aqui Lavanderia 24 Horas — Lavanderia.
5. 7 Eletrônica — Eletrônicos.

## Estrutura do projeto

```text
trabalho/
│
├── app.py
├── banco.py
├── teste_conexao.py
├── requirements.txt
├── .env
├── .gitignore
│
├── static/
│   ├── busca.js
│   └── style.css
│
└── templates/
    └── index.html
```

O arquivo `.env` contém as configurações privadas de conexão com o banco de dados e não deve ser publicado no GitHub.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Vitorpythontxt/gestao-inteligente.git
```

### 2. Entrar na pasta

```bash
cd gestao-inteligente
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o PostgreSQL

Crie o banco de dados PostgreSQL e configure as variáveis de conexão no arquivo `.env`:

```env
DB_HOST=localhost
DB_NAME=projeto_analise_dados
DB_USER=postgres
DB_PASSWORD=sua_senha
DB_PORT=5432
```

Configure também as tabelas necessárias para a aplicação.

### 5. Executar a aplicação

```bash
python app.py
```

### 6. Acessar o sistema

Abra o navegador e acesse:

```text
http://127.0.0.1:5000
```

## Objetivo de impacto

O projeto busca contribuir para:

- Capacitação de empresários em análise de dados.
- Melhoria da tomada de decisões.
- Acompanhamento de indicadores de desempenho.
- Compartilhamento de experiências entre os participantes.
- Fortalecimento de uma rede de apoio empresarial.

## Autor

**Vitor Henrique**

GitHub: https://github.com/Vitorpythontxt

---

*Projeto acadêmico de extensão — Gestão Inteligente.*