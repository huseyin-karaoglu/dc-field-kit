# IP plan ve adresleme kontrolü

## Grup
IT ve OT Altyapı

## Amaç
Adres uzayının çakışmasız, belgelenmiş ve büyümeye uygun olduğunu doğrulamak.

## Ne zaman
Yeni sistem/segment eklendiğinde; yılda bir.

## Sahip
Ağ yöneticisi.

## Girdiler
- IP plan dokümanı
- Mevcut konfigürasyonlar
- VLAN listesi

## Adımlar
1. Adres bloklarını ve amaçlarını listele (yönetim, sunucu, OT, misafir).
2. Çakışan veya kayıt dışı kullanılan blokları tara.
3. Rezervasyon ve DHCP kapsamlarını kontrol et.
4. Yönetim arayüzlerinin ayrı segmentte olduğunu doğrula.
5. IPv6 kullanımı varsa plana ekle; yoksa bilinçli karar yaz.
6. Dokümanı güncelle ve sürüm ver.
7. Değişiklikleri konfigürasyon yedeğiyle eşleştir.
8. Yıllık gözden geçirme tarihini işaretle.

## Kabul kanıtı
- Güncel IP plan dokümanı
- Çakışma taraması sonucu
- Konfigürasyon eşleşmesi

## Tuzaklar
- Excel'deki planla sahayı karşılaştırmamak; çakışma sahada çıkar.
- Yönetim ağını kullanıcı ağına koymak.
- IPv6'yı yok saymak; gölge kullanım görünmez.

## Kaynak
TIA-942; kurumsal ağ standardı; güvenlik duvarı politikası.
