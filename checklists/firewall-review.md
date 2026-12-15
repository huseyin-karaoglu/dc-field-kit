# Güvenlik duvarı kural gözden geçirmesi

## Grup
IT ve OT Altyapı

## Amaç
Kural setindeki gereksiz, eskimiş ve fazla izinli maddeleri temizlemek.

## Ne zaman
Üç ayda bir; olay sonrası; denetim öncesi.

## Sahip
Ağ güvenliği; uygulama sahipleriyle.

## Girdiler
- Kural seti ve hit sayaçları
- Akış diyagramı
- Değişiklik kayıtları

## Adımlar
1. Kuralları amaçlarına göre grupla.
2. Sıfır hit alan kuralları işaretle (dikkatli: mevsimsel olabilir).
3. Any-any ve geniş port aralığı kurallarını listele.
4. Her kural için sahip ve gerekçe iste.
5. Kaldırma öncesi simülasyon/trafik analizi yap.
6. Kaldırma takvimini düşük riskli pencerelere koy.
7. Değişiklikleri yedekle ve geri dönüş planı hazırla.
8. Sonucu ve kalan riskleri raporla.

## Kabul kanıtı
- Kural envanteri ve sahipleri
- Kaldırılan kurallar listesi
- Kalan risk kaydı

## Tuzaklar
- Hit sayacı sıfır diye kuralı hemen silmek; yıllık işler kesilir.
- Kural sahibi olmadan set büyütmek; kimse kaldırmaya cesaret edemez.
- Değişikliği test etmeden üretime almak.

## Kaynak
ISO/IEC 27001 ağ güvenliği; IEC 62443 bölge/koridor modeli; kurumsal güvenlik politikası.
