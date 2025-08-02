import streamlit as st
import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder
import os

# Configuração da página
st.set_page_config(
    page_title="Predição de Status Trabalhista - RAIS",
    page_icon="🔮",
    layout="wide"
)

st.title("🔮 Predição de Status Trabalhista - RAIS")
st.markdown("Esta aplicação utiliza um modelo de Árvore de Decisão para prever se um trabalhador será **Ativo** ou **Desligado**.")

# Carregamento do modelo
@st.cache_resource
def load_model():
    try:
        # Usar caminho relativo para deploy
        model_path = "decision_tree_model.joblib"
        if os.path.exists(model_path):
            model = joblib.load(model_path)
            return model
        else:
            st.error(f"Modelo não encontrado no caminho: {model_path}")
            return None
    except Exception as e:
        st.error(f"Erro ao carregar o modelo: {str(e)}")
        return None

# Carregamento dos dados de referência para obter os valores únicos
@st.cache_data
def load_reference_data():
    try:
        # Usar caminho relativo para deploy
        df_ref = pd.read_csv("data/rais_2018.csv")
        return df_ref
    except Exception as e:
        st.error(f"Erro ao carregar dados de referência: {str(e)}")
        return None

# Função para criar encoders baseados nos dados de referência
@st.cache_resource
def create_encoders(df_ref):
    categorical_columns = [
        'Mun Trab', 'Município', 'CNAE 2.0 Classe', 'CNAE 95 Classe',
        'IBGE Subsetor', 'Tipo Vínculo', 'CBO Ocupação 2002', 
        'Tamanho Estabelecimento', 'Tipo Estab', 'Natureza Jurídica'
    ]
    
    encoders = {}
    for col in categorical_columns:
        if col in df_ref.columns:
            le = LabelEncoder()
            # Remover valores nulos antes de ajustar o encoder
            unique_values = df_ref[col].dropna().unique()
            le.fit(unique_values)
            encoders[col] = le
    
    return encoders

# Carregar modelo e dados
model = load_model()
df_reference = load_reference_data()

if model is None or df_reference is None:
    st.stop()

encoders = create_encoders(df_reference)

# Interface do usuário
st.sidebar.header("📝 Parâmetros de Entrada")

# Campos de entrada
col1, col2 = st.columns(2)

with col1:
    st.subheader("Informações Geográficas")
    
    # Mun Trab
    mun_trab_options = sorted(df_reference['Mun Trab'].dropna().unique())
    mun_trab = st.selectbox("Município de Trabalho", mun_trab_options)
    
    # Município
    municipio_options = sorted(df_reference['Município'].dropna().unique())
    municipio = st.selectbox("Município", municipio_options)

with col2:
    st.subheader("Informações Temporais")
    
    # Mês Admissão
    mes_admissao = st.slider("Mês de Admissão", min_value=1, max_value=12, value=1)
    
    # Mês Desligamento
    mes_desligamento = st.slider("Mês de Desligamento", min_value=0, max_value=12, value=0, 
                                help="0 = Ainda ativo, 1-12 = Mês do desligamento")
    
    # Idade
    idade = st.number_input("Idade", min_value=14, max_value=100, value=30)

# Segunda linha de colunas
col3, col4 = st.columns(2)

with col3:
    st.subheader("Informações da Empresa")
    
    # CNAE 2.0 Classe
    cnae_20_options = sorted(df_reference['CNAE 2.0 Classe'].dropna().unique())
    cnae_20 = st.selectbox("CNAE 2.0 Classe", cnae_20_options)
    
    # CNAE 95 Classe
    cnae_95_options = sorted(df_reference['CNAE 95 Classe'].dropna().unique())
    cnae_95 = st.selectbox("CNAE 95 Classe", cnae_95_options)
    
    # IBGE Subsetor
    ibge_subsetor_options = sorted(df_reference['IBGE Subsetor'].dropna().unique())
    ibge_subsetor = st.selectbox("IBGE Subsetor", ibge_subsetor_options)
    
    # Tamanho Estabelecimento
    tamanho_estab_options = sorted(df_reference['Tamanho Estabelecimento'].dropna().unique())
    tamanho_estab = st.selectbox("Tamanho do Estabelecimento", tamanho_estab_options)
    
    # Tipo Estab
    tipo_estab_options = sorted(df_reference['Tipo Estab'].dropna().unique())
    tipo_estab = st.selectbox("Tipo de Estabelecimento", tipo_estab_options)

with col4:
    st.subheader("Informações do Vínculo")
    
    # Tipo Vínculo
    tipo_vinculo_options = sorted(df_reference['Tipo Vínculo'].dropna().unique())
    tipo_vinculo = st.selectbox("Tipo de Vínculo", tipo_vinculo_options)
    
    # CBO Ocupação 2002
    cbo_options = sorted(df_reference['CBO Ocupação 2002'].dropna().unique())
    cbo_ocupacao = st.selectbox("CBO Ocupação 2002", cbo_options)
    
    # Natureza Jurídica
    natureza_juridica_options = sorted(df_reference['Natureza Jurídica'].dropna().unique())
    natureza_juridica = st.selectbox("Natureza Jurídica", natureza_juridica_options)

# Botão de predição
st.markdown("---")
if st.button("🔮 Fazer Predição", type="primary"):
    try:
        # Preparar os dados de entrada
        input_data = {
            'Mun Trab': mun_trab,
            'Município': municipio,
            'Mês Admissão': mes_admissao,
            'Mês Desligamento': mes_desligamento,
            'CNAE 2.0 Classe': cnae_20,
            'CNAE 95 Classe': cnae_95,
            'IBGE Subsetor': ibge_subsetor,
            'Tipo Vínculo': tipo_vinculo,
            'CBO Ocupação 2002': cbo_ocupacao,
            'Idade': idade,
            'Tamanho Estabelecimento': tamanho_estab,
            'Tipo Estab': tipo_estab,
            'Natureza Jurídica': natureza_juridica
        }
        
        # Criar DataFrame
        input_df = pd.DataFrame([input_data])
        
        # Reordenar as colunas para corresponder à ordem esperada pelo modelo
        expected_features = [
            'Mun Trab', 'Município', 'Mês Admissão', 'Mês Desligamento',
            'CNAE 2.0 Classe', 'CNAE 95 Classe', 'IBGE Subsetor', 'Tipo Vínculo',
            'CBO Ocupação 2002', 'Idade', 'Tamanho Estabelecimento', 'Tipo Estab',
            'Natureza Jurídica'
        ]
        input_df = input_df[expected_features]
        
        # Aplicar encoders nas colunas categóricas
        for col in input_df.columns:
            if col in encoders:
                try:
                    input_df[col] = encoders[col].transform(input_df[col])
                except ValueError:
                    st.error(f"Valor não reconhecido para {col}: {input_df[col].iloc[0]}")
                    st.stop()
        
        # Fazer a predição
        prediction = model.predict(input_df)
        prediction_proba = model.predict_proba(input_df)
        
        # Mostrar resultados
        st.markdown("## 📊 Resultado da Predição")
        
        col_result1, col_result2 = st.columns(2)
        
        with col_result1:
            result = prediction[0]
            if result == "Ativo":
                st.success(f"**Predição: {result}** ✅")
            else:
                st.error(f"**Predição: {result}** ❌")
        
        with col_result2:
            st.subheader("Probabilidades:")
            for i, class_name in enumerate(model.classes_):
                prob = prediction_proba[0][i] * 100
                st.write(f"**{class_name}**: {prob:.2f}%")
                st.progress(prob/100)
        
        # Mostrar dados de entrada processados
        with st.expander("🔍 Ver dados processados"):
            st.write("**Dados originais selecionados:**")
            original_df = pd.DataFrame([input_data])
            st.dataframe(original_df)
            
            st.write("**Dados codificados enviados para o modelo:**")
            st.dataframe(input_df)
            
    except Exception as e:
        st.error(f"Erro durante a predição: {str(e)}")

# Informações sobre o modelo
st.markdown("---")
st.markdown("## ℹ️ Sobre o Modelo")
st.info("""
Este modelo foi treinado com dados da RAIS (Relação Anual de Informações Sociais) para prever 
se um trabalhador será mantido ativo ou será desligado com base em suas características 
demográficas, do emprego e da empresa.

**Características utilizadas:**
- Informações geográficas (município de trabalho e residência)
- Informações temporais (mês de admissão, mês de desligamento e idade)
- Classificação da empresa (CNAE, IBGE Subsetor, tamanho, tipo, natureza jurídica)
- Informações do vínculo trabalhista (tipo de vínculo, ocupação CBO)

**Nota importante:** O campo "Mês Desligamento" é usado como feature pelo modelo, sendo 0 para trabalhadores ativos e 1-12 para o mês em que ocorreu o desligamento.
""")
