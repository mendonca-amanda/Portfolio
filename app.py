import streamlit as st

st.set_page_config(
    page_title="Portfólio de Data Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Portfólio de Data Analyst — Amanda Silva Mendonça")

st.write("""
Olá! Sou Amanda Silva Mendonça e transformo dados bagunçados em insights claros para tomada de decisão.
         
Aqui demonstro:
- 📈 Excel Avançado & VBA
- 🗃️ SQL
- 🐍 Python
- 📊 Power BI
- 🗣️ Comunicação de insights
""")

st.subheader("🔗 Projetos")
st.markdown("""
1️⃣ [Evitando Perda de Clientes](./1_Churn_Analysis)  
2️⃣ [Otimização de Estoque](./2_Stock_Optimization)  
3️⃣ [Performance de Campanhas de Marketing](./3_Marketing_Performance)
""")

st.subheader("📚 Sobre Mim")
st.markdown("[Clique aqui para saber mais](./About)")
