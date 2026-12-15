# Soğutma / HVAC devreye alma

## Grup
Devreye Alma

## Amaç
Isı yükü altında sıcaklık, nem ve yedeklilik davranışının tasarım hedeflerini tuttuğunu kanıtlamak.

## Ne zaman
Mekanik montaj ve soğutucu akışkan devreye alma tamamlandığında; BT yükü bağlanmadan önce.

## Sahip
Mekanik devreye alma mühendisi; işletme ve üretici birlikte.

## Girdiler
- Isı yükü hesabı
- Hava akışı tasarımı (kabin/konteyner)
- Kontrol senaryoları

## Adımlar
1. Hava debisi ve statik basınç ölçümlerini yap; tasarımla karşılaştır.
2. Sıcaklık dağılımını grid ölçümüyle haritala (soğuk/soğuk koridor).
3. Nem kontrolünü ve yoğuşma riskini değerlendir.
4. Yedek ünite (N+1) failover testi: bir üniteyi durdur, sıcaklık tepkisini ölç.
5. Kontrol modlarını (sıcaklık/debih/set-point) test et ve ölü bantları doğrula.
6. Alarm eşiklerini (yüksek sıcaklık, filtre, akış) tetikle.
7. Kısmi yük ve düşük yük davranışını test et (kısa devre çevrimi riski).
8. Ölçümleri ve senaryo sonuçlarını rapora işle.

## Kabul kanıtı
- Grid sıcaklık haritası
- N+1 failover test sonucu
- Alarm ve kontrol modu test kaydı

## Tuzaklar
- Isı yükü olmadan devreye almak; gerçek davranış yük altında görülür.
- Yalnız tek noktadan sıcaklık ölçmek; sıcak nokta (hot spot) kaçar.
- Düşük yük davranışını test etmemek; kısa çevrim kompresör ömrünü bitirir.

## Kaynak
ASHRAE TC 9.9 (BT ekipmanı çevre koşulları), EN 50600-2-* (tesis), üretici devreye alma prosedürü.
