
import streamlit as st
import pandas as pd
from datetime import datetime

# Simulação de dados de notícias
noticias = [
    {
        "Título": "Trabalho escravo é identificado em fazenda de algodão no Mato Grosso",
        "Link": "https://exemplo.com/noticia1",
        "Resumo": "Fiscalização encontra trabalhadores em condições degradantes em lavoura de algodão.",
        "Data": "2025-10-20",
        "Tema": "Trabalho escravo",
        "Região": "Mato Grosso"
    },
    {
        "Título": "Desmatamento ilegal avança em áreas de produção de soja no Pará",
        "Link": "https://exemplo.com/noticia2",
        "Resumo": "Estudo aponta aumento de desmatamento em regiões ligadas à exportação de grãos.",
        "Data": "2025-10-18",
        "Tema": "Desmatamento ilegal",
        "Região": "Pará"
    },
    {
        "Título": "Comunidades indígenas denunciam violência em áreas de expansão agrícola",
        "Link": "https://exemplo.com/noticia3",
        "Resumo": "Lideranças relatam ameaças e invasões em territórios próximos a plantações de soja.",
        "Data": "2025-10-15",
        "Tema": "Violência contra indígenas",
        "Região": "Maranhão"
    }
]

# Criar DataFrame
df = pd.DataFrame(noticias)

# Interface do Streamlit
st.title("Monitor de Violações de Direitos Humanos - Cadeias de Grãos e Algodão")

# Filtros
temas = st.multiselect("Filtrar por tema", options=df["Tema"].unique(), default=df["Tema"].unique())
regioes = st.multiselect("Filtrar por região", options=df["Região"].unique(), default=df["Região"].unique())

# Aplicar filtros
df_filtrado = df[df["Tema"].isin(temas) & df["Região"].isin(regioes)]

# Exibir resultados
st.subheader("Notícias encontradas")
for _, row in df_filtrado.iterrows():
    st.markdown(f"**{row['Título']}**")
    st.markdown(f"{row['Resumo']}")
    st.markdown(f"F4C5 {row['Data']} | F30D {row['Região']} | F3F7️ {row['Tema']}")
    st.markdown(f"F517 [Acessar notícia]({row['Link']})")
    st.markdown("---")

# Exportar para Excel
st.subheader("Exportar resultados")
if st.button("Exportar para Excel"):
    df_filtrado.to_excel("noticias_filtradas.xlsx", index=False)
    st.success("Arquivo 'noticias_filtradas.xlsx' gerado com sucesso.")
