import streamlit as st
def init_states_ys():
    session_ys_kategori()
    session_ys_yeni_Soru_metin()
    session_ys_yeni_Soru_Etiketler()
    session_ys_yeni_Soru_Resim_Yolu_Input()
    session_ys_yeni_Soru_Notlar_TextArea()

def session_ys_kategori():
    if "YS_secilen_kategori" not in st.session_state:
        st.session_state.YS_secilen_kategori = "General"  # Varsayılan kategori

def session_ys_yeni_Soru_metin():
    if "YS_yeni_Soru_metin" not in st.session_state:
        st.session_state.YS_yeni_Soru_metin = ""  # Varsayılan metin

def session_ys_yeni_Soru_Etiketler():
    if "YS_yeni_Soru_Etiketler" not in st.session_state:
        st.session_state.YS_yeni_Soru_Etiketler = []  # Varsayılan etiketler

def session_ys_yeni_Soru_Resim_Yolu_Input():
    if "YS_yeni_Soru_Resim_Yolu" not in st.session_state:
        st.session_state.YS_yeni_Soru_Resim_Yolu = ""  # Varsayılan resim yolu

def session_ys_yeni_Soru_Notlar_TextArea():
    if "YS_yeni_Soru_Notlar" not in st.session_state:
        st.session_state.YS_yeni_Soru_Notlar = ""  # Varsayılan notlar



def YS_kategori_guncelle(kategori: str):
    if kategori:
        st.session_state.YS_secilen_kategori = kategori



