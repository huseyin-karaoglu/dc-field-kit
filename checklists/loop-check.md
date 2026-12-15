# Loop check ve sinyal doğrulama

## Grup
Devreye Alma

## Amaç
Saha cihazından kontrol sistemine kadar her sinyalin doğru adres, doğru ölçek ve doğru yönde çalıştığını kanıtlamak.

## Ne zaman
Montaj ve kablaj tamamlandığında, fonksiyonel testlerden önce.

## Sahip
Devreye alma mühendisi; enstrümantasyon ve kontrol ekibi birlikte.

## Girdiler
- Sinyal listesi (tag, tip, aralık, adres)
- Kablaj ve terminal listesi
- Kalibrasyon sertifikaları

## Adımlar
1. Sinyal listesini kontrol sistemi veritabanıyla karşılaştır; eksik/fazla tag'i işaretle.
2. Analog girişlerde 3 nokta enjeksiyonu yap (alt, orta, üst) ve okunan değeri kaydet.
3. Analog çıkışlarda komut ver, sahadaki hareketi ölç.
4. Dijital girişlerde saha kontaktını tetikle, durum değişimini gör.
5. Dijital çıkışlarda komut ver, röle/valve hareketini doğrula.
6. Ölçek, birim, deadband ve filtre ayarlarını kontrol et.
7. Hatalı noktaları etiketle ve düzeltme sonrası yeniden test et.
8. Sonuçları imzalı loop check formuna işle ve tag bazında arşivle.

## Kabul kanıtı
- Tag bazında imzalı loop check formları
- Enjeksiyon değerleri ve okunan değerler
- Açık hataların listesi ve kapanış kanıtı

## Tuzaklar
- Aynı sinyali iki kez test edip 'tamam' demek; adres karışıklığı sahada alarm üretir.
- Yalnız ekrandaki değere bakmak; saha cihazına gitmeden doğrulama yapılmaz.
- Ölçek hatasını (0-10 V / 4-20 mA) gözden kaçırmak; tüm eğri kayar.

## Kaynak
Sinyal listesi ve kontrol sistemi dokümantasyonu; ISA-5.1 gösterim standardı (tag isimlendirme).
