# Kapasite gözden geçirme (güç/soğutma/altyapı)

## Grup
Veri Merkezi Operasyon

## Amaç
Mevcut kapasitenin gerçek kullanımını ölçüp büyüme ve darboğaz riskini önceden görmek.

## Ne zaman
Aylık; yeni yük devreye almadan önce; bütçe dönemi öncesi.

## Sahip
İşletme yöneticisi; elektrik/mekanik ve BT ekipleriyle.

## Girdiler
- Güç ve soğutma kapasite tablosu
- Gerçek yük ölçümleri
- Büyüme tahmini

## Adımlar
1. Tasarım kapasitesini ve mevcut yükü ayrı ayrı yaz (kW, ton, rack, port).
2. Kullanım oranını hesapla; %80 üstü alanları işaretle.
3. Darboğazları sırala: besleme, PDU, soğutma, ağ portu, alan.
4. Yedeklilik durumunu kontrol et (N, N+1, 2N) ve gerçek durumu yaz.
5. Büyüme tahminini iş birimiyle doğrula; varsayımı yaz.
6. Senaryo kur: %20 büyüme, tek ünite arızası.
7. Yatırım ihtiyacını ve önceliğini çıkar.
8. Raporu yönetime sun; kararları kayda geçir.

## Kabul kanıtı
- Kapasite tablosu (tasarım/gerçek/oran)
- Darboğaz listesi ve öncelik
- Karar kaydı

## Tuzaklar
- Yalnız BT yükünü saymak; soğutma ve elektrik kapasitesi görünmez.
- Tasarım değerini gerçek sanmak; saha ölçümü olmadan karar verilmez.
- Büyüme tahminini iş birimine sormadan varsaymak.

## Kaynak
EN 50600 (kapasite yönetimi), tesis tasarım dokümanları, DCIM kayıtları.
