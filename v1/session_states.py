import streamlit as st

def session_yeni_soru():
    if "YS_secilen_kategori" not in st.session_state:
        st.session_state.YS_secilen_kategori = "General"  # Varsayılan kategori


def init_states():

    """Gerekli session_state değişkenlerini başlatır."""


    if "etiketler" not in st.session_state:
        st.session_state.YS_etiketler = []



def YS_kategori_guncelle(kategori: str):
    if kategori:
        st.session_state.YS_secilen_kategori = kategori



