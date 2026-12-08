# KUTUPHANELER
import streamlit as st


# Session States
# State'leri sayfa başında mutlaka başlat
from v1.session_states import init_states, kategori_guncelle
init_states()


# SAYFALAR
import v1.vt_yonetimi as c_vty



# BAŞLIK --- ALT BAŞLIK BELİRLE
# ============================================================================================
st.header("YENİ SORU EDİTÖRÜ 🤠")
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

