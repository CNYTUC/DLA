import streamlit as st
import Eski.UTILS.text_utils as c_txt
import Eski.UTILS.time_utils as c_time

st.title("🏠 Main")

MetinA = "Kişisel Sınav Sistemine Hoş Geldiniz."
MetinB = "Bu sistem üzerinden DLA ve REC sistemine hazırlanabilirsiniz."

c_time.wait(1)
c_txt.slow_print(MetinA,False,0.1)
c_time.wait(1)
c_txt.slow_print(MetinB,False,0.1)
