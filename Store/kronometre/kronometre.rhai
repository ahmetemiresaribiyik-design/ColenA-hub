// Kronometre: Saniyede bir güncellenir.
let p = pencere("Kronometre", 220, 100);
let calisiyor = false;
let baslangic = 0;

p.kalin_etiket("süre", "00:00", 16, 12, 188, 18);
p.buton("başlat", "Başlat", 16, 50, 88, 26);
p.buton("sıfırla", "Sıfırla", 116, 50, 88, 26);

fn göster(p, sn) {
    let d = sn / 60;
    let s = sn % 60;
    p.yazi("süre", `${if d < 10 { "0" } else { "" }}${d}:${if s < 10 { "0" } else { "" }}${s}`);
}

p.tiklaninca("başlat", |p| {
    calisiyor = !calisiyor;
    if calisiyor {
        baslangic = ms();
        p.yazi("başlat", "Durdur");
    } else {
        p.yazi("başlat", "Başlat");
    }
});
p.tiklaninca("sıfırla", |p| {
    calisiyor = false;
    p.yazi("başlat", "Başlat");
    göster(p, 0);
});
p.her_saniye(|p| {
    if calisiyor {
        göster(p, (ms() - baslangic) / 1000);
    }
});
