import streamlit as st
import hmac

def sifre_kontrol():
    if st.session_state.get("giris_yapildi", False):
        return True

    st.title("🔒 Uygulama Girişi")

    with st.form("giris_formu", clear_on_submit=True):
        sifre = st.text_input("Lütfen şifrenizi giriniz:", type="password")
        giris = st.form_submit_button("Giriş Yap")

    if giris:
        if hmac.compare_digest(
            sifre.encode("utf-8"),
            st.secrets["uygulama_sifresi"].encode("utf-8")
        ):
            st.session_state["giris_yapildi"] = True
            st.rerun()
        else:
            st.error("Hatalı şifre!")

    return False


if not sifre_kontrol():
    st.stop()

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