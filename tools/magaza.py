"""Colapp Store / @bn kataloğunu hazırlar ve imzalar (Tasarım.md 8.5, 11.4).

    magaza.py anahtar <gizli.pem> <açık.bin>    Ed25519 anahtar çifti üretir
    magaza.py katalog <gizli.pem> <depo>        ColenA-hub deposunun Store/ ve
                                                Community/ klasörlerinden kökte
                                                catalog.set yazar ve imzalar
    magaza.py imzala <gizli.pem> <dosya>        <dosya>.sig yazar (128 hex)
    magaza.py ozet <dosya>                      SHA-256 (hex)

Uygulama yayından kaldırılırken klasörü silinmez; app.set'ine
`withdrawn = neden` satırı eklenir.

Gizli anahtar yalnızca proje sahibinin bilgisayarında durur; depoya girmez,
kimseye gönderilmez. scripts/test-atbn/ altındaki anahtar yalnızca make test
içindir.
"""
import hashlib
import os
import re
import sys

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# Uygulama klasöründeki resimler: kataloğa SHA-256'ları yazılır
RESIMLER = ("icon", "screenshot")
ALANLAR = ("version", "author", "github", "description", "category", "license", "requires", "withdrawn")
TURLER = {".rhai": "app", ".ex": "program"}


def imzala(pem, dosya):
    with open(pem, "rb") as f:
        k = serialization.load_pem_private_key(f.read(), None)
    with open(dosya, "rb") as f:
        imza = k.sign(f.read())
    with open(dosya + ".sig", "w", newline="\n") as f:
        f.write(imza.hex() + "\n")


def ayarlar(yol):
    with open(yol, encoding="utf-8") as f:
        satirlar = [s.strip() for s in f]
    return {a.strip(): d.strip() for a, e, d in (s.partition("=") for s in satirlar if not s.startswith("#")) if e}


def katalog(depo):
    """Her yayında `serial` bir artar; ColenA daha eskisini kabul etmez."""
    yol = os.path.join(depo, "catalog.set")
    seri = int(ayarlar(yol)["serial"]) + 1 if os.path.exists(yol) else 1
    metin, adlar = f"catalog = colena\nserial = {seri}\n", set()
    for ust, kaynak in (("Store", "official"), ("Community", "community")):
        for klasor in sorted(os.listdir(os.path.join(depo, ust))):
            k = os.path.join(depo, ust, klasor)
            if not os.path.isdir(k):
                continue
            a = ayarlar(os.path.join(k, "app.set"))
            ad, dosya = a["name"], a["file"]
            tur = TURLER.get(os.path.splitext(dosya)[1])
            if not re.fullmatch(r"[A-Za-z0-9-]+", klasor) or "/" in dosya or re.search(r"[\[\]/]", ad):
                sys.exit(f"{k}: klasör, ad ya da dosya adı geçersiz")
            if tur is None or (kaynak == "community" and tur != "app"):
                sys.exit(f"{k}: bu dosya türü burada yayınlanamaz: {dosya}")
            if ad.casefold() in adlar:
                sys.exit(f"{k}: {ad} adı iki kez kullanılmış")
            adlar.add(ad.casefold())
            with open(os.path.join(k, dosya), "rb") as f:
                veri = f.read()
            metin += f"\n[{ad}]\ntype = {tur}\nsource = {kaynak}\nfolder = {ust}/{klasor}\nfile = {dosya}\n"
            metin += f"size = {len(veri)}\nsha256 = {hashlib.sha256(veri).hexdigest()}\n"
            metin += "".join(f"{x} = {a[x]}\n" for x in ALANLAR if x in a)
            for r in RESIMLER:
                yol_r = os.path.join(k, r + ".png")
                if os.path.exists(yol_r):
                    with open(yol_r, "rb") as f:
                        metin += f"{r} = {hashlib.sha256(f.read()).hexdigest()}\n"
    with open(yol, "w", encoding="utf-8", newline="\n") as f:
        f.write(metin)
    print(f"catalog.set: seri {seri}, {len(adlar)} uygulama")
    return yol


def main():
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "anahtar":
        if os.path.exists(a[1]):
            sys.exit(f"{a[1]} zaten var; üzerine yazılmadı")
        k = Ed25519PrivateKey.generate()
        with open(os.open(a[1], os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as f:
            f.write(k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
        with open(a[2], "wb") as f:
            f.write(k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw))
    elif len(a) == 3 and a[0] == "katalog":
        imzala(a[1], katalog(a[2]))
    elif len(a) == 3 and a[0] == "imzala":
        imzala(a[1], a[2])
    elif len(a) == 2 and a[0] == "ozet":
        with open(a[1], "rb") as f:
            print(hashlib.sha256(f.read()).hexdigest())
    else:
        print(__doc__)
        sys.exit(2)


main()
