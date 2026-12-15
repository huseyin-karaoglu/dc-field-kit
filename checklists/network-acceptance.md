# Ağ kabul testi (LAN/WAN/DC ağı)

## Grup
Devreye Alma

## Amaç
Ağ altyapısının tasarım şartlarını (bant genişliği, gecikme, kayıp, yedeklilik) ölçümle karşıladığını kanıtlamak.

## Ne zaman
Cihaz konfigürasyonu tamamlandığında ve canlı trafik öncesi.

## Sahip
Ağ mühendisi; devreye alma yöneticisi kabulü imzalar.

## Girdiler
- IP/VLAN planı ve L2/L3 tasarımı
- Konfigürasyon yedeği
- Test senaryoları (failover, yük)

## Adımlar
1. Cihaz envanteri ve firmware sürümlerini kaydet; destek matrisiyle karşılaştır.
2. VLAN, trunk, STP/MST ve link aggregation yapılandırmasını tasarımla doğrula.
3. Yönlendirme ve yedek yol testi: bir uplink'i kapat, süreyi ölç.
4. Gecikme, jitter ve paket kaybını ölç (boş ve yüklü durumda).
5. Throughput testini gerçek trafik profiline yakın yap.
6. Yönetim erişimi, AAA, log/SNMP hedeflerini doğrula.
7. Zaman senkronizasyonu ve saat dilimi ayarını kontrol et (log korelasyonu için).
8. Konfigürasyon yedeğini al, sürüm etiketiyle arşivle.

## Kabul kanıtı
- Failover süresi ölçümü ve test kaydı
- Gecikme/kayıp tablosu
- İmzalı ağ kabul tutanağı

## Tuzaklar
- Yalnız 'ping attı' diye kabul etmek; yedeklilik ve yük altı davranış test edilmez.
- STP'nin yavaş toparlandığını görmemek; failover süresi tasarım hedefinin üstünde kalır.
- Konfigürasyon yedeği olmadan kabul; sonraki arıza geri dönüşü uzar.

## Kaynak
TIA-942 (veri merkezi altyapısı), IEEE 802.1Q/D (VLAN/STP), tesis ağ tasarım dokümanı.
