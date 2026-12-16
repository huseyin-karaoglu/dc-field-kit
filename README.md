# dc-field-kit

Kritik tesis ve veri merkezi operasyonları için **50 saha kontrol listesi**. Her liste tek bir işi
kapsar: ne zaman kullanılacağı, kimin sahibi olduğu, girdileri, adımları, **kabul kanıtı** ve sık
yapılan hatalar.

**Canlı site:** https://huseyin-karaoglu.github.io/dc-field-kit/ (50 sayfa)

> Şablon niteliğindedir. Projeye, tesis tipine ve yerel mevzuata göre uyarlanır; tek başına uyum
> beyanı değildir. Her liste "Kabul kanıtı" bölümüyle biter — kanıt tanımlamayan liste işe yaramaz.

## Neden

Devreye alma ve tesis işletmesinde en pahalı hata, **kanıtlanmamış iş**: test edilmiş görünen ama
kaydı olmayan kabul, "bir şey yok" denilen vardiya devri, kâğıtta kalan acil durum planı. Bu kit
her işi ölçülebilir bir kanıta bağlar.

İkinci neden: 2026-2028'de AB tarafında EED enerji raporlaması, NIS2 ve DORA denetim izi
yükümlülükleri artıyor. Denetim, "yaptık" demeyi değil **kanıt göstermeyi** istiyor.

## İçerik (5 grup, 50 liste, 400 adım)

| Grup | Liste | Kapsam |
|---|---|---|
| Devreye Alma | 15 | FAT, SAT, ITP, loop check, I/O, ağ, fiber OTDR, CCTV, ANPR, RFID/WIM, UPS/batarya, soğutma, yangın arayüzü, E2E, devir-teslim |
| Veri Merkezi Operasyon | 12 | MOP, SOP, EOP, bakım penceresi, vardiya devri, kapasite, DCIM veri kalitesi, aylık PUE kapanışı, yedek parça, tedarikçi refakat, erişim, olay kaydı |
| Enerji ve Sürdürülebilirlik | 8 | Ölçüm envanteri, PUE sınırı, WUE, atık ısı, yenilenebilir kanıt, EED yıllık paket, enerji yönetimi gözden geçirme, set-point politikası |
| Dayanıklılık ve Güvenlik | 9 | NIS2 gap, 24/72 saat bildirim, BCP tatbikatı, tedarikçi güvence, DORA kaydı, yama taban çizgisi, yedek geri dönüş, fiziksel güvenlik, OT segmentasyon |
| IT ve OT Altyapı | 6 | IP plan, VLAN, güvenlik duvarı kural incelemesi, NTP/PTP, izleme eşikleri, devreden çıkarma |

## Kullanım

```bash
git clone https://github.com/huseyin-karaoglu/dc-field-kit.git
cd dc-field-kit
python3 build.py            # docs/ üretir ve doğrular
python3 -m unittest discover -s tests -t . -v
```

Yeni liste eklemek: `checklists/<id>.md` dosyasını şu başlıklarla oluştur — `Grup`, `Amaç`,
`Ne zaman`, `Sahip`, `Girdiler`, `Adımlar`, `Kabul kanıtı`, `Tuzaklar`, `Kaynak`.
Derleyici eksik başlık, 6'dan az adım veya tekrarlı kimlik varsa **başarısız olur**.

## Tasarım kuralları

1. **Her liste kanıtla biter.** "Kabul kanıtı" bölümü olmayan liste yayımlanmaz.
2. **Uydurma standart numarası yok.** Kaynak alanında yalnız gerçek standart/mevzuat adı geçer;
   madde numarası emin olunmayan yerde yazılmaz.
3. **Müşteri/tesis adı yok.** Şablonlar sektörden bağımsızdır.
4. **Tek sayfa, tek iş.** Liste 8 adım civarında tutulur; uzarsa bölünür.

## Sınırlar

- Yerel mevzuat ve sözleşme şartları önceliklidir; bu kit onların yerine geçmez.
- Listeler sektör pratiğine dayanır, tek bir standardın birebir çevirisi değildir.
- Her tesisin kabul kriteri farklıdır; eşikler projede belirlenir.

## Lisans

MIT — bkz. [LICENSE](LICENSE).

Yazan: **Hüseyin Karaoğlu** — Kritik Altyapı ve Veri Merkezi Yöneticisi · 20+ yıl BT altyapı; 2018'den beri test ve
devreye alma yöneticiliği (HGS/ITS mega projeleri, AKM/FKM, fiber omurga, SCADA/CCTV/ANPR).
