# Aylık PUE kapanışı

## Grup
Veri Merkezi Operasyon

## Amaç
Her ay aynı yöntemle, denetlenebilir PUE ve enerji verisi üretmek; yıllık raporu sürprizsiz kapatmak.

## Ne zaman
Her ayın ilk 3 iş günü; yıllık bildirim öncesi son kontrol.

## Sahip
Enerji/verimlilik sorumlusu; işletme veriyi sağlar.

## Girdiler
- Ölçüm noktası listesi
- Aylık enerji tüketimleri (IT ve tesis)
- Ölçüm boşlukları

## Adımlar
1. Ölçüm noktalarının tam olduğunu kontrol et; eksik gün varsa işaretle.
2. IT enerjisi ve tesis enerjisini aynı dönem ve aynı sınırla topla.
3. PUE'yi enerji oranı olarak hesapla; güç ortalaması kullanma.
4. Ölçüm hatası ve tahmin payını yaz; tahmin varsa oranını belirt.
5. Aylık değeri önceki ayla karşılaştır; %5 üstü sapmayı açıkla.
6. Su ve yenilenebilir veriler varsa aynı dönemde kapat.
7. Kapanış notunu ve kaynak dosyaları arşivle.
8. Yıllık rapor için kümülatif tabloyu güncelle.

## Kabul kanıtı
- Aylık PUE tablosu ve kaynak dosyalar
- Sapma açıklamaları
- Kümülatif yıllık tablo

## Tuzaklar
- Ay kapanışını geciktirmek; yıl sonunda geçmiş veri toplanamaz.
- Eksik günü sessizce doldurmak; rapor denetimde düşer.
- Sınırı değiştirmek (ör. jeneratör yakıtını eklemek) ve karşılaştırmayı bozmak.

## Kaynak
EED m.12 ve Delegated Regulation (EU) 2024/1364; EN 50600-4 serisi (PUE tanımı).
