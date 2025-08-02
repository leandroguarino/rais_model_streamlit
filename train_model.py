"""
Script para treinar e salvar o modelo de Árvore de Decisão
Execute este script se o modelo decision_tree_model.joblib não existir
"""

import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import os

def train_and_save_model():
    """Treina um modelo de árvore de decisão e salva no formato joblib"""
    
    print("Carregando dados...")
    # Carregar dados
    df = pd.read_csv('../data/rais_2014.csv')
    
    print("Preparando dados...")
    # Remover a coluna IBGE Subsetor se existir
    if 'IBGE Subsetor' in df.columns:
        df.drop(columns=['IBGE Subsetor'], inplace=True)
    
    # Definir colunas categóricas
    categorical_columns = [
        'Mun Trab',
        'Município', 
        'CNAE 2.0 Classe',
        'CNAE 95 Classe',
        'Tipo Vínculo',
        'CBO Ocupação 2002',
        'Tamanho Estabelecimento',
        'Tipo Estab',
        'Natureza Jurídica'
    ]
    
    # Converter colunas para categóricas
    for col in categorical_columns:
        if col in df.columns:
            df[col] = df[col].astype('category')
    
    # Criar coluna Status baseada no Mês Desligamento
    df['Status'] = df['Mês Desligamento'].apply(lambda x: 'Desligado' if x != 0 else 'Ativo')
    
    # Remover linhas com valores nulos em CBO Ocupação 2002
    df.dropna(subset=['CBO Ocupação 2002'], inplace=True)
    
    print("Codificando variáveis categóricas...")
    # Codificar variáveis categóricas
    label_encoders = {}
    for col in categorical_columns:
        if col in df.columns:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col])
            label_encoders[col] = le
    
    # Definir features e target
    # Excluir Status, Mês Desligamento e CBO Ocupação 2002 das features
    features_to_exclude = ['Status', 'Mês Desligamento', 'CBO Ocupação 2002']
    X = df.drop(columns=features_to_exclude)
    y = df['Status']
    
    print(f"Features utilizadas: {list(X.columns)}")
    print(f"Número de amostras: {len(X)}")
    
    # Dividir dados em treino e teste
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Treinando modelo...")
    # Treinar o modelo
    clf = DecisionTreeClassifier(random_state=42)
    clf.fit(X_train, y_train)
    
    # Avaliar o modelo
    accuracy = clf.score(X_test, y_test)
    print(f"Acurácia do modelo: {accuracy:.4f}")
    
    # Salvar o modelo
    model_path = '../decision_tree_model.joblib'
    joblib.dump(clf, model_path)
    print(f"Modelo salvo em: {model_path}")
    
    # Salvar os encoders para uso futuro
    encoders_path = '../label_encoders.joblib'
    joblib.dump(label_encoders, encoders_path)
    print(f"Encoders salvos em: {encoders_path}")
    
    return clf, label_encoders

if __name__ == "__main__":
    # Verificar se o modelo já existe
    if os.path.exists('../decision_tree_model.joblib'):
        print("Modelo já existe! Se desejar retreinar, delete o arquivo decision_tree_model.joblib primeiro.")
    else:
        print("Iniciando treinamento do modelo...")
        model, encoders = train_and_save_model()
        print("Treinamento concluído!")
