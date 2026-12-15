# Fiber optik kabul: OTDR ve kayıp bütçesi

## Grup
Devreye Alma

## Amaç
Fiber hattın süreklilik, kayıp ve yansıma açısından tasarım bütçesini karşıladığını belgelemek.

## Ne zaman
Fiber çekimi ve splice/konnektör işleri bittikten sonra, sistem devreye alınmadan önce.

## Sahip
Fiber teknisyeni; ölçümü devreye alma mühendisi doğrular.

## Girdiler
- Fiber güzergâh planı ve splice şeması
- Kalibre OTDR ve güç ölçer
- Tasarım kayıp bütçesi

## Adımlar
1. Her fiberi iki yönlü OTDR ile ölç (1310/1550 nm).
2. Olay tablosunu (event table) kaydet: mesafe, kayıp, yansıma.
3. Splice kayıplarını bütçeyle karşılaştır (tipik hedef: splice başına ≤0,1 dB).
4. Konnektör kaybını ölç (tipik hedef: ≤0,3 dB).
5. Toplam hat kaybını güç ölçerle doğrula; OTDR ile tutarlı mı bak.
6. Yansıma (ORL) değerini kontrol et; yüksek yansıma veri hatasını artırır.
7. Şüpheli noktayı işaretle, onarım sonrası aynı fiberi yeniden ölç.
8. Ölçüm dosyalarını fiber numarasıyla arşivle.

## Kabul kanıtı
- Fiber bazında OTDR eğrisi ve olay tablosu
- Güç ölçüm değerleri
- Bütçe karşılaştırma tablosu

## Tuzaklar
- Tek yönlü ölçümle karar vermek; asimetrik kayıp sorunları görünmez.
- Kirli konnektörü temizlemeden ölçüp 'fiber kötü' demek.
- OTDR dosyalarını kaybetmek; sonraki arızada karşılaştırma yapılamaz.

## Kaynak
TIA-568 (yapısal kablolama), IEC 61280-4 (OTDR ölçümü), proje kayıp bütçesi.
