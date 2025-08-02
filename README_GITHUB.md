# RAIS Status Prediction App

Uma aplicação Streamlit para predição de status trabalhista usando dados da RAIS (Relação Anual de Informações Sociais).

## 🔮 Sobre a Aplicação

Esta aplicação utiliza um modelo de Árvore de Decisão para prever se um trabalhador será **Ativo** ou **Desligado** com base em características demográficas, do emprego e da empresa.

## 🚀 Como Executar Localmente

1. Clone o repositório:
```bash
git clone <seu-repositorio>
cd <nome-do-repositorio>
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Execute a aplicação:
```bash
streamlit run app.py
```

4. Acesse no navegador: `http://localhost:8501`

## 📊 Características do Modelo

- **Algoritmo**: Decision Tree Classifier (scikit-learn)
- **Dados de Treinamento**: RAIS 2014
- **Variável Alvo**: Status (Ativo/Desligado)
- **Features**: 13 características demográficas, empresariais e do vínculo trabalhista

### Features utilizadas:
- Informações geográficas (município de trabalho e residência)
- Informações temporais (mês de admissão, mês de desligamento e idade)
- Classificação da empresa (CNAE, IBGE Subsetor, tamanho, tipo, natureza jurídica)
- Informações do vínculo trabalhista (tipo de vínculo, ocupação CBO)

## 📁 Estrutura do Projeto

```
├── app.py                    # Aplicação principal Streamlit
├── requirements.txt          # Dependências Python
├── decision_tree_model.joblib # Modelo treinado
├── data/                     # Dados de referência
│   └── rais_2018.csv
└── README.md                # Este arquivo
```

## ⚠️ Nota Importante

O campo "Mês Desligamento" é usado como feature pelo modelo, sendo 0 para trabalhadores ativos e 1-12 para o mês em que ocorreu o desligamento.

## 🛠️ Tecnologias Utilizadas

- **Streamlit**: Interface web
- **Pandas**: Manipulação de dados
- **Scikit-learn**: Modelo de machine learning
- **Joblib**: Serialização do modelo
