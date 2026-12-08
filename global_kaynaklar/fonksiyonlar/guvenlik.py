#app.py dosyasıyla bağlantılı.

import streamlit as st
import hmac

def sifre_kontrol():
    if st.session_state.get("giris_yapildi", False):
        st.success("Zaten giriş yaptınız.")
        return True

    st.title("🔒 Kullanıcı Girişi")

    with st.form("giris_formu", clear_on_submit=True):
        sifre = st.text_input("Şifre", type="password")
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


def giris_zorunlu():
    if not sifre_kontrol():
        st.stop()


def cikis_yap():
    st.session_state["giris_yapildi"] = False
    st.rerun()


def giris_yapildi_mi():
    return st.session_state.get("giris_yapildi", False)