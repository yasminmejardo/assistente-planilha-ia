import streamlit as st
import pandas as pd
import google.generativeai as genai

# Configuração da IA
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-1.5-flash")

st.set_page_config(page_title="Assistente de Planilhas com IA", page_icon="🤖")
st.title("🤖 Assistente de Planilhas com IA")
st.write("Envie uma planilha Excel e faça perguntas sobre os dados!")

# Upload da planilha
arquivo = st.file_uploader("📂 Envie sua planilha (.xlsx)", type=["xlsx"])

if arquivo:
    df = pd.read_excel(arquivo)
    st.success("Planilha carregada com sucesso!")
    st.dataframe(df.head(10))

    # Pergunta do usuário
    pergunta = st.text_input("💬 Faça uma pergunta sobre os dados:")

    if pergunta:
        with st.spinner("Analisando..."):
            resumo = df.describe(include="all").to_string()
            amostra = df.head(20).to_string()

            prompt = f"""
Você é um assistente de análise de dados.
Aqui está um resumo da planilha:
{resumo}

Amostra dos dados:
{amostra}

Pergunta do usuário: {pergunta}
Responda de forma clara e objetiva em português.
"""
            resposta = model.generate_content(prompt)
            st.write("### 📊 Resposta:")
            st.write(resposta.text)