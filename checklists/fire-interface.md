# Yangın algılama–söndürme arayüz testi

## Grup
Devreye Alma

## Amaç
Yangın senaryosunda algılama, uyarı, söndürme ve güç kesme zincirinin doğru sırayla çalıştığını kanıtlamak.

## Ne zaman
Yangın sistemi ve entegrasyonu tamamlandığında; ilk canlı test öncesi.

## Sahip
Elektrik + mekanik devreye alma; yangın sistemleri yetkili servisi zorunlu.

## Girdiler
- Yangın senaryo matrisi
- Interlock listesi
- Yetkili servis test prosedürü

## Adımlar
1. Senaryo matrisini yaz: algılama → alarm → ön uyarı → söndürme → güç kesme.
2. Her adımda gecikme süresini ölç ve tasarımla karşılaştır.
3. Duman/ısı dedektörü tetiklemesi ile HVAC kapatma/klape kapanması ilişkisini doğrula.
4. Söndürme öncesi uyarı (pre-discharge) sesli/ışıklı alarmını test et.
5. Güç kesme (shunt trip / contactor) sinyalini doğrula; hangi panoların düştüğünü kaydet.
6. Gaz/agent salınımını gerçek agent ile test etmeyi planla (uygunsa) veya simülasyon kabulünü belgele.
7. Yeniden devreye alma (reset) prosedürünü test et.
8. Test kayıtlarını yetkili servis ve işletmeyle imzala.

## Kabul kanıtı
- Senaryo bazında süre ölçümü
- İmzalı entegrasyon test tutanağı
- Reset prosedürü test kaydı

## Tuzaklar
- Gerçek agent ile test edilemeyen sistemi 'test edildi' saymak; simülasyon ayrımını yaz.
- Güç kesme kapsamını eksik tanımlamak; kritik yük de düşer.
- Alarm sırası hatası: söndürme, tahliye uyarısından önce tetiklenir.

## Kaynak
Yerel yangın yönetmeliği, NFPA 75/76 (BT ekipmanı yangın koruması), üretici prosedürü.
