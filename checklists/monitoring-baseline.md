# İzleme taban çizgisi ve alarm eşikleri

## Grup
IT ve OT Altyapı

## Amaç
Normal davranışı tanımlamak; alarm yorgunluğunu azaltıp gerçek olayı görünür kılmak.

## Ne zaman
Sistem devreye alındığında; mevsim geçişlerinde güncellenir.

## Sahip
İzleme sorumlusu; işletme eşikleri onaylar.

## Girdiler
- İzleme envanteri
- Son 30 günlük ölçümler
- Kritik eşikler

## Adımlar
1. İzlenecek metrikleri seç (sıcaklık, güç, ağ, disk, servis).
2. Son 30 günün normal aralığını çıkar.
3. Uyarı ve kritik eşiklerini bu aralığa göre koy.
4. Alarm sayısını ölç; günde hedefin üstündeyse eşikleri sıkılaştır.
5. Her alarmın bir sahibi ve aksiyonu olduğundan emin ol.
6. Tekrarlayan (flapping) alarmları bastır veya birleştir.
7. Bakım pencerelerinde alarm bastırma kuralı tanımla.
8. Aylık alarm istatistiğini raporla.

## Kabul kanıtı
- Metrik/eşik tablosu
- Alarm hacmi ölçümü
- Sahipli alarm listesi

## Tuzaklar
- Her metriğe alarm koymak; ekip alarmı görmezden gelmeye başlar.
- Eşiği üretici varsayılanıyla bırakmak; tesis gerçekliği farklı.
- Bakım penceresinde bastırmayı unutmak; gece alarm seli.

## Kaynak
ITIL 4 olay yönetimi; ISO/IEC 27001 izleme; üretici önerilen eşikleri.
