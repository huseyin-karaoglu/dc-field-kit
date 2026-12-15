# CCTV kabul testi

## Grup
Devreye Alma

## Amaç
Kamera, kayıt ve izleme zincirinin kapsam, görüntü kalitesi ve saklama şartlarını karşıladığını kanıtlamak.

## Ne zaman
Montaj ve konfigürasyon sonrası; işletme devralmadan önce.

## Sahip
Güvenlik sistemleri mühendisi; işletme ve güvenlik birimi kabulde.

## Girdiler
- Kamera yerleşim planı ve kapsam haritası
- Saklama süresi şartı
- Ağ ve depolama kapasitesi hesabı

## Adımlar
1. Kamera envanterini planla karşılaştır (adet, model, lens).
2. Her kameranın görüntüsünü gündüz ve gece (IR) modunda kontrol et.
3. Kapsama testi: kritik noktalarda hedefin tanınabilirliğini değerlendir.
4. Kayıt testi: hareket, zaman damgası ve arama fonksiyonu.
5. Saklama süresini hesapla ve gerçek disk kullanımıyla doğrula.
6. Oynatma (playback) ve dışa aktarma yetkisini test et.
7. Zaman senkronizasyonunu NTP ile doğrula; kayıt saati kaymasın.
8. Yetkisiz erişim ve parola politikasını kontrol et.

## Kabul kanıtı
- Kamera bazında kapsama ve gece görüş kaydı
- Saklama süresi hesabı + gerçek kullanım
- İmzalı kabul tutanağı

## Tuzaklar
- Saklama süresini 'yeter' diye geçmek; adli ihtiyaçta kayıt bulunamaz.
- Kapsamı ekrandan bakarak onaylamak; gerçek hedef boyutu ve aydınlatma koşulu farklı.
- Zaman kayması: NTP yoksa farklı kameraların kayıtları eşleşmez.

## Kaynak
Tesis güvenlik şartnamesi; kişisel veri mevzuatı (KVKK/GDPR) gereklilikleri.
