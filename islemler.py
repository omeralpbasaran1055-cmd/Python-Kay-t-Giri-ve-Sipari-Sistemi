
import json
import os
import hashlib
import secrets
import hmac

# ==================================
# KULLANICI VERİLERİ
# ==================================

DOSYA = "kullanicilar.json"


def kullanicilari_yukle():
    if os.path.exists(DOSYA):
        try:
            with open(DOSYA, "r", encoding="utf-8") as dosya:
                return json.load(dosya)
        except json.JSONDecodeError:
            print("Kullanıcı dosyası okunamadı!")
            return {}

    return {}


def kullanicilari_kaydet(kullanicilar):
    with open(DOSYA, "w", encoding="utf-8") as dosya:
        json.dump(kullanicilar, dosya, ensure_ascii=False, indent=4)


def sifre_hashle(sifre, tuz):
    return hashlib.pbkdf2_hmac(
        "sha256",
        sifre.encode("utf-8"),
        tuz.encode("utf-8"),
        200000
    ).hex()


# ==================================
# KAYIT VE GİRİŞ SİSTEMİ
# ==================================

kullanicilar = kullanicilari_yukle()

hesap = input(
    "Kayıt olmak için 'kayıt ol', giriş yapmak için 'giriş yap' yazın: "
).lower().strip()

if hesap == "kayıt ol":

    ad = input("Kullanıcı adı: ").strip()

    if not ad:
        print("Kullanıcı adı boş bırakılamaz!")
        exit()

    if ad in kullanicilar:
        print("Bu kullanıcı adı zaten kayıtlı!")
        exit()

    sifre = input("Şifre: ")

    tuz = secrets.token_hex(16)
    sifre_hash = sifre_hashle(sifre, tuz)

    kullanicilar[ad] = {
        "tuz": tuz,
        "sifre": sifre_hash
    }

    kullanicilari_kaydet(kullanicilar)

    print("Tebrikler! Başarıyla kayıt oldunuz!")

elif hesap == "giriş yap":

    while True:
        ad = input("Kullanıcı adınız: ").strip()
        sifre = input("Şifreniz: ")

        if ad in kullanicilar:
            tuz = kullanicilar[ad]["tuz"]
            kayitli_hash = kullanicilar[ad]["sifre"]

            girilen_hash = sifre_hashle(sifre, tuz)

            if hmac.compare_digest(girilen_hash, kayitli_hash):
                print("Tebrikler! Giriş yaptınız!")
                break

        print("Kullanıcı adınız veya şifreniz hatalı!")

else:
    print("Geçersiz işlem!")
    exit()


# ==================================
# SİPARİŞ SİSTEMİ
# ==================================

siparisler = []

menu = ["Kahve", "Cay", "Tost", "Pasta", "Limonata"]

while True:
    urun = input("Sipariş giriniz (Bitirmek için 'bitir' yazın): ")

    if urun.lower() == "bitir":
        print("Uyarı: Sipariş alma döngüsünden çıkıldı!")
        break

    elif urun in menu:
        siparisler.append(urun)
        print("Sipariş eklendi:", urun)

    else:
        print("Bu ürün menüde yok, tekrar deneyiniz.")


# ==================================
# SİPARİŞ HAZIRLAMA
# ==================================

for i in range(len(siparisler)):
    aktif_urun = siparisler[i]

    if aktif_urun == "Limonata":
        print("Limonata makinesi bakımda, bu sipariş atlandı.")
        continue

    elif aktif_urun == "Pasta":
        print("Pasta dolabı kilitlendi, hazırlık durduruldu!")
        break

    else:
        print("Hazırlanıyor:", i + 1, "Ürün adı:", aktif_urun)


# ==================================
# SİPARİŞ İSTATİSTİKLERİ
# ==================================

print("Toplam alınan sipariş sayısı:", len(siparisler))

if len(siparisler) >= 3:
    print("Yoğun sipariş günü!")

elif 1 <= len(siparisler) <= 2:
    print("Normal sipariş yoğunluğu.")

elif len(siparisler) == 0:
    print("Hiç sipariş alınmadı!")


if "Kahve" in siparisler:
    print("Bugün kahve siparişi verildi!")
else:
    print("Bugün hiç kahve siparişi verilmedi!")


# ==================================
# MUTFAK TEMİZLİĞİ
# ==================================

temizlik_seviyesi = 0

while temizlik_seviyesi < 100:
    print("Mutfak temizliği ilerliyor... Seviye:", temizlik_seviyesi)

    temizlik_seviyesi = temizlik_seviyesi + 25

    if temizlik_seviyesi == 100:
        print("Mutfak temizliği tamamlandı! Seviye: 100")
