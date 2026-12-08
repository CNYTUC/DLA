# KUTUPHANELER
import streamlit as st
import pandas as pd

# SAYFALAR
import v1.vt_yonetimi as c_vty
import global_kaynaklar.fonksiyonlar.txt as c_txt
import global_kaynaklar.fonksiyonlar.zaman as c_zaman

# BAŞLIK
# ============================================================================================
st.header("YENİ SORU EDİTÖRÜ 🤠")

# ALT BAŞLIK BELİRLE
# ============================================================================================
st.subheader(f"Yeni Soru Ekle ❓",divider="yellow")

# DIŞ CONTAINER OLUSTUR
# ============================================================================================
with st.container(border=True,vertical_alignment="center",height="stretch"):

    # Ana kategori seçimi
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):
        # DEĞİŞKENLER
        Ana_kategoriler: list = c_vty.dla_ana_kategoriler()

        # Ana kategori seçimi
        st.radio(
            "Ana Kategori",
            options=Ana_kategoriler,
            horizontal=True,
            key="Yeni_Soru_Ana_Kategori_Radio",
        )