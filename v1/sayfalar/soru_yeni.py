# KUTUPHANELER
import streamlit as st


# Session States
# State'leri sayfa başında mutlaka başlat
import v1.session_states as ss
ss.init_states_ys()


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
    # Session Name: YS_secilen_kategori
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):

        # DEĞİŞKENLER
        Ana_kategoriler: list = c_vty.dla_ana_kategoriler()

        # Ana kategori seçimi
        st.radio(
            "Ana Kategori",
            options=Ana_kategoriler,
            horizontal=True,
            key="YS_secilen_kategori",
        )

    # Soru metni ve notlar için geniş bir alan
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):
        if st.session_state.YS_secilen_kategori == "PictureDescription":
            st.session_state.YS_yeni_Soru_metin = "Describe The Picture"
        else:
            st.text_area(
                "Soru Metni",
                placeholder="Her satıra ayrı bir soru yazabilirsiniz.",
                height=100,
                key="YS_yeni_Soru_metin",
                )
