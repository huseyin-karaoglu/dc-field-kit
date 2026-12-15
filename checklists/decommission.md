# Varlık devreden çıkarma (decommission)

## Grup
IT ve OT Altyapı

## Amaç
Sistemin güvenli, izlenebilir ve veri kaybı olmadan devreden çıkarılmasını sağlamak.

## Ne zaman
Yenileme veya kullanım ömrü sonunda; sözleşme bitişinde.

## Sahip
Varlık sahibi; güvenlik, veri ve satın alma katılır.

## Girdiler
- Varlık kaydı
- Bağımlılık listesi
- Veri saklama şartları

## Adımlar
1. Bağımlılıkları çıkar: kim bu sistemi kullanıyor, hangi entegrasyon var.
2. Veri saklama yükümlülüğünü kontrol et; silme/arşivleme kararı yaz.
3. Yetkileri ve erişimleri kaldır.
4. İzlemeden çıkar; alarm kuralını sil.
5. Veriyi güvenli şekilde imha et veya arşivle (kanıtlı).
6. Donanımı etiketle, kayıttan düş, fiziksel teslim/bertaraf kaydı yap.
7. Lisans ve sözleşmeleri kapat.
8. Kapanış kaydını ve kanıtları arşivle.

## Kabul kanıtı
- Bağımlılık listesi ve onay
- Veri imha/arşiv kanıtı
- Varlık kaydı kapanışı

## Tuzaklar
- Veriyi silmeden donanımı elden çıkarmak; veri ihlali riski.
- Bağımlılığı görmeden kapatmak; sessiz entegrasyon kırılır.
- Lisansı kapatmayı unutmak; gereksiz maliyet devam eder.

## Kaynak
ISO/IEC 27001 varlık yönetimi ve veri imhası; KVKK/GDPR silme yükümlülüğü; satın alma sözleşmesi.
