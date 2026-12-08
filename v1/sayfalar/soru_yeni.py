

# KUTUPHANELER
import streamlit as st

st.markdown("""

    <style>
    . [class*="white_bg_"] {background-color: #ffffff;}
    . [class*="orange_bg_"] {background-color: #DB300F;}
    . [class*="black_bg_"] {background-color: #000000;}
    </style>

""", unsafe_allow_html=True)


# SAYFALAR
import v1.vt_yonetimi as c_vty

# BAŞLIK --- ALT BAŞLIK BELİRLE
# ============================================================================================
st.header("YENİ SORU EDİTÖRÜ 🤠")
st.subheader(f"Yeni Soru Ekle ❓",divider="yellow")

# DIŞ CONTAINER OLUSTUR
# ============================================================================================
with st.container(border=True,vertical_alignment="center",height="stretch", key="orange_bg_1"):

    # Ana kategori seçimi
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch", key="black_bg_1"):
        # DEĞİŞKENLER
        Ana_kategoriler: list = c_vty.dla_ana_kategoriler()

        # Ana kategori seçimi
        st.radio(
            "Ana Kategori",
            options=Ana_kategoriler,
            horizontal=True,
            key="Yeni_Soru_Ana_Kategori_Radio",
        )

