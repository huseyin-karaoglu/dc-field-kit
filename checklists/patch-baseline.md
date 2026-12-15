# Yama ve zafiyet taban çizgisi

## Grup
Dayanıklılık ve Güvenlik

## Amaç
Hangi sistemin hangi sürümde olduğunu ve bilinen açıkların kapatıldığını kanıtlamak.

## Ne zaman
Aylık; kritik açık yayımlandığında derhal.

## Sahip
Sistem yöneticisi; güvenlik ekibi önceliklendirir.

## Girdiler
- Varlık listesi ve sürümler
- Zafiyet tarama raporu
- Yama takvimi

## Adımlar
1. Envanteri güncelle: işletim sistemi, firmware, uygulama sürümleri.
2. Tarama raporunu envanterle eşleştir.
3. Kritik/yüksek açıkları acil pencerelere al.
4. Yama öncesi yedek ve geri dönüş planı hazırla.
5. Test ortamında doğrula; üretime kademeli uygula.
6. Uygulama sonrası sürümü ve servis durumunu doğrula.
7. Kapatılamayan açıklar için gerekçeli risk kabulü yaz.
8. Aylık kapanış oranını raporla.

## Kabul kanıtı
- Sürüm envanteri
- Kapatılan açık listesi
- Risk kabul kayıtları

## Tuzaklar
- Envanter olmadan yama yönetmek; kritik cihaz atlanır.
- Test etmeden üretime yama; servis kesintisi.
- Risk kabulünü sözlü yapmak; denetimde kanıt yok.

## Kaynak
ISO/IEC 27001 teknik zafiyet yönetimi; CRA (EU) 2024/2847 ürün güvenliği; üretici güvenlik bültenleri.
