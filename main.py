# 1. Adayın temel bilgileri

ad = "İpek"
soyad = "Yüksel"
yas = 20
universite = "İstinye Üniversitesi"
bolum = "Bilgisayar Mühendisliği"
not_ortalamasi = 2.45

print(ad)
print(soyad)
print(yas)
print(universite)
print(bolum)
print(not_ortalamasi)


# 2. Tam isim oluştur

tam_isim = ad + " " + soyad
buyuk_harf = tam_isim.upper()
kucuk_harf = tam_isim.lower()
bas_harf_buyuk = tam_isim.title()

print(tam_isim)
print(buyuk_harf)
print(kucuk_harf)
print(bas_harf_buyuk)


# 3. Kullanıcı adı üret

dogum_yili = 2006

kullanici_adi = ad.lower() + "." + soyad.lower() + str(dogum_yili)

print(kullanici_adi)

# 4. Başvuru kodu oluştur

ad_kismi = ad[:2]
soyad_kismi = soyad[-3:]
universite_kismi = universite[:3]

basvuru_kodu = (ad_kismi + soyad_kismi + universite_kismi).upper()

print(basvuru_kodu)

# 5. E-posta adresini analiz et

eposta = "ipekyuksel68@icloud.com"

kullanici = eposta.split("@")[0]
domain = eposta.split("@")[1].split(".")[0]
uzanti = eposta.split(".")[-1]

print("Kullanıcı:", kullanici)
print("Domain:", domain)
print("Uzantı:", uzanti)

# 6. Telefon numarasını temizle

telefon = "(0549) 668-08-18"

temiz_telefon = telefon.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")

print("Orijinal Telefon:", telefon)
print("Temiz Telefon:", temiz_telefon)

# 7. Bildiği teknolojileri listele

teknolojiler = ["Python", "HTML", "CSS", "SQL", "Git", "Java"]

print("İlk liste:", teknolojiler)

# Bir teknoloji ekle
teknolojiler.append("JavaScript")
print("Teknoloji eklendi:", teknolojiler)

# Bir teknolojiyi kaldır
teknolojiler.remove("Git")
print("Git kaldırıldı:", teknolojiler)

# Listenin sonuna yeni teknoloji ekle
teknolojiler.append("C++")
print("C++ eklendi:", teknolojiler)

# Belirli bir indeksteki teknolojiyi değiştir
teknolojiler[1] = "React"
print("2. teknoloji değiştirildi:", teknolojiler)

# Listenin eleman sayısını bul
print("Eleman sayısı:", len(teknolojiler))

# 8. Teknolojileri seviyelerine göre ayır

baslangic = ["HTML", "CSS", "Git"]

orta = ["SQL", "C++"]

ileri = ["Python"]

print("Başlangıç Seviyesi:", baslangic)
print("Orta Seviye:", orta)
print("İleri Seviye:", ileri)

# 9. Proje listesi oluştur

projeler = [
    "Alerji Uygulaması",
    "Stok Takip Sistemi",
    "Akıllı Hata Takip Sistemi",
    "CV Analiz Sistemi",
    "Not Takip Sistemi"
]

print("Projeler:", projeler)

# İlk 3 projeyi al
ilk_uc_proje = projeler[:3]

# Son 2 projeyi al
son_iki_proje = projeler[-2:]

print("İlk 3 Proje:", ilk_uc_proje)
print("Son 2 Proje:", son_iki_proje)

# 10. Son projeyi bul

# Son projeyi bul
son_proje = projeler[-1]

# Sondan ikinci projeyi bul
sondan_ikinci_proje = projeler[-2]

print("Son Proje:", son_proje)
print("Sondan İkinci Proje:", sondan_ikinci_proje)

# 11. Tekrar eden teknolojileri kaldır

teknolojiler = [
    "Python",
    "SQL",
    "Python",
    "Git",
    "HTML",
    "SQL",
    "Python",
    "Git"
]

print("Orijinal Liste:", teknolojiler)

# Tekrar edenleri kaldır
teknoloji_kumesi = set(teknolojiler)

print("Tekrar Etmeyen Teknolojiler:", teknoloji_kumesi)


# 12. Zorunlu teknolojileri set olarak oluştur

bootcamp = {"Python", "Git", "SQL"}

aday = {"Python", "Git", "HTML"}

# Ortak olanlar
ortak = bootcamp & aday

# Eksik olanlar
eksik = bootcamp - aday

# Fazladan bildikleri
fazladan = aday - bootcamp

print("Bootcamp Teknolojileri:", bootcamp)
print("Adayın Bildikleri:", aday)
print("Ortak Olanlar:", ortak)
print("Eksik Olanlar:", eksik)
print("Fazladan Bildikleri:", fazladan)

# 13. Yabancı dilleri dictionary ile tut

diller = {
    "İngilizce": "B2",
    "Almanca": "A2",
    "İspanyolca": "A1"
}

print("Diller:", diller)

# İngilizce seviyesini bul
print("İngilizce Seviyesi:", diller["İngilizce"])

# Yeni dil ekle
diller["Fransızca"] = "A1"

# Bir dilin seviyesini değiştir
diller["Almanca"] = "B1"

# Dictionary'nin kaç elemanı olduğunu bul
print("Toplam Dil Sayısı:", len(diller))

# Güncel sözlüğü yazdır
print("Güncel Diller:", diller)

# 14. Adayın kişisel profilini dictionary yap

aday = {
    "isim": "İpek",
    "soyisim": "Yüksel",
    "yaş": 20,
    "üniversite": "İstinye Üniversitesi",
    "bölüm": "Bilgisayar Mühendisliği",
    "ortalama": 2.45,
    "email": "ipekyuksel68@icloud.com",
    "telefon": "0549 668 08 18",

    # 15. Teknolojiler ve projeler alanını ekle
    "teknolojiler": [
        "Python",
        "SQL",
        "Python",
        "Git",
        "HTML",
        "SQL",
        "Python",
        "Git"
    ],
    "projeler": [
        "Alerji Uygulaması",
        "Stok Takip Sistemi",
        "Akıllı Hata Takip Sistemi",
        "CV Analiz Sistemi",
        "Not Takip Sistemi"
    ]
}

print(aday)
# 16. İletişim bilgilerini Tuple yap

iletisim = (
    "ipekyuksel68@icloud.com",
    "0549 668 08 18",
    "İstanbul"
)

print("İletişim Bilgileri:", iletisim)

# İlk elemana eriş
print("İlk Eleman:", iletisim[0])

# Son elemana eriş
print("Son Eleman:", iletisim[-1])

# Tuple uzunluğunu bul
print("Tuple Uzunluğu:", len(iletisim))

# Tuple içindeki bir değeri değiştirmeye çalış
# iletisim[1] = "0555 111 22 33"
# Listelerde elemanlar değiştirilebilir. Ancak tuple'lar değiştirilemez (immutable) olduğu için
# içindeki bir değeri sonradan değiştiremeyiz. Bu yüzden TypeError hatası alırız.

# 17. İsim üzerinde detaylı string analizi

isim = "İpek Yüksel"

print("Toplam karakter sayısı:", len(isim))
print("İlk karakter:", isim[0])
print("Son karakter:", isim[-1])
print("İlk 5 karakter:", isim[:5])
print("Son 5 karakter:", isim[-5:])
print("Tersten yazılmış hali:", isim[::-1])

# 18. CV başlığını parçala

cv = "Python Developer | Data Analysis | SQL | Git | Junior Developer"

parcalar = cv.split("|")

parcalar[0] = parcalar[0].strip()
parcalar[1] = parcalar[1].strip()
parcalar[2] = parcalar[2].strip()
parcalar[3] = parcalar[3].strip()
parcalar[4] = parcalar[4].strip()

print(parcalar)

# 19. Başvuru etiketleri oluştur

aday = {"Python", "Backend", "Junior", "Student", "SQL", "Git", "Remote"}

sirket = {"Python", "SQL", "Backend", "Docker", "English"}

print("Aday etiketleri:", aday)
print("Şirket etiketleri:", sirket)

print("Eşleşen etiketler:", aday & sirket)
print("Adayda eksik etiketler:", sirket - aday)
print("Adayın ekstra etiketleri:", aday - sirket)

# 20. Puan bilgilerini tuple içinde tut

puanlar = (85, 72, 91)

print("Puanlar:", puanlar)
print("Toplam:", sum(puanlar))
print("Ortalama:", sum(puanlar) / len(puanlar))
print("En yüksek puan:", max(puanlar))
print("En düşük puan:", min(puanlar))

# 21. Profil özeti oluştur

isim = "İpek Yüksel"
yas = 20
bolum = "Bilgisayar Mühendisliği"
teknoloji_sayisi = 6
proje_sayisi = 5
basvuru_kodu = "IPEK001"

profil = isim + ", " + str(yas) + " yaşında bir " + bolum + " öğrencisidir.\n"
profil += str(teknoloji_sayisi) + " teknoloji bilmektedir.\n"
profil += str(proje_sayisi) + " adet projesi bulunmaktadır.\n"
profil += "Başvuru kodu: " + basvuru_kodu

print(profil)

# 22. İç İçe Veri Yapıları

profil = {
    "aday": {
        "ad": "İpek",
        "soyad": "Yüksel",
        "yas": 20,
        "bolum": "Bilgisayar Mühendisliği"
    },

    "iletisim": (
        "ipekyuksel68@icloud.com",
        "05496680818"
    ),

    "teknolojiler": [
        "Python",
        "SQL",
        "Python",
        "Git",
        "HTML",
        "SQL",
        "Python",
        "Git"
    ],

    "projeler": [
        "Alerji Uygulaması",
        "Stok Takip Sistemi",
        "Akıllı Hata Takip Sistemi",
        "CV Analiz Sistemi",
        "Not Takip Sistemi"
    ],

    "diller": {
        "İngilizce": "Orta",
        "Fransızca": "Başlangıç",
        "Almanca": "Başlangıç"
    },

    "sinav_puanlari": (
        85,
        90,
        78
    ),

    "etiketler": {
        "ogrenci",
        "python",
        "bilgisayar"
    },

    "basvuru_kodu": "IPEK001"
}

print(profil)

# 23. Final Görevleri

print("========== ADAY PROFİLİ ==========")

print("Ad Soyad:", profil["aday"]["ad"], profil["aday"]["soyad"])
print("Üniversite:", "İstinye Üniversitesi")
print("Bölüm:", profil["aday"]["bolum"])
print("Yaş:", profil["aday"]["yas"])

print("\n========== TEKNİK PROFİL ==========")

print("Teknoloji Sayısı:", len(profil["teknolojiler"]))
print("İlk Teknoloji:", profil["teknolojiler"][0])
print("Son Teknoloji:", profil["teknolojiler"][-1])
print("Proje Sayısı:", len(profil["projeler"]))
print("Son Proje:", profil["projeler"][-1])

print("\n========== BOOTCAMP ANALİZİ ==========")

zorunlu_teknolojiler = {"Python", "SQL", "Git", "HTML"}

adayin_bildikleri = set(profil["teknolojiler"])

print("Zorunlu Teknolojiler:", zorunlu_teknolojiler)
print("Adayın Bildikleri:", adayin_bildikleri)
print("Ortak Teknolojiler:", zorunlu_teknolojiler & adayin_bildikleri)
print("Eksik Teknolojiler:", zorunlu_teknolojiler - adayin_bildikleri)

print("\n========== DİL ==========")

print("İngilizce:", profil["diller"]["İngilizce"])
print("Fransızca:", profil["diller"]["Fransızca"])
print("Almanca:", profil["diller"]["Almanca"])

print("\n========== SINAV ==========")

print("Python:", profil["sinav_puanlari"][0])
print("SQL:", profil["sinav_puanlari"][1])
print("Git:", profil["sinav_puanlari"][2])
print("Ortalama:", sum(profil["sinav_puanlari"]) / len(profil["sinav_puanlari"]))

print("\n========== BAŞVURU ==========")

print("Başvuru Kodu:", profil["basvuru_kodu"])
print("Kullanıcı Adı:", profil["aday"]["ad"].lower() + profil["aday"]["soyad"].lower())

















