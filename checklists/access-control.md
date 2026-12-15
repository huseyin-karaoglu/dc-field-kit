# Fiziksel erişim kontrol denetimi

## Grup
Veri Merkezi Operasyon

## Amaç
Kimin hangi alana, hangi yetkiyle girdiğini kanıtlamak; yetki birikmesini (creep) temizlemek.

## Ne zaman
Üç ayda bir; personel değişiminde; denetim öncesi.

## Sahip
Güvenlik yöneticisi; İK ile liste karşılaştırır.

## Girdiler
- Erişim kartı listesi ve yetki matrisi
- Giriş kayıtları
- Personel listesi

## Adımlar
1. Alanları sınıflandır: genel, teknik, kritik (white space), depo.
2. Kart sahiplerini aktif personel listesiyle karşılaştır.
3. İşten ayrılanların kartlarını ve yetkilerini kontrol et.
4. Yetki matrisine göre fazla yetkileri işaretle.
5. Son 90 günün giriş kayıtlarında anormallik ara (gece, tek başına, tekrarlı).
6. Kapı alarm, mantrap ve anti-passback ayarlarını test et.
7. Fazla yetkileri kaldır; kaldırma kanıtını sakla.
8. Denetim raporunu ve düzelme planını yaz.

## Kabul kanıtı
- Aktif personel ile kart listesi uyumu
- Fazla yetki listesi ve kaldırma kaydı
- Kapı/mantrap test kaydı

## Tuzaklar
- Kartı iade almayı unutmak; ayrılan personel hâlâ girebilir.
- Yetki matrisini hiç güncellememek; roller büyüdükçe yetki birikir.
- Mantrap/anti-passback'i test etmemek; tailgating fark edilmez.

## Kaynak
ISO/IEC 27001 erişim kontrolü; KVKK/GDPR (kamera ve giriş kaydı); tesis güvenlik planı.
