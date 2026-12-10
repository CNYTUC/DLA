import streamlit as st

def init_states_ys():
    #YS_kategori
    if "YS_kategori" not in st.session_state:
        st.session_state.YS_kategori = "General"  # Varsayılan kategori
    #YS_metin
    if "YS_metin" not in st.session_state:
        st.session_state.YS_metin = ""  # Varsayılan metin
    #YS_Etiketler
    if "YS_Etiketler" not in st.session_state:
        st.session_state.YS_Etiketler = []  # Varsayılan etiketler
    #YS_Resim_Yolu
    if "YS_Resim_Yolu" not in st.session_state:
        st.session_state.YS_Resim_Yolu = ""  # Varsayılan resim yolu

    if "YS_yeni_Soru_Notlar" not in st.session_state:
        st.session_state.YS_yeni_Soru_Notlar = ""  # Varsayılan notlar



def YS_kategori_guncelle(kategori: str):
    if kategori:
        st.session_state.YS_kategori = kategori



