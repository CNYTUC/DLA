

# KUTUPHANELER
import streamlit as st

st.markdown("""
    <style>
    .st-key-renkli_kutu {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
    }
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
with st.container(border=True,vertical_alignment="center",height="stretch", key="renkli_kutu"):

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

