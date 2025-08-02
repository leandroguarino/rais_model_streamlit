# Aplicação de Predição de Status Trabalhista - RAIS

Esta aplicação Streamlit utiliza um modelo de Árvore de Decisão para prever se um trabalhador será **Ativo** ou **Desligado** com base em dados da RAIS (Relação Anual de Informações Sociais).

## 🚀 Como Executar

### Pré-requisitos
- Python 3.8 ou superior
- Pip (gerenciador de pacotes Python)

### Instalação

1. **Navegue até o diretório da aplicação:**
   ```bash
   cd streamlit_app
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute a aplicação:**
   ```bash
   streamlit run app.py
   ```

4. **Acesse a aplicação:**
   - A aplicação será aberta automaticamente no seu navegador
   - Caso não abra automaticamente, acesse: `http://localhost:8501`

## 📊 Como Usar

### Campos de Entrada
A aplicação solicita os seguintes dados para fazer a predição:

#### Informações Geográficas
- **Município de Trabalho**: Código do município onde o trabalho é exercido
- **Município**: Código do município de residência

#### Informações Temporais
- **Mês de Admissão**: Mês em que o trabalhador foi admitido (1-12)
- **Idade**: Idade do trabalhador

#### Informações da Empresa
- **CNAE 2.0 Classe**: Classificação Nacional de Atividades Econômicas (versão 2.0)
- **CNAE 95 Classe**: Classificação Nacional de Atividades Econômicas (versão 95)
- **Tamanho do Estabelecimento**: Porte da empresa
- **Tipo de Estabelecimento**: Categoria do estabelecimento
- **Natureza Jurídica**: Forma jurídica da empresa

#### Informações do Vínculo
- **Tipo de Vínculo**: Tipo de contrato de trabalho
- **CBO Ocupação 2002**: Classificação Brasileira de Ocupações

### Resultado da Predição
Após preencher todos os campos e clicar em "Fazer Predição", a aplicação mostrará:

- **Predição**: Se o trabalhador será "Ativo" ou "Desligado"
- **Probabilidades**: Percentual de confiança para cada classe
- **Dados Processados**: Os dados que foram enviados para o modelo (opcional)

## 🔧 Estrutura do Projeto

```
streamlit_app/
├── app.py              # Aplicação principal do Streamlit
├── requirements.txt    # Dependências Python
└── README.md          # Este arquivo
```

## 📈 Sobre o Modelo

O modelo de Árvore de Decisão foi treinado com dados da RAIS para identificar padrões que levam à manutenção ou desligamento de trabalhadores. 

### Características do Modelo:
- **Algoritmo**: Decision Tree Classifier (scikit-learn)
- **Dados de Treinamento**: RAIS 2014
- **Variável Alvo**: Status (Ativo/Desligado)
- **Features**: 11 características demográficas, empresariais e do vínculo trabalhista

## ⚠️ Observações Importantes

1. **Dados de Referência**: A aplicação usa dados de 2014 como referência para os valores únicos das variáveis categóricas
2. **Modelo**: Certifique-se de que o arquivo `decision_tree_model.joblib` está presente no diretório pai
3. **Dados**: O arquivo `rais_2014.csv` deve estar no diretório `../data/` para carregar os valores de referência

## 🛠️ Troubleshooting

### Erro: "Modelo não encontrado"
- Verifique se o arquivo `decision_tree_model.joblib` está no diretório correto
- O caminho esperado é: `../decision_tree_model.joblib`

### Erro: "Dados de referência não encontrados"
- Verifique se o arquivo `rais_2014.csv` está em `../data/rais_2014.csv`

### Erro: "Valor não reconhecido"
- Isso pode acontecer se um valor inserido não existe nos dados de treinamento
- Use apenas valores que aparecem nas listas suspensas da interface

## 📝 Logs e Debug
Para ver logs detalhados, execute a aplicação com:
```bash
streamlit run app.py --logger.level=debug
```
