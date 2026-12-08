import streamlit as st
import global_kaynaklar.fonksiyonlar.sifre_kontrol as psw

psw.run


# SAYFA GENEL YAPISI
# ===================================================================================
st.set_page_config(
    page_title="SINAV SİSTEMİ",
    page_icon="🎤",
    layout="wide"
)


# NAVIGASYON
# ===================================================================================
pages = {

    "MAIN": [
        st.Page("v1/main.py", title="Main", icon="🏠"),
        #st.Page("", title="try", icon="🧪"),

    ],
    "DLA SINAVLARI": [
        # st.Page("ingilizce/general.py", title="General Test", icon="🎤"),
    ],
    "DLA EDİTÖRLERİ": [
        st.Page("v1/sayfalar/dla_editor.py", title="Kategori Editörü", icon="📚"),
        # st.Page("pages/dla_2_sorular/dla_soru_editor.py", title="Soru Editörü", icon="📝"),
    ],
}

pg = st.navigation(pages, position="top")
pg.run()
# ===================================================================================