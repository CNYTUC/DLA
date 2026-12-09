# KUTUPHANELER
import streamlit as st


# Session States
# State'leri sayfa başında mutlaka başlat
import v1.session_states as ss
ss.init_states_ys()


# SAYFALAR
import v1.vt_yonetimi as c_vty



# BAŞLIK --- ALT BAŞLIK BELİRLE
# ============================================================================================
st.header("YENİ SORU EDİTÖRÜ 🤠")
st.subheader(f"Yeni Soru Ekle ❓",divider="yellow")

# DIŞ CONTAINER OLUSTUR
# ============================================================================================
with st.container(border=True,vertical_alignment="center",height="stretch"):

    # Ana kategori seçimi
    # Session Name: YS_secilen_kategori
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):

        # DEĞİŞKENLER
        Ana_kategoriler: list = c_vty.dla_ana_kategoriler()

        # Ana kategori seçimi
        st.radio(
            "Ana Kategori",
            options=Ana_kategoriler,
            horizontal=True,
            key="YS_secilen_kategori",
        )

    # Soru metni ve notlar için geniş bir alan
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):
        if st.session_state.YS_secilen_kategori == "PictureDescription":
            st.session_state.YS_yeni_Soru_metin = "Describe The Picture"
            st.text("Soru Metni: " + st.session_state.YS_yeni_Soru_metin)
        else:
            st.text_area(
                "Soru Metni",
                placeholder="Her satıra ayrı bir soru yazabilirsiniz.",
                height=100,
                key="YS_yeni_Soru_metin", #st.session_state.YS_yeni_Soru_metin
                )

    # Etiketler girişi
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):
        if st.session_state.YS_secilen_kategori == "PictureDescription":
            st.session_state.YS_yeni_Soru_Etiketler = []
            st.text("'PictureDescription' kategorisinde etiket girişi yoktur.")
        else:
            # DEĞİŞKENLER
            # ETİKETLERİ OKU !!! "c_vty = vt_yonetimi.py DOSYASI"
            Vt_Etiketler: pd.DataFrame = c_vty.dla_etiketleri_oku()
            mevcut_etiketler_seti = set(Vt_Etiketler["Etiket"].dropna().unique())

            st.multiselect(
                "Etiketlerinizi seçin",
                options=mevcut_etiketler_seti,
                max_selections=20,
                accept_new_options=True,
                placeholder="Etiketlerinizi seçin !!!",
                key="YS_yeni_Soru_Etiketler",
            )

            # Önerme Yaz
            Yeni_Soru_Etiketler = st.session_state.YS_yeni_Soru_Etiketler

            if Yeni_Soru_Etiketler:
                st.success(c_txt.tr_to_en_lower(" ".join(Yeni_Soru_Etiketler)))


    # Resim yolu girişi (yalnızca PictureDescription için)
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):
        if st.session_state.YS_secilen_kategori == "PictureDescription":
            st.text_input(
                "Resim Yolu",
                placeholder="Örnek: /images/question1.png",
                key="YS_yeni_Soru_Resim_Yolu",
            )
        else:
            st.session_state.YS_yeni_Soru_Resim_Yolu = ""
            st.text("'PictureDescription' kategorisi dışında resim yolu girişi yoktur.")




        # Notlar alanı
        # ============================================================================================

        with st.container(border=True, vertical_alignment="center", height="stretch"):

            st.text_area(
                "Notlar (Opsiyonel)",
                placeholder="Örnek: Bu DLA sorusu tercihleri ölçmek için kullanılır.",
                key="YS_yeni_Soru_Notlar_TextArea",
            )