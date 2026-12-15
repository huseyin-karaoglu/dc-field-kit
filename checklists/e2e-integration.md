# Uçtan uca entegrasyon testi (E2E)

## Grup
Devreye Alma

## Amaç
Alt sistemlerin birlikte, gerçek iş akışını bozmadan çalıştığını senaryo bazında kanıtlamak.

## Ne zaman
Tüm alt sistem kabul testleri bittikten sonra; işletme devralmadan önce.

## Sahip
Devreye alma yöneticisi; iş birimleri ve yazılım ekibi katılır.

## Girdiler
- İş akışı senaryoları
- Alt sistem kabul raporları
- Test verisi ve ortam

## Adımlar
1. Kritik iş akışlarını uçtan uca yaz (olay → karar → kayıt → rapor).
2. Her senaryoyu veri setiyle çalıştır; beklenen çıktıyı önceden tanımla.
3. Hata enjeksiyonu yap: bir alt sistemi devre dışı bırak, davranışı gör.
4. Performans ölç: işlem süresi ve kuyruk davranışı.
5. Veri tutarlılığını kontrol et: aynı olay farklı sistemlerde aynı mı.
6. Geri dönüş (rollback) senaryosunu test et.
7. Bulunan hataları önceliklendir (bloke edici / kozmetik).
8. Kabul kararını yazılı ver; açık hatalarla devreye alma gerekçesini belgele.

## Kabul kanıtı
- Senaryo bazında beklenen/gerçek çıktı tablosu
- Performans ölçümü
- Bloke edici hata listesi ve karar kaydı

## Tuzaklar
- Alt sistemler tek tek geçti diye E2E'yi atlamak; asıl hatalar arayüzlerde çıkar.
- Gerçek veri yerine 'test verisi' ile kalıcı karar vermek.
- Açık hataları sözlü kabul etmek; devreye alma sonrası sahipsiz kalır.

## Kaynak
Tesis iş sürekliliği planı; alt sistem kabul raporları; ITIL 4 hizmet geçiş (transition) pratiği.
