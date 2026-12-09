import streamlit as st

# SAYFA GENEL YAPISI
# ===================================================================================
st.set_page_config(
    page_title="SINAV SİSTEMİ",
    page_icon="🎤",
    layout="wide"
)

# NAVİGASYON
# ===================================================================================
pages = {

    "MAIN": [
        st.Page("v1/main.py", title="Main", icon="🏠", default=True),
        # st.Page("", title="try", icon="🧪"),
    ],

    "EDİTÖRLER": [
        st.Page("v1/sayfalar/dla_editor.py", title="Dla Editörü", icon="📚"),
        st.Page("v1/sayfalar/soru_yeni.py", title="Yeni Soru Editörü", icon="📝"),
    ],

    "DLA SINAVLARI": [
        # st.Page("ingilizce/general.py", title="General Test", icon="🎤"),
    ],

}


# NAVİGASYONU ÇALIŞTIR
# ===================================================================================
pg = st.navigation(pages, position="top")
pg.run()
# ===================================================================================
