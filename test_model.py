import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder

# Teste simples para verificar se o modelo e dados funcionam
try:
    # Carregar modelo
    model = joblib.load("../decision_tree_model.joblib")
    print("Modelo carregado com sucesso!")
    print("Features esperadas:", model.feature_names_in_)
    
    # Carregar dados de referência
    df_ref = pd.read_csv("../data/rais_2018.csv")
    print("Dados de referência carregados com sucesso!")
    print("Primeiras linhas:")
    print(df_ref.head())
    
    # Testar codificação
    categorical_columns = [
        'Mun Trab', 'Município', 'CNAE 2.0 Classe', 'CNAE 95 Classe',
        'IBGE Subsetor', 'Tipo Vínculo', 'CBO Ocupação 2002', 
        'Tamanho Estabelecimento', 'Tipo Estab', 'Natureza Jurídica'
    ]
    
    encoders = {}
    for col in categorical_columns:
        if col in df_ref.columns:
            le = LabelEncoder()
            unique_values = df_ref[col].dropna().unique()
            le.fit(unique_values)
            encoders[col] = le
            print(f"{col}: {len(unique_values)} valores únicos")
    
    print("Teste concluído com sucesso!")
    
except Exception as e:
    print(f"Erro: {e}")
