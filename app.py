import streamlit as st
from bot.client import get_binance_client
from bot.orders import place_order
import logging

st.set_page_config(page_title="Trading Bot", layout="centered")
st.title("📈 Binance Futures Testnet Trader")

client = get_binance_client()

with st.form("order_form"):
    col1, col2 = st.columns(2)
    with col1:
        symbol = st.text_input("Symbol", "BTCUSDT").upper()
        side = st.selectbox("Side", ["BUY", "SELL"])
        order_type = st.selectbox("Type", ["MARKET", "LIMIT"])
    with col2:
        quantity = st.number_input("Quantity", min_value=0.001, value=0.001, step=0.001, format="%.3f")
        price = None
        if order_type == "LIMIT":
            price = st.number_input("Limit Price", min_value=0.01, value=50000.0, step=100.0)

    submitted = st.form_submit_button("Place Order")

if submitted:
    try:
        response = place_order(client, symbol, side, order_type, quantity, price)
        st.success(f"Order placed! ID: {response['orderId']} | Status: {response['status']}")
        st.json(response)
    except Exception as e:
        st.error(f" {e}")