import random

random.seed(42)

# 3 kişilik sentetik öğrenci veri seti
ogrenciler = [
    {"ad": "Ayşe Yılmaz", "no": "264410011", "yas": 19, "sehir": "Rize",     "gno": 3.42},
    {"ad": "Mehmet Kaya", "no": "264410012", "yas": 20, "sehir": "İstanbul", "gno": 2.85},
    {"ad": "Deniz Koç",   "no": "264410013", "yas": 18, "sehir": "Trabzon",  "gno": 3.30},
]

bolgeler = {"Rize": "Karadeniz", "Trabzon": "Karadeniz", "İstanbul": "Marmara"}

# Yöntem 1: Kısmi Maskeleme 
def kismi_maskele(o):
    ad = " ".join(p[0] + "*" * (len(p) - 1) for p in o["ad"].split())
    no = o["no"][:3] + "*" * (len(o["no"]) - 3)
    return {"ad": ad, "no": no, "yas": o["yas"], "sehir": o["sehir"], "gno": o["gno"]}

# Yöntem 2: Genelleştirme 
def genellestir(o):
    yas = "18-20" if o["yas"] <= 20 else "21-23"
    gno = "3.00-3.49" if o["gno"] >= 3.0 else "2.50-2.99"
    return {"ad": "GİZLİ", "no": "GİZLİ", "yas": yas, "sehir": bolgeler[o["sehir"]], "gno": gno}

# Yöntem 3: Takma Adlandırma ve Gürültü Ekleme
def takma_ad_gurultu(o, i):
    gno = round(o["gno"] + random.uniform(-0.12, 0.12), 2)
    return {"ad": f"OGR_{i+1:03d}", "no": f"ID_{i+1:03d}", "yas": o["yas"] + 1, "sehir": o["sehir"], "gno": gno}

# Sonuçları yazdır
for i, o in enumerate(ogrenciler):
    print(f"\n[{i+1}. Öğrenci]")
    print("Ham Veri      :", o)
    print("1. Kısmi      :", kismi_maskele(o))
    print("2. Genelleştir:", genellestir(o))
    print("3. Takma+Gür. :", takma_ad_gurultu(o, i))