# Zaman senkronizasyonu (NTP/PTP) kontrolü

## Grup
IT ve OT Altyapı

## Amaç
Tüm sistemlerin aynı zaman referansını kullandığını doğrulamak; log ve kayıt korelasyonunu güvenilir kılmak.

## Ne zaman
Devreye almada; altı ayda bir; saat kayması şüphesinde.

## Sahip
Ağ/sistem yöneticisi; OT tarafı ayrı kontrol edilir.

## Girdiler
- Zaman kaynağı listesi
- İstemci envanteri
- Kabul edilebilir sapma hedefi

## Adımlar
1. Zaman kaynaklarını (GPS, NTP sunucu) ve yedeklerini listele.
2. Sunucu, ağ, kamera ve SCADA saatlerini örnekle karşılaştır.
3. Sapma değerlerini ölç; hedefin (ör. <100 ms) üstündekileri işaretle.
4. Yönetim dışı kaynak kullanımını (internet NTP) engelle.
5. Saat dilimi ve DST ayarını kontrol et.
6. Kayıt sistemlerinde zaman damgası tutarlılığını doğrula.
7. Sorunlu istemcileri düzelt; tekrar ölç.
8. Sonucu rapora işle.

## Kabul kanıtı
- Ölçülen sapma tablosu
- Kaynak/yedek listesi
- Düzeltme sonrası tekrar ölçüm

## Tuzaklar
- UTC ile yerel saati karıştırmak; log korelasyonu bozulur.
- Tek zaman kaynağına bağlı kalmak; kaynak düşünce tüm loglar kayar.
- OT cihazlarında zaman ayarını atlamak; olay sırası yanlış okunur.

## Kaynak
RFC 5905 (NTP); IEEE 1588 (PTP); ISO/IEC 27001 log yönetimi.
