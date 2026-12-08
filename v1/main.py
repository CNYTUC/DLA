import streamlit as st
import global_kaynaklar.fonksiyonlar.zaman as c_zaman
import global_kaynaklar.fonksiyonlar.txt as c_txt

st.title("🏠 Main")

MetinA = "Kişisel Sınav Sistemine Hoş Geldiniz."
MetinB = "Bu sistem üzerinden DLA sınavına hazırlanabilirsiniz."

c_zaman.wait(1)
c_txt.slow_print(MetinA,False,0.1)
c_zaman.wait(1)
c_txt.slow_print(MetinB,False,0.1)