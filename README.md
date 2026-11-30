# TechJobs Analytics

Dashboard interativo para coleta, armazenamento e análise de vagas remotas de emprego, com integração de inteligência artificial para interpretação de requisitos profissionais e geração de planos de estudos personalizados.

## Objetivo

O projeto foi desenvolvido com o objetivo de aplicar conhecimentos de desenvolvimento de software, engenharia de dados, integração com APIs REST, banco de dados relacional, automação e inteligência artificial em uma aplicação prática.

## Funcionalidades

- Coleta de vagas através da API REST da Remotive.
- Armazenamento persistente em SQLite.
- Prevenção de registros duplicados.
- Tratamento e análise de dados com Pandas.
- Dashboard interativo com Streamlit e Plotly.
- Filtros por categoria, empresa e pesquisa textual.
- Ranking de empresas e tecnologias mencionadas.
- Visualização temporal das vagas armazenadas.
- Análise individual de vagas com Google Gemini.
- Extração de habilidades técnicas e comportamentais.
- Identificação de requisitos profissionais.
- Geração de planos de estudos com IA.
- Script de atualização automatizada do banco.
- Registro de eventos e erros através de logs.

  <img width="1600" height="765" alt="image" src="https://github.com/user-attachments/assets/0bb14208-e29d-4c62-a99e-86c70eec13b2" />
  <img width="1600" height="766" alt="image" src="https://github.com/user-attachments/assets/42171cb8-768e-43ad-9f13-a39c4ec58b25" />

  


## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Desenvolvimento da aplicação |
| Requests | Consumo de APIs REST |
| SQLite | Banco de dados relacional |
| Pandas | Tratamento e análise de dados |
| Streamlit | Interface web |
| Plotly | Visualização de dados |
| Google Gemini | Inteligência artificial generativa |
| BeautifulSoup | Tratamento de conteúdo HTML |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Logging | Monitoramento da execução |
| Git e GitHub | Controle de versão |

## Arquitetura

```text
Remotive API
     |
collector.py
     |
database.py
     |
  SQLite
     |
analysis.py
     |
   app.py <--> ai.py <--> Gemini API

automation.py coordena a coleta e o armazenamento.
```

## Instalação

Clone o repositório:

```bash
git clone https://github.com/rafasousa923/techjobs-analytics.git
cd techjobs-analytics
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração da inteligência artificial

Crie um arquivo `.env` com base no `.env.example` e configure uma chave válida da API do Google Gemini e um modelo disponível para sua conta.

Nunca compartilhe suas credenciais.

## Executando o projeto

Realize a coleta inicial:

```bash
python automation.py
```

Inicie o dashboard:

```bash
streamlit run app.py
```

A aplicação estará disponível em:

http://localhost:8501

## Automação

O script `automation.py` pode ser agendado através do Agendador de Tarefas do Windows ou de ferramentas equivalentes.

Os eventos e erros da coleta são registrados no arquivo `automation.log`.

## Boas práticas

- Modularização do código.
- Separação de responsabilidades.
- Consultas SQL parametrizadas.
- Gerenciamento de credenciais por variáveis de ambiente.
- Tratamento de exceções.
- Cache de dados.
- Controle de versionamento.
- Registro de eventos e falhas.

## Limitações

- Os dados representam as vagas coletadas da Remotive, não todo o mercado de trabalho.
- O ranking de tecnologias utiliza busca textual e pode apresentar falsos positivos.
- O banco acumula registros coletados e não verifica automaticamente se as vagas continuam abertas.
- As análises geradas por IA podem apresentar imprecisões.
- A disponibilidade da IA depende dos limites e das condições da API utilizada.

## Melhorias futuras

- Identificação mais precisa de tecnologias com NLP.
- Atualização de vagas existentes e controle de vagas expiradas.
- Migração para PostgreSQL.
- Ampliação dos testes automatizados.
- Implementação de CI/CD.
- Hospedagem em nuvem.

## Fonte dos dados

Os dados são fornecidos pela API da [Remotive](https://remotive.com/). Consulte os links originais das vagas para obter informações atualizadas.
