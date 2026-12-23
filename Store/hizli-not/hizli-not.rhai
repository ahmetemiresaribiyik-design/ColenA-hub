// Hızlı Not: Yazılan satırı tarih ve saatle
// /Belgeler/Hızlı notlar.txt dosyasının sonuna ekler.
let p = pencere("Hızlı Not", 300, 96);
let dosya = "/Belgeler/Hızlı notlar.txt";

p.metin_kutusu("not", 12, 12, 276, 22);
p.buton("ekle", "Ekle", 108, 50, 84, 26);

p.tiklaninca("ekle", |p| {
    let n = p.yazi("not");
    if n == "" {
        return;
    }
    let eski = if dosya_var(dosya) { dosya_oku(dosya) } else { "" };
    dosya_yaz(dosya, `${eski}${tarih()} ${saat()}  ${n}\n`);
    p.yazi("not", "");
    print(`hızlı not: ${n}`);
});
