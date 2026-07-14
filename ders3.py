# import random

# r = random.randint(1, 10)
# print(r)

import pandas as pd

print(pd.__version__)

seri = pd.Series([1, 2, 4, 6])
print(seri)

puanlarVeIsimler = pd.Series([50, 60], index=["Ayşe", "Fatma"])
print(puanlarVeIsimler)

dictc = {
    "Ayşe": 60,
    "Fatma": 70,
    "Kemal": 65
}
puanlar2 = pd.Series(dictc)
print(puanlar2)

print(puanlar2["Kemal"])
print(puanlar2.get("Kemal2", None))

ortalama = puanlar2.mean()
print(ortalama)

print(puanlar2.max(), " - ", puanlar2.min())

puan60Ustu = puanlar2[puanlar2>60]
print(puan60Ustu)

dersNotlari = {"Türkçe": 65, "Matematik": 75, 
               "Tarih": 60, " Fizik":70}

notlarSr = pd.Series(dersNotlari)
print("70 altındaki derslerim: \n", notlarSr[notlarSr < 70])

# DATAFRAME
veri = {
    "isimler": ["Hasan", "Hilal", "Mete", "Barış",
                "Selay", "Büşra", "Kardelen", "Elif",
                "Irmak", "Özkan"],
    "fizikNotlar": [None, 60, 70, 80, 60, 50, 70, 60, 68, 59],
    "kimyaNotlar": [55, 67, 77, 88, 62, 52, 74, 60, 68, 59]
}

notlarDF = pd.DataFrame(veri)

print(notlarDF)

print(notlarDF.head(3))
print(notlarDF.tail(3))

print(notlarDF.shape)
print(notlarDF.columns)
print(notlarDF.info())

print(notlarDF.describe())

print(notlarDF[notlarDF["fizikNotlar"] > 80])

notlarDF["ortalamaNot"] = (notlarDF["fizikNotlar"] + 
notlarDF["kimyaNotlar"]) / 2

print(notlarDF)

# CSV işlemleri
print("\n CSV DOSYASI \n")

ogrenciNotlariCSV = pd.read_csv("ogrenci_notlari.csv", 
                                encoding="windows-1254")
print(ogrenciNotlariCSV)

print(ogrenciNotlariCSV.info())

print(ogrenciNotlariCSV.describe())

ogrenciNotlariCSV["notOrtalamasi"] = ogrenciNotlariCSV[["matematik", "fizik", "kimya"]].mean(axis=1)

print(ogrenciNotlariCSV)
ogrenciNotlariCSV["durum"] = ogrenciNotlariCSV["notOrtalamasi"].apply(lambda x: "Geçti" if x > 70 else "Kaldı")

print(ogrenciNotlariCSV)

print(ogrenciNotlariCSV.loc[ogrenciNotlariCSV["notOrtalamasi"].idxmax(), "isim"])

print(ogrenciNotlariCSV["matematik"].mean())

print(ogrenciNotlariCSV.sort_values("notOrtalamasi", ascending=False))

print(ogrenciNotlariCSV["durum"].value_counts())

ogrenciNotlariCSV.to_csv("ogrenci_notlari_v2.csv", index=False)

tuikCSV = pd.read_csv("Eğitim düzeylerine göre öğrenci başına eğitim harcaması (TR,DF_EGITIM_HARCAMA_EGITIM_DUZEY_OGRENCI_BASI,1.0).csv", encoding="windows-1254")

print(tuikCSV)

print(tuikCSV.info())