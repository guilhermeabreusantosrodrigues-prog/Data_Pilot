
# 📊 Data Pilot — Intelligent Sales Analytics

Dashboard de análise de vendas desenvolvido em Python, com inteligência artificial capaz de consultar métricas por meio de ferramentas (*Function Calling*).

O projeto combina análise de dados, visualização interativa e inteligência artificial para transformar perguntas em português em consultas sobre dados reais.

## 🚀 Funcionalidades

### Dashboard
- Receita total dos pedidos concluídos.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Taxa de cancelamento.
- Filtro por categoria de produtos.
- Gráfico de receita mensal.
- Ranking das cinco cidades com maior receita.

### Chat inteligente com IA
- Perguntas em linguagem natural.
- Seleção automática de ferramentas pelo modelo.
- Execução dos cálculos em Python.
- Respostas baseadas nos resultados reais da base.
- Consulta de métricas por categoria.
- Histórico de conversa durante a sessão.

## 🧠 Arquitetura

O projeto utiliza o conceito de Function Calling.

O modelo de IA identifica qual ferramenta deve ser utilizada, solicita sua execução e recebe o resultado calculado pelo Python.

O modelo não calcula nem inventa os indicadores.

**Fluxo de funcionamento:**

1. O usuário faz uma pergunta.
2. A IA identifica a ferramenta adequada.
3. O Python executa a função correspondente.
4. O resultado é enviado ao modelo.
5. A IA explica o resultado em português.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenRouter
- OpenAI Python SDK
- python-dotenv

## 📈 Ferramentas disponíveis para a IA

| Ferramenta | Descrição |
|---|---|
| `get_revenue` | Calcula a receita total |
| `get_completed_orders` | Conta pedidos concluídos |
| `get_average_ticket` | Calcula o ticket médio |
| `get_unique_customers` | Conta clientes únicos |
| `get_cancellation_rate` | Calcula a taxa de cancelamento |

As ferramentas permitem filtrar os resultados por categoria.

## 📂 Estrutura do projeto

```text
DataPilot/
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

Os dados foram reconstruídos manualmente a partir das informações exibidas nas aulas em vídeo, pois o arquivo CSV original não estava disponível.

A base possui registros de pedidos concluídos e cancelados, diferentes categorias, cidades, clientes e canais de venda.

Por se tratar de uma base de demonstração reconstruída, os resultados representam exclusivamente esses registros.

## ⚙️ Instalação e configuração

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd DataPilot
```

### 2. Criar ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
OPENROUTER_API_KEY=sua_chave_api
OPENROUTER_MODEL=nvidia/nemotron-3-ultra-550b-a55b:free
```

Obtenha sua chave em:

https://openrouter.ai/keys

O projeto utiliza um modelo gratuito compatível com chamadas de ferramentas. A disponibilidade e os limites de utilização dependem do OpenRouter.

**Nunca publique sua chave API no GitHub.**

### 6. Preparar os dados

```bash
python src/data_processing.py
```

Esse processo realiza a limpeza dos dados e gera o arquivo `sales_clean.csv`.

### 7. Executar a aplicação

```bash
streamlit run app.py
```

A aplicação será disponibilizada localmente em:

http://localhost:8501

## ✨ Melhoria implementada

Além das funcionalidades demonstradas nas aulas, foi implementado um gráfico com as cinco cidades que apresentam a maior receita, utilizando os pedidos concluídos como base de cálculo.

Também foi adicionada a possibilidade de consultar as métricas por categoria diretamente pelo chat.

## 🔐 Segurança

- A chave API é armazenada no arquivo `.env`.
- O `.env` está protegido pelo `.gitignore`.
- O `.env.example` contém apenas um modelo de configuração.
- O ambiente virtual não é enviado ao repositório.

## 👨‍💻 Autor

Desenvolvido como projeto final de estudo em Python, análise de dados e inteligência artificial.
