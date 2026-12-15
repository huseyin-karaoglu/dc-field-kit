# Yedek ve geri dönüş testi

## Grup
Dayanıklılık ve Güvenlik

## Amaç
Yedeğin 'alındı' değil 'geri döndü' olduğunu kanıtlamak.

## Ne zaman
Üç ayda bir; yedek altyapısı değiştiğinde.

## Sahip
Sistem yöneticisi; iş birimi doğrular.

## Girdiler
- Yedek planı ve kapsamı
- RTO/RPO hedefleri
- Test ortamı

## Adımlar
1. Yedek kapsamını varlık listesiyle karşılaştır.
2. Son yedeklerin bütünlük kontrolünü yap.
3. Seçili bir sistemi test ortamına geri döndür.
4. Geri dönüş süresini ölç; RTO ile karşılaştır.
5. Veri kaybı miktarını ölç; RPO ile karşılaştır.
6. Uygulama tutarlılığını kontrol et (DB + dosya + konfig).
7. Başarısız adımları kaydet; planı düzelt.
8. Sonucu rapora işle; yönetime bildir.

## Kabul kanıtı
- Ölçülen geri dönüş süresi
- Doğrulanmış veri bütünlüğü
- Test raporu

## Tuzaklar
- Yedeği izlemekle yetinmek; geri dönüş hiç denenmemiş olur.
- Tek dosya geri dönüşüyle 'tamam' demek; uygulama tutarlılığı görünmez.
- Testi üretimde yapmak; risk alınır.

## Kaynak
ISO 22301; ISO/IEC 27001 yedekleme kontrolleri; üretici kurtarma prosedürleri.
