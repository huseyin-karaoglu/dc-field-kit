# DCIM veri kalitesi denetimi

## Grup
Veri Merkezi Operasyon

## Amaç
DCIM/CMDB kayıtlarının sahayla uyumunu ölçmek; yanlış veriyle alınan kararları önlemek.

## Ne zaman
Üç ayda bir; büyük değişiklik sonrası; kapasite raporu öncesi.

## Sahip
DCIM sahibi; saha ekibi doğrulama yapar.

## Girdiler
- Varlık listesi
- Rack/port haritası
- Son değişiklik kayıtları

## Adımlar
1. Rastgele %10 rack seç; fiziksel yerleşimi DCIM ile karşılaştır.
2. Sunucu/cihaz etiketlerini ve seri numaralarını kontrol et.
3. Port ve kablo kayıtlarını fiziksel kablajla örnekle.
4. Güç tüketim değerlerini saha ölçümüyle karşılaştır.
5. Sahada olmayan / kayıtta olmayan cihazları listele.
6. Hata oranını hesapla ve eşik belirle (%2 üstü düzeltme planı).
7. Düzeltme sorumlularını ve tarihlerini ata.
8. Düzelme sonrası yeniden örnekle ve oranı raporla.

## Kabul kanıtı
- Örneklem bazında uyum oranı
- Uyuşmazlık listesi ve sahipleri
- Tekrar denetim sonucu

## Tuzaklar
- DCIM'i 'bir kez kuruldu' sanmak; her taşıma kaydı bozar.
- Yalnız etiket okumak; port/kablo kaydı en çok bozulan alandır.
- Hata oranını ölçmeden 'veri kötü' demek; iyileşme kanıtlanamaz.

## Kaynak
DCIM/CMDB veri modeli; ITIL 4 varlık ve konfigürasyon yönetimi.
