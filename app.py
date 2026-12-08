
import streamlit as st
import global_kaynaklar.fonksiyonlar.guvenlik as guvenlik


# SAYFA GENEL YAPISI
# ===================================================================================
st.set_page_config(
    page_title="SINAV SİSTEMİ",
    page_icon="🎤",
    layout="wide"
)


# KULLANICI GİRİŞ VE ÇIKIŞ SAYFALARI
# ===================================================================================
login = st.Page(
    guvenlik.giris_zorunlu,
    title="Login",
    icon=":material/login:"
)

logout = st.Page(
    guvenlik.cikis_yap,
    title="Logout",
    icon=":material/logout:"
)


# NAVİGASYON
# ===================================================================================
if guvenlik.giris_yapildi_mi():

    pages = {

        "MAIN": [
            st.Page("v1/main.py", title="Main", icon="🏠", default=True),
            # st.Page("", title="try", icon="🧪"),
        ],

        "DLA EDİTÖRLERİ": [
            st.Page("v1/sayfalar/dla_editor.py", title="Dla Editörü", icon="📚"),
            # st.Page("pages/dla_2_sorular/dla_soru_editor.py", title="Soru Editörü", icon="📝"),
        ],

        "DLA SINAVLARI": [
            # st.Page("ingilizce/general.py", title="General Test", icon="🎤"),
        ],

        "USER": [
            logout,
        ],
    }

else:

    pages = {

        "USER": [
            login,
        ],
    }


# NAVİGASYONU ÇALIŞTIR
# ===================================================================================
pg = st.navigation(pages, position="top")
pg.run()

# ===================================================================================
