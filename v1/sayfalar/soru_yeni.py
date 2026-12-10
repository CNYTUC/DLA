# KUTUPHANELER
import streamlit as st
import pandas as pd

# Session States
# State'leri sayfa başında mutlaka başlat
import v1.session_states as ss
ss.init_states_ys()

# SAYFALAR
import v1.vt_yonetimi as c_vty
import global_kaynaklar.fonksiyonlar.txt as c_txt

# BAŞLIK --- ALT BAŞLIK BELİRLE
# ============================================================================================
st.header("YENİ SORU EDİTÖRÜ 🤠")
st.subheader(f"Yeni Soru Ekle ❓",divider="yellow")

# DIŞ CONTAINER OLUSTUR
# ============================================================================================
with (st.container(border=True,vertical_alignment="center",height="stretch")):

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
            key="YS_kategori",
        )

    # Soru metni ve notlar için geniş bir alan
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):
        if st.session_state.YS_kategori == "PictureDescription":
            st.session_state.YS_metin = "Describe The Picture"
            st.text("Soru Metni: " + st.session_state.YS_metin)
        else:
            st.text_area(
                "Soru Metni",
                placeholder="Her satıra ayrı bir soru yazabilirsiniz.",
                height=100,
                key="YS_metin", #st.session_state.YS_metin
                )

    # Etiketler girişi
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):
        if st.session_state.YS_kategori == "PictureDescription":
            st.session_state.YS_Etiketler = []
            st.markdown(
                ":orange-badge[⚠️ 'PictureDescription' kategorisinde etiket girişi yoktur.]"
            )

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
                key="YS_Etiketler",
            )

            if st.session_state.YS_Etiketler:
                st.success(c_txt.tr_to_en_lower(" ".join(st.session_state.YS_Etiketler)))


    # Resim yolu girişi (yalnızca PictureDescription için)
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):

        if not st.session_state.YS_kategori == "PictureDescription":
            st.session_state.YS_Resim_Yolu = ""

            st.markdown(
                ":orange-badge[⚠️ 'PictureDescription' kategorisi dışında resim girişi yoktur.]"
            )

            #st.text("'PictureDescription' kategorisi dışında resim yolu girişi yoktur.")
        else:
            st.text_input(
                "Resim Yolu",
                placeholder="Örnek: /images/question1.png",
                key="YS_Resim_Yolu",
            )


    # Notlar alanı
    # ============================================================================================
    with st.container(border=True, vertical_alignment="center", height="stretch"):

        st.text_area(
            "Notlar (Opsiyonel)",
            placeholder="Örnek: Bu DLA sorusu tercihleri ölçmek için kullanılır.",
            key="YS_Notlar",
        )

    # Kaydet butonu ve doğrulama
    # ============================================================================================
    if st.button("Kaydet", key="YSK_kaydet_buton"):

        # SINAMALAR
        # Soru metni yoksa
        if not st.session_state.YS_metin:
            Mesaj: str = f"Soru metni yazmalısınız."
            st.warning(Mesaj, icon="⚠️")
            st.stop()

        # Etiketler yoksa
        if not st.session_state.YS_Etiketler:
            Mesaj: str = f"En az bir etiket seçmelisiniz."
            st.warning(Mesaj, icon="⚠️")
            st.stop()

        # Resim yolu boşsa
        if st.session_state.YS_kategori == "PictureDescription" and not st.session_state.YS_Resim_Yolu.split():
            Mesaj: STR = f"{st.session_state.YS_kategori} kategorisinde resim yolu boş bırakılamaz."

            st.warning(Mesaj, icon="⚠️")
            st.stop()

        # Eski Sorularda Sınaması İçin gerekli
        # 1. Mevcut soruları bir kez çek ve hız için bir "set" (küme) yapısına dönüştür
        VeriTabaniSorular_doldur()
        mevcut_sorular_seti = set(st.session_state.VT_Sorular_df["Soru"].dropna().unique())
        df_sorular = st.session_state.VT_Sorular_df

        # KAYIT
        # ============================================================================================
        # Yeni Soruların Metinleri
        # ===========================================
        for soru in st.session_state.YS_metin.splitlines():

            # Soruyu formatla
            Aktifsoru = ilk_harf_buyuk(tr_to_en_lower(soru.strip()))

            # Soru boşsa
            if Aktifsoru == "": continue

            # Eğer soru mevcut sorularda yoksa;

            if Aktifsoru not in mevcut_sorular_seti:

                ekle_kategori = st.session_state.YS_kategori
                ekle_soru = Aktifsoru
                ekle_notlar = st.session_state.YS_Notlar
                ekle_resim_yolu = st.session_state.YS_Resim_Yolu
                ekle_son_cevap = ""
                ekle_onerilen_cevap = ""

                yeni_soru = dla_soru_ekle(
                    ekle_kategori,
                    ekle_soru,
                    ekle_notlar,
                    ekle_resim_yolu,
                    ekle_son_cevap,
                    ekle_onerilen_cevap
                )



