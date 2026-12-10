import streamlit as st
import pandas as pd
import glob

from supabase import create_client

SUPABASE_URL = st.secrets["SUPABASE_URL"]
SUPABASE_KEY = st.secrets["SUPABASE_KEY"]
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


# DLA ANA KATEGORİLERİ LİSTESİ
#============================================================================================
def dla_ana_kategoriler():
    return [
        "General",
        "Scenario",
        "PictureDescription"
    ]


# SORU FONKSIYONLARI

#Soruları Getir
def dla_sorulari_getir(ana_kategori=None):

    # Soruguyu başlat
    query = supabase.table("Dla_Sorular").select("id, AnaKategori, Soru, ResimURL, Notlar")

    # 2. Filtreleme (Eğer kategori "All" değilse ve boş değilse filtre ekle)
    if ana_kategori and ana_kategori != "All":
        query = query.eq("AnaKategori", ana_kategori)

    # 3. Sıralama ve Çalıştırma
    response = query.order("id").execute()

    # 4. DataFrame Dönüşümü
    if response.data:
        return pd.DataFrame(response.data)
    else:
        # Kolon listesini virgülle ayrılmış tek string değil, liste olarak veriyoruz
        return pd.DataFrame(columns=["id", "AnaKategori", "Soru", "ResimURL", "Notlar"])

#Soru Ekle
def dla_soru_ekle(ekle_kategori, ekle_soru, ekle_notlar, ekle_resim_yolu,ekle_son_cevap,ekle_onerilen_cevap):
    return (
        supabase
        .table("Dla_Sorular")
        .insert({

            "Kategori": ekle_kategori,
            "Soru": ekle_soru,
            "Notlar": ekle_notlar,
            "ResimYolu": ekle_resim_yolu,
            "SonCevap": ekle_son_cevap,
            "SonOrnekCevap": ekle_onerilen_cevap
        })
        .execute()
    )

# ETİKET FONKSİYONLARI
#############################################################################################

def dla_etiketleri_oku():
    response = (
        supabase
        .table("DlaEtiketler")
        .select("id, Etiket")
        .order("id")
        .execute()
    )

    # response.data bir liste döndürür. Eğer liste doluysa DF yap, boşsa kolonları hazırla.
    if response.data:
        return pd.DataFrame(response.data)
    else:
        return pd.DataFrame(columns=["id", "Etiket"])

