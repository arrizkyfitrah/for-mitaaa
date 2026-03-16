import streamlit as st
import time

st.set_page_config(page_title="Surprise Buat Kamu!", page_icon="💌")

st.title("Hai, sayanganku! 💌")
st.write("Aku ada sesuatu nih buat kamu. Coba tebak apa?")

tombol_rahasia = st.button("Pencet Di Sini Ya baby!")

if tombol_rahasia:
    with st.spinner("Tunggu sebentar ya cantik..."):
        time.sleep(2)
    
    st.balloons()
    
    st.success("Tadaaaa! hehee 🎉")
    st.subheader("Makasih ya udah selalu nemenin kikii.")
    st.write("Walaupun kiki sibuk ngerjain laporan dan praktikum terus, kamu selalu sabar dan support kikii.")
    st.write("Semoga hari-harimu selalu seindah senyummu. Hehe.")
    st.write("~ Dari Kiki ❤️")