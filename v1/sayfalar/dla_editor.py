# KUTUPHANELER
import streamlit as st
import pandas as pd

# SAYFALAR
import v1.vt_yonetimi as c_vty
import global_kaynaklar.fonksiyonlar.txt as c_txt
import global_kaynaklar.fonksiyonlar.zaman as c_zaman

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

    # DIŞ CONTAINER OLUSTUR
    # ============================================================================================
    with st.container(border=True,vertical_alignment="center",height="stretch"):

        # Ana kategori seçimi
        # ============================================================================================
        with st.container(border=True, vertical_alignment="center", height="stretch"):
            # DEĞİŞKENLER
            Ana_kategoriler: list = c_vty.dla_ana_kategoriler()

            # Ana kategori seçimi
            st.radio(
                "Ana Kategori",
                options=Ana_kategoriler,
                horizontal=True,
                key="Yeni_Soru_Ana_Kategori_Radio",
            )

        # Soru metni ve notlar için geniş bir alan
        # ============================================================================================
        with st.container(border=True, vertical_alignment="center", height="stretch"):
            if st.session_state.Yeni_Soru_Ana_Kategori_Radio == "PictureDescription":
                st.session_state.Yeni_Soru_Soru_Metni = "Describe The Picture"
            else:
                st.text_area(
                    "Soru Metni",
                        placeholder="Her satıra ayrı bir soru yazabilirsiniz.",
                        height=100,
                        key="Yeni_Soru_Metni",
                        )

        # Etiketler girişi
        # ============================================================================================
        if not st.session_state.Yeni_Soru_Ana_Kategori_Radio == "PictureDescription":

            # DEĞİŞKENLER
            # ETİKETLERİ OKU !!! "c_vty = vt_yonetimi.py DOSYASI"
            Vt_Etiketler: pd.DataFrame = c_vty.dla_etiketleri_oku()

            mevcut_etiketler_seti = set(Vt_Etiketler["Etiket"].dropna().unique())
            with st.container(border=True, vertical_alignment="center", height="stretch"):

                st.multiselect(
                    "Etiketlerinizi seçin",
                    options=mevcut_etiketler_seti,
                    max_selections=20,
                    accept_new_options=True,
                    placeholder="Etiketlerinizi seçin !!!",
                    key="Yeni_Soru_Etiketler_Multiselect",
                )

                # Önerme Yaz
                Yeni_Soru_Etiketler = st.session_state.Yeni_Soru_Etiketler_Multiselect

                if Yeni_Soru_Etiketler:
                    st.success(c_txt.tr_to_en_lower(" ".join(Yeni_Soru_Etiketler)))

        # Resim yolu girişi (yalnızca PictureDescription için)
        # ============================================================================================
        if st.session_state.Yeni_Soru_Ana_Kategori_Radio == "PictureDescription":
            with st.container(border=True, vertical_alignment="center", height="stretch"):
                st.text_input(
                    "Resim Yolu",
                    placeholder="Örnek: /images/question1.png",
                    key="Yeni_Soru_Resim_Yolu_Input",
                )

        # Notlar alanı
        # ============================================================================================

        with st.container(border=True, vertical_alignment="center", height="stretch"):

            st.text_area(
                "Notlar (Opsiyonel)",
                placeholder="Örnek: Bu DLA sorusu tercihleri ölçmek için kullanılır.",
                key="Yeni_Soru_Notlar_TextArea",
            )



# ============================================================================================
# ============================================================================================
# ============================================================================================
# ============================================================================================

# MEVCUT SORU DUZENLEME
# ============================================================================================
with Mevcut_Soru:
    # ALT BAŞLIK BELİRLE
    # ============================================================================================
    st.subheader(f"Soruları Düzenle ", divider="red")

# ============================================================================================
# ============================================================================================
# ============================================================================================
# ============================================================================================

# ETIKET EKLEME
# ============================================================================================
with Etiketler:
    # ALT BAŞLIK BELİRLE
    # ============================================================================================
    st.subheader(f"Etiketleri Düzenle ", divider="rainbow")

# ============================================================================================
# ============================================================================================
# ============================================================================================
# ============================================================================================