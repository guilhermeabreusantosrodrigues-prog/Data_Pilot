# 📊 Data Pilot — Intelligent Sales Analytics

Dashboard de análise de vendas desenvolvido em Python, com inteligência artificial capaz de consultar métricas por meio de ferramentas (*Function Calling*).

O projeto combina análise de dados, visualização interativa e inteligência artificial para transformar perguntas em português em consultas sobre dados de vendas.

## 🚀 Funcionalidades

### 📈 Dashboard
- Receita total dos pedidos concluídos.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Taxa de cancelamento.
- Filtro por categoria de produtos.
- Gráfico de receita mensal.
- Ranking das cinco cidades com maior receita.
- Visualização detalhada das transações.

### 🤖 Chat inteligente com IA
- Perguntas em linguagem natural.
- Seleção automática de ferramentas pelo modelo.
- Execução dos cálculos em Python.
- Respostas baseadas nos resultados reais da base.
- Consulta de métricas por categoria.
- Histórico de conversa durante a sessão.

## 🧠 Arquitetura do projeto

O projeto utiliza o conceito de **Function Calling**, permitindo que o modelo de inteligência artificial escolha qual função Python deve executar para responder às perguntas.

A IA não realiza os cálculos das métricas. Ela identifica a ferramenta adequada, recebe o resultado calculado pelo Python e apresenta a resposta em linguagem natural.

**Fluxo de funcionamento:**

1. O usuário faz uma pergunta em português.
2. A IA identifica a ferramenta adequada.
3. O Python executa a função correspondente.
4. O resultado é enviado de volta ao modelo.
5. A IA interpreta o resultado e responde ao usuário.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenRouter
- OpenAI Python SDK
- python-dotenv

## 📊 Ferramentas disponíveis para a IA

| Ferramenta | Descrição |
|---|---|
| `get_revenue` | Calcula a receita total |
| `get_completed_orders` | Conta pedidos concluídos |
| `get_average_ticket` | Calcula o ticket médio |
| `get_unique_customers` | Conta clientes únicos |
| `get_cancellation_rate` | Calcula a taxa de cancelamento |

Todas as ferramentas permitem filtrar os resultados por categoria de produto.

## 📂 Estrutura do projeto

```text
Data_Pilot/
│
├── data/
│   ├── sales.csv
│   └── sales_clean.csv
│
├── src/
│   ├── assistant.py
│   ├── data_processing.py
│   ├── metrics.py
│   └── test_openrouter.py
│
├── app.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 📊 Origem dos dados

A base de demonstração contém 30 registros de vendas referentes ao ano de 2025.

Os dados foram reconstruídos manualmente a partir das informações exibidas nas aulas em vídeo, pois o arquivo CSV original não estava disponível para download.

A base contém informações sobre produtos, categorias, clientes, cidades, canais de venda, quantidades, preços e status dos pedidos.

Por se tratar de uma base reconstruída para fins educacionais, os resultados representam exclusivamente esses registros de demonstração.

## ⚙️ Instalação e configuração

### 1. Clonar o repositório

```powershell
git clone https://github.com/guilhermeabreusantosrodrigues-prog/Data_Pilot.git

cd Data_Pilot
```

### 2. Criar o ambiente virtual

```powershell
python -m venv .venv
```

### 3. Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, seguindo o modelo do `.env.example`.

Configure:

```env
OPENROUTER_API_KEY=sua_chave_api
OPENROUTER_MODEL=nvidia/nemotron-3-ultra-550b-a55b:free
```

Obtenha sua chave em:

https://openrouter.ai/keys

O projeto utiliza um modelo gratuito compatível com chamadas de ferramentas (*Function Calling*). A disponibilidade e os limites de utilização dependem do OpenRouter.

**Importante:** nunca publique sua chave API no GitHub. O arquivo `.env` está protegido pelo `.gitignore`.

### 6. Preparar os dados

Execute:

```powershell
python src/data_processing.py
```

Esse processo realiza a limpeza e padronização dos dados, tratando espaços desnecessários, status, datas, valores numéricos e registros duplicados.

Ao final, gera o arquivo `sales_clean.csv`.

### 7. Executar a aplicação

Execute:

```powershell
streamlit run app.py
```

A aplicação estará disponível localmente em:

http://localhost:8501

## ✨ Melhorias implementadas

Além das funcionalidades principais demonstradas nas aulas, foram implementadas melhorias para ampliar a análise e a experiência de utilização:

- Gráfico das cinco cidades com maior receita, considerando pedidos concluídos.
- Consulta de métricas segmentadas por categoria diretamente pelo chat.
- Interface visual personalizada com tema escuro.
- Animações suaves e elementos interativos.
- Organização das funcionalidades em dois menus: Dashboard e Chat com dados.

## 🔐 Segurança

- A chave API é armazenada exclusivamente no arquivo `.env`.
- O `.env` está protegido pelo `.gitignore`.
- O `.env.example` contém apenas um modelo de configuração.
- O ambiente virtual não é enviado ao repositório.
- A aplicação utiliza variáveis de ambiente para carregar as credenciais.

## 👨‍💻 Autor

Desenvolvido como projeto final de estudo em Python, Análise de Dados e Inteligência Artificial.

**GitHub:** https://github.com/guilhermeabreusantosrodrigues-prog

**Repositório:** https://github.com/guilhermeabreusantosrodrigues-prog/Data_Pilot

## 🖥️ Demonstração da aplicação

### Dashboard

![Dashboard Data Pilot](screenshots/dashboard.webp)

### Chat inteligente com IA

![Chat Data Pilot](screenshots/chat.webp)