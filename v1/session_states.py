import streamlit as st

def init_states_ys():
    if "YS_secilen_kategori" not in st.session_state:
        st.session_state.YS_secilen_kategori = "General"  # Varsayılan kategori
    if "YS_yeni_Soru_metin" not in st.session_state:
        st.session_state.YS_yeni_Soru_metin = ""  # Varsayılan metin
    if "YS_yeni_Soru_Etiketler" not in st.session_state:
        st.session_state.YS_yeni_Soru_Etiketler = []  # Varsayılan etiketler
    if "YS_yeni_Soru_Resim_Yolu" not in st.session_state:
        st.session_state.YS_yeni_Soru_Resim_Yolu = ""  # Varsayılan resim yolu
    if "YS_yeni_Soru_Notlar" not in st.session_state:
        st.session_state.YS_yeni_Soru_Notlar = ""  # Varsayılan notlar



def YS_kategori_guncelle(kategori: str):
    if kategori:
        st.session_state.YS_secilen_kategori = kategori



