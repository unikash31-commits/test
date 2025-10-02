import streamlit as st
import requests
from bs4 import BeautifulSoup

st.markdown("""
    <style>
    .stApp {
        background-image: url("https://images.assetsdelivery.com/compings_v2/elen1/elen11611/elen1161100232.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.title("Price of crypto")
option = st.selectbox(
    'Choose the crypto:',
    ['bitcoin', 'etherium', 'doge coin']
)
list = ["https://www.google.com/finance/quote/BTC-INR?authuser=0","https://www.google.com/finance/quote/ETH-INR?authuser=0","https://www.google.com/finance/quote/DOGE-INR?authuser=0"]
if option == 'bitcoin':
    url = list[0]
elif option == 'etherium':
    url = list[1]
else:
    url = list[2]
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
price_div = soup.find("div", class_="YMlKec fxKbKc")
price = price_div.text
if st.button("view price"):
    st.write(f"the price of {option} is {price}")