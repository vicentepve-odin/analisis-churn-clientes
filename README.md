# Predicción de Churn de Clientes (Telco Customer Churn)

Este proyecto realiza un análisis integral de ciencia de datos sobre una compañía de telecomunicaciones para identificar los patrones asociados a la fuga de clientes (*churn*) y predecir qué usuarios están en riesgo de cancelar su servicio.

---

## 📌 Contexto del Problema
La retención de clientes es crítica para la rentabilidad en telecomunicaciones. Adquirir un nuevo cliente es significativamente más costoso que conservar uno existente. El objetivo principal de este modelo es detectar señales tempranas de insatisfacción para permitir acciones preventivas de fidelización.

---

## 📊 Principales Hallazgos (Insights de Negocio)
* **Contrato y permanencia:** Los clientes con contrato de mes a mes (`Month-to-month`) y con menos de 12 meses de antigüedad presentan la mayor tasa de cancelación.
* **Tipo de servicio:** Los usuarios del servicio de **Fibra Óptica** muestran un porcentaje de fuga superior al de otros servicios de Internet, concentrado principalmente en tarifas mensuales elevadas (>$70/mes).
* **Factor precio:** Los clientes en rangos tarifarios altos con baja antigüedad constituyen el perfil de mayor riesgo.

---

## 🛠️ Tecnologías Utilizadas
* **Lenguaje:** Python 3.x
* **Manipulación y EDA:** Pandas, NumPy, Matplotlib, Seaborn
* **Machine Learning:** Scikit-Learn (Logistic Regression, Random Forest, Gradient Boosting)
* **Despliegue/Interfaz:** Streamlit
* **Gestión de Entorno:** Virtualenv, Joblib

---

## 🚀 Cómo Ejecutar este Proyecto Localmente

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/TU_USUARIO/analisis-churn-clientes.git](https://github.com/TU_USUARIO/analisis-churn-clientes.git)
   cd analisis-churn-clientes
   ```

2. **Crear y activar entorno virtual:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Instalar dependencias:**
   ```powershell
   pip install pandas numpy matplotlib seaborn scikit-learn jupyter streamlit joblib
   ```

4. **Lanzar la app interactiva de Streamlit:**
   ```powershell
   streamlit run app.py
   ```