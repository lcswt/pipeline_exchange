import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Dashboard de Câmbio", layout="wide")

@st.cache_data
def load_gold_data():
    gold_files = [f for f in os.listdir("data/gold") if f.endswith(".parquet")]
    if not gold_files:
        return None
    
    latest_file = max(gold_files)
    df = pd.read_parquet(f"data/gold/{latest_file}")
    return df, latest_file

st.title("📊 Dashboard de Taxas de Câmbio")

data = load_gold_data()
if data is None:
    st.error("Nenhum arquivo de dados encontrado na pasta gold")
    st.stop()

df, filename = data
st.info(f"Dados carregados: {filename} ({len(df)} moedas)")

st.subheader("Variação Percentual")
df_filtered = df[df['percentage_change'] != 'Data not found']
if not df_filtered.empty:
    df_filtered['percentage_change'] = pd.to_numeric(df_filtered['percentage_change'])
    df_change_sorted = df_filtered.sort_values('percentage_change')
    
    # Separar valores positivos e negativos
    chart_data = df_change_sorted.set_index('currency')
    chart_data['Quedas'] = chart_data['percentage_change'].where(chart_data['percentage_change'] < 0, 0)
    chart_data['Altas'] = chart_data['percentage_change'].where(chart_data['percentage_change'] >= 0, 0)
    
    st.bar_chart(chart_data[['Quedas', 'Altas']], color=['#ff4444', '#44ff44'])

st.subheader("📈 Maiores Variações")
col3, col4 = st.columns(2)

if 'df_filtered' in locals() and not df_filtered.empty:
    with col3:
        st.write("**Maiores Altas**")
        top_gains = df_filtered.nlargest(5, 'percentage_change')[['currency', 'percentage_change']]
        st.dataframe(top_gains, hide_index=True)
    
    with col4:
        st.write("**Maiores Quedas**")
        top_losses = df_filtered.nsmallest(5, 'percentage_change')[['currency', 'percentage_change']]
        st.dataframe(top_losses, hide_index=True)

st.subheader("📋 Dados Completos")
st.dataframe(df, use_container_width=True)