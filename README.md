# Social Media Addiction Analytics Dashboard

Dashboard interativo desenvolvido com Streamlit para análise de padrões comportamentais relacionados ao vício em redes sociais entre estudantes ao redor do mundo.

Projeto criado em um curso de imersão da Alura.


## Sobre o Projeto

Este projeto analisa dados de **705 estudantes** de diversos países para identificar padrões de uso de redes sociais e seu impacto em aspectos como:

- Desempenho acadêmico
- Qualidade do sono
- Saúde mental
- Distribuição geográfica

## Funcionalidades

### Visualizações Interativas

- **Overview**: Métricas principais e distribuições gerais
- **Patterns**: Análise de correlações e tendências por idade, gênero e relacionamento
- **Geographic**: Mapa mundial de distribuição e ranking por país
- **Data**: Visualização e download dos dados filtrados

### Filtros Dinâmicos

- Faixa etária
- Gênero
- Nível acadêmico
- País
- Plataforma mais utilizada

### Métricas Principais

- Score médio de vício (0-10)
- Tempo médio de uso diário
- Percentual de impacto acadêmico
- Média de horas de sono
- Score de saúde mental

## Como Executar

### Pré-requisitos

- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone o repositório**
```bash
git clone https://github.com/belletb/imersao_alura.git
cd imersao_alura
```

2. **Crie um ambiente virtual (opcional, mas recomendado)**
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Execute o dashboard**
```bash
streamlit run app.py
```

5. **Acesse no navegador**
```
http://localhost:8501
```

## 📁 Estrutura do Projeto

```
social-media-analytics/
│
├── app.py                          # Aplicação principal Streamlit
├── requirements.txt                # Dependências do projeto
├── README.md                       # Documentação
│
├── data/
│   └── students_social_media_addiction.csv  # Dataset
│
└── .devcontainer/
    └── devcontainer.json          # Configuração para GitHub Codespaces
```

## Sobre o Dataset

O dataset contém informações de 705 estudantes com as seguintes variáveis:

| Coluna | Descrição | Tipo |
|--------|-----------|------|
| `Student_ID` | Identificador único | Integer |
| `Age` | Idade do estudante | Integer |
| `Gender` | Gênero | String |
| `Academic_Level` | Nível acadêmico | String |
| `Country` | País de origem | String |
| `Avg_Daily_Usage_Hours` | Horas diárias de uso | Float |
| `Most_Used_Platform` | Plataforma mais utilizada | String |
| `Affects_Academic_Performance` | Impacto acadêmico (Yes/No) | String |
| `Sleep_Hours_Per_Night` | Horas de sono por noite | Float |
| `Mental_Health_Score` | Score de saúde mental (0-10) | Integer |
| `Relationship_Status` | Status de relacionamento | String |
| `Conflicts_Over_Social_Media` | Conflitos relacionados (0-5) | Integer |
| `Addicted_Score` | Score de vício (0-10) | Integer |

## Tecnologias Utilizadas

- **[Streamlit](https://streamlit.io/)** - Framework para criação de dashboards
- **[Pandas](https://pandas.pydata.org/)** - Manipulação e análise de dados
- **[Plotly](https://plotly.com/)** - Visualizações interativas
- **[Python](https://www.python.org/)** - Linguagem de programação

## Preview

### Dashboard Principal
<img alt="principal" src="./screenshots/preview1.png" />

### Análise de Padrões
<img alt="padroes" src="./screenshots/preview2.png" />

### Distribuição Geográfica
<img alt="mapa" src="./screenshots/preview3.png" />



---
