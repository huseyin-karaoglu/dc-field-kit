# VLAN tasarım kontrolü

## Grup
IT ve OT Altyapı

## Amaç
Segmentasyonun hem güvenlik hem operasyon ihtiyacını karşıladığını doğrulamak.

## Ne zaman
Ağ tasarımı onayı öncesi; büyük değişiklikte.

## Sahip
Ağ mimarı; güvenlik onaylar.

## Girdiler
- VLAN listesi ve amaçları
- Trunk/erişim port planı
- Yönlendirme politikası

## Adımlar
1. Her VLAN'ın amacını ve sahibini yaz.
2. VLAN numaralandırma standardını kontrol et.
3. Trunk portlarını sınırla; izin verilen VLAN listesini açık tanımla.
4. VLAN'lar arası yönlendirmeyi güvenlik politikasıyla karşılaştır.
5. Yönetim VLAN'ının erişimini kısıtla.
6. Native VLAN kullanımını ve riskini değerlendir.
7. Dokümanı güncelle; topoloji diyagramına işle.
8. Değişiklik sonrası test et (erişim + izolasyon).

## Kabul kanıtı
- VLAN amaç/sahip tablosu
- Trunk izin listesi
- İzolasyon test kaydı

## Tuzaklar
- VLAN'ı 'bölmek için bölmek'; operasyon karmaşası artar.
- Tüm VLAN'ları trunk'tan geçirmek; segmentasyon anlamsızlaşır.
- Native VLAN'ı varsayılan bırakmak.

## Kaynak
IEEE 802.1Q; TIA-942; kurumsal segmentasyon standardı.
