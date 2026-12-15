# Saha kabul testi (SAT) ve devreye alma kabulü

## Grup
Devreye Alma

## Amaç
Ekipmanın gerçek saha koşullarında, entegre sistem içinde tasarlandığı gibi çalıştığını kanıtlamak.

## Ne zaman
Mekanik/elektrik montaj bittiğinde, sistem devreye alınmadan önce.

## Sahip
Devreye alma yöneticisi; yüklenici, işletme ve varsa bağımsız gözlemci.

## Girdiler
- Onaylı FAT raporu
- As-built çizimler ve kablaj listeleri
- Devreye alma izni ve izolasyon planı

## Adımlar
1. Enerjilendirme öncesi izolasyon ve LOTO kayıtlarını doğrula.
2. Topraklama, izolasyon ve faz sırası ölçümlerini tekrarla (nakliye sonrası).
3. Üretici koruma ayarlarının sahada girildiğini ve kilitlendiğini kontrol et.
4. Yükleme testini kademeli yap: %25, %50, %75, %100 (mümkünse) ve kayıt al.
5. Yedekli sistemlerde transfer testini (otomatik + manuel) yap ve süreyi ölç.
6. Alarm ve interlok matrisini tek tek tetikle; her birinin SCADA'ya düştüğünü gör.
7. Test sırasında açılan NCR'ları kapat; kapanmayanlar için şartlı kabul yaz.
8. Kabul tutanağını imzalat ve işletmeye devret.

## Kabul kanıtı
- İmzalı SAT ve devreye alma tutanağı
- Transfer süresi ve yükleme ölçümleri
- Açık NCR listesi ve şartlı kabul gerekçesi

## Tuzaklar
- Yükleme testini gerçek yükle yapmamak; direnç bankı sonucu ile saha davranışı aynı değildir.
- Alarm matrisini 'birkaçını denedik' diye kapatmak; test edilmeyen alarm sahada sürpriz olur.
- Test sırasında yedek sistemin devre dışı olduğunu fark etmemek.

## Kaynak
Tesis devreye alma prosedürü; IEC 60364 (tesisat), EN 50600 (veri merkezi altyapısı); LOTO politikası.
