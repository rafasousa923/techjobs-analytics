# TechJobs Analytics

Projeto de coleta, armazenamento e análise de vagas remotas de emprego na área de tecnologia, utilizando Python, APIs REST e banco de dados relacional.

## Objetivo

Desenvolver um pipeline de dados capaz de coletar informações de vagas de emprego, armazená-las de forma estruturada e gerar análises sobre o mercado de trabalho em tecnologia.

## Tecnologias

- Python
- SQLite
- Requests
- Git e GitHub
- API REST da Remotive

## Funcionalidades implementadas

- Coleta de vagas por meio de uma API REST.
- Filtragem de vagas por categoria.
- Tratamento de exceções em requisições HTTP.
- Armazenamento persistente em SQLite.
- Prevenção de registros duplicados.
- Consultas SQL parametrizadas.
- Agrupamento e contagem de vagas por categoria.
- Testes básicos de funções.

## Funcionalidades planejadas

- Análise de dados com Pandas.
- Dashboard interativo com Streamlit e Plotly.
- Análise de descrições de vagas com inteligência artificial.
- Automação da coleta de dados.

## Como executar

Clone o repositório e acesse a pasta do projeto.

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a coleta e o armazenamento das vagas:

```bash
python database.py
```

Execute as consultas ao banco de dados:

```bash
python teste_database.py
```

## Fonte dos dados

Os dados são fornecidos pela API pública da [Remotive](https://remotive.com/). As vagas possuem links para suas respectivas publicações originais.

## Status

Projeto em desenvolvimento.
