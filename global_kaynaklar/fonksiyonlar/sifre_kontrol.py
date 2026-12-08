import streamlit as st
def sifre_kontrol():
    if "giris_yapildi" not in st.session_state:
        st.session_state["giris_yapildi"] = False

    if not st.session_state["giris_yapildi"]:
        sifre = st.text_input("Lütfen giriş şifresini yazın:", type="password")
        if st.button("Giriş Yap"):
            # Şifreyi doğrudan koda değil, secrets kısmından çekiyoruz
            if sifre == st.secrets["uygulama_sifresi"]:
                st.session_state["giris_yapildi"] = True
                st.rerun()
            else:
                st.error("Hatalı şifre!")
        return False
    return True

# Eğer şifre doğru değilse uygulamanın geri kalanını çalıştırma
if not sifre_kontrol():
    st.stop()