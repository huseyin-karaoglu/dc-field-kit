# OT/IT ağ segmentasyon kontrolü

## Grup
Dayanıklılık ve Güvenlik

## Amaç
Kritik tesis kontrol sistemlerinin (BMS/SCADA/EPMS) BT ağından yalıtıldığını kanıtlamak.

## Ne zaman
Yeni entegrasyonda; altı ayda bir; olay sonrası.

## Sahip
Ağ güvenliği + OT mühendisi.

## Girdiler
- Ağ mimarisi ve VLAN planı
- Güvenlik duvarı kuralları
- Varlık listesi (OT)

## Adımlar
1. OT varlıklarını ve protokollerini listele.
2. Segmentasyon mimarisini çiz; beklenen akışları yaz.
3. Kuralları beklenen akışla karşılaştır; fazla izinleri işaretle.
4. İzolasyon testi yap: OT'den BT'ye erişim denemesi.
5. Uzaktan erişim yollarını (VPN, jump host) kontrol et.
6. Log toplama ve izleme kapsamını doğrula.
7. Yama/AV uygulanamayan OT için telafi edici kontrol yaz.
8. Bulunanları risk sırasına diz; düzeltme planı çıkar.

## Kabul kanıtı
- Segmentasyon şeması ve kural karşılaştırması
- İzolasyon test sonucu
- Telafi edici kontrol listesi

## Tuzaklar
- Düz yassı ağ (flat network) bırakmak; tek noktadan tüm tesise erişim.
- Kural setini yıllarca gözden geçirmemek; 'geçici' izinler kalıcılaşır.
- OT'de yama yok diye izleme de yok sanmak.

## Kaynak
IEC 62443 (endüstriyel kontrol sistemleri güvenliği); NIS2 m.21 risk yönetimi; ağ mimarisi dokümanı.
