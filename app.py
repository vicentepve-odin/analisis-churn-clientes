import streamlit as st
import pandas as pd
import joblib

st.title("Predicción de Churn de Clientes")
st.write("Sube un archivo CSV de clientes para evaluar su riesgo de cancelación.")

uploaded_file = st.file_uploader("Cargar dataset CSV", type=["csv"])

if uploaded_file is not None:
    df_input = pd.read_csv(uploaded_file)
    model = joblib.load("modelo_churn.pkl")
    model_cols = joblib.load("columnas_modelo.pkl")
    
    # Preprocesamiento rápido
    df_encoded = pd.get_dummies(df_input)
    df_encoded = df_encoded.reindex(columns=model_cols, fill_value=0)
    
    # Predicciones
    preds = model.predict(df_encoded)
    probs = model.predict_proba(df_encoded)[:, 1]
    
    df_input['Riesgo_Churn'] = ["Alto" if p == 1 else "Bajo" for p in preds]
    df_input['Probabilidad_Churn'] = (probs * 100).round(2)
    
    st.subheader("Resultados")
    st.dataframe(df_input[['Riesgo_Churn', 'Probabilidad_Churn']])