import streamlit as st

def init_states():

    """Gerekli session_state değişkenlerini başlatır."""
    if "kategoriler" not in st.session_state:
        st.session_state.YS_secilen_kategori = "General"  # Varsayılan kategori

    if "etiketler" not in st.session_state:
        st.session_state.YS_etiketler = []



def YS_kategori_guncelle(kategori: str):
    if kategori:
        st.session_state.YS_secilen_kategori = kategori



