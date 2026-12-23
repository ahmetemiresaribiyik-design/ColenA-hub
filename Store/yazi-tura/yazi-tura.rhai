// Yazı Tura: para atar, sonuçları sayar.
let p = pencere("Yazı Tura", 220, 120);
let yazi = 0;
let tura = 0;

p.kalin_etiket("sonuç", "Atmak için düğmeye basın", 16, 12, 188, 18);
p.etiket("sayım", "Yazı: 0 · Tura: 0", 16, 40, 188, 16);
p.buton("at", "At", 70, 74, 80, 26);

p.tiklaninca("at", |p| {
    if rastgele(0, 1) == 0 {
        yazi += 1;
        p.yazi("sonuç", "Yazı");
        nota("do5", 80);
    } else {
        tura += 1;
        p.yazi("sonuç", "Tura");
        nota("sol5", 80);
    }
    p.yazi("sayım", `Yazı: ${yazi} · Tura: ${tura}`);
    print(`yazı tura: ${yazi} / ${tura}`);
});
