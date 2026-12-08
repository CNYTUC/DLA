# KUTUPHANELER
import streamlit as st

# BAŞLIK
# ============================================================================================
st.header("D.L.A. Editörü 🤠")


# SAYFA YAPISI OLUSTUR
# ============================================================================================
Yeni_Soru, Mevcut_Soru, Etiketler = st.tabs(["❓ Yeni Soru", "📖 Mevcut Sorular", "🔖 Etiket Yöneticisi"])

# YENİ SORU EKLEME
# ============================================================================================
with Yeni_Soru:

    # ALT BAŞLIK BELİRLE
    # ============================================================================================
    st.subheader(f"Yeni Soru Ekle ❓",divider="yellow")

# MEVCUT SORU DUZENLEME
# ============================================================================================
with Mevcut_Soru:
    # ALT BAŞLIK BELİRLE
    # ============================================================================================
    st.subheader(f"Soruları Düzenle ❓", divider="yellow")

# ETIKET EKLEME
# ============================================================================================
with Etiketler:
    # ALT BAŞLIK BELİRLE
    # ============================================================================================
    st.subheader(f"Etiketleri Düzenle ❓", divider="yellow")