# MOP (Method of Procedure) yazımı

## Grup
Veri Merkezi Operasyon

## Amaç
Riskli her müdahaleyi adım adım, geri dönüşü tanımlanmış biçimde planlamak.

## Ne zaman
Kritik sistemde her bakım/değişiklik öncesi; rutin işler için SOP yeterlidir.

## Sahip
İşi yapacak ekip lideri yazar; işletme yöneticisi onaylar.

## Girdiler
- Etkilenecek sistem ve bağımlılıklar
- Bakım penceresi
- Geri dönüş (rollback) planı

## Adımlar
1. Kapsamı ve etki alanını tek paragrafta yaz.
2. Ön koşulları listele: izinler, yedekler, ekip hazırlığı, bildirimler.
3. Adımları numaralı ve tek anlamlı yaz; her adımda 'beklenen sonuç' belirt.
4. Her kritik adım için durma noktası (checkpoint) ve karar kriteri koy.
5. Geri dönüş adımlarını ayrı bölümde, aynı ayrıntıda yaz.
6. Doğrulama adımlarını ekle: iş sonrası hangi ölçüm/ekran kontrol edilecek.
7. İletişim planı: kim, kimi, hangi kanaldan, ne zaman bilgilendirecek.
8. MOP'u gözden geçirime ver; ikinci bir kişi saha gerçekliğine göre onaylasın.

## Kabul kanıtı
- Onaylı MOP (revizyon + imza)
- Checklist olarak kullanılmış işaretli kopya
- İş sonrası doğrulama kaydı

## Tuzaklar
- Rollback'i 'gerekirse düşünürüz' demek; müdahale sırasında zaman kalmaz.
- Adımları çok genel yazmak ('UPS kapatılır') — sıra ve bağımlılık atlanır.
- Bakım penceresini gerçekçi hesaplamamak; yarıda bırakılan iş en riskli durumdur.

## Kaynak
ITIL 4 değişiklik yönetimi pratiği; tesis değişiklik prosedürü; üretici bakım kılavuzları.
