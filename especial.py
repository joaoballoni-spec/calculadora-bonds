import streamlit as st
import pandas as pd
from datetime import datetime

# Configuração da página no celular
st.set_page_config(page_title="Calculadora de Bonds", layout="centered")

st.title("📊 Análise de Saída de Bond")
st.write("Compare o rendimento da compra com a venda antecipada hoje.")

# 1. ENTRADA DE DADOS (Interface com botões e campos)
with st.container():
    empresa = st.text_input("Nome do Bond", "Embraer")
    data_compra = st.date_input("Data da Compra", datetime(2025, 1, 1))
    
    col1, col2 = st.columns(2)
    with col1:
        preco_pago = st.number_input("Preço Pago (US$)", min_value=1.0, value=950.0, step=1.0)
        cupom_anual = st.number_input("Cupom Anual (%)", min_value=0.0, value=5.5, step=0.1)
    with col2:
        preco_hoje = st.number_input("Preço de Mercado Hoje (US$)", min_value=1.0, value=980.0, step=1.0)
        qtd = st.number_input("Quantidade", min_value=1, value=10)

# 2. PROCESSAMENTO
data_hoje = datetime.now().date()
dias_posse = (data_hoje - data_compra).days
anos_posse = max(dias_posse / 365.25, 0.01)

# 3. CÁLCULOS
yield_na_compra = ((1000 * (cupom_anual / 100)) / preco_pago) * 100
num_cupons = int(dias_posse / 182.5)
total_cupons = (1000 * (cupom_anual / 100) / 2) * num_cupons * qtd
lucro_capital = (preco_hoje - preco_pago) * qtd
resultado_total = lucro_capital + total_cupons

rentabilidade_total_perc = (resultado_total / (preco_pago * qtd)) * 100
yield_real_anualizado = ((1 + (rentabilidade_total_perc/100))**(1/anos_posse) - 1) * 100

# 4. EXIBIÇÃO DOS RESULTADOS
st.divider()
st.subheader(f"Resultado: {empresa}")

c1, c2, c3 = st.columns(3)
c1.metric("Ganho Capital", f"US$ {lucro_capital:,.2f}")
c2.metric("Total Cupons", f"US$ {total_cupons:,.2f}")
c3.metric("Lucro Total", f"US$ {resultado_total:,.2f}")

st.divider()
st.write(f"📅 **Tempo de posse:** {dias_posse} dias")

# Comparação de Yields
col_y1, col_y2 = st.columns(2)
col_y1.info(f"**Yield na Compra**\n\n{yield_na_compra:.2f}% a.a.")
col_y2.success(f"**Yield Realizado (Hoje)**\n\n{yield_real_anualizado:.2f}% a.a.")

if yield_real_anualizado > yield_na_compra:
    st.balloons()
    st.success("✅ Estratégia: Venda vantajosa! O mercado está pagando um prêmio.")
else:
    st.warning("⚠️ Estratégia: Rendimento atual abaixo do yield de compra. Considere manter.")