# Bakım penceresi yönetimi

## Grup
Veri Merkezi Operasyon

## Amaç
Değişikliği en düşük riskli zamanda, geri dönüşü hazır ve paydaşlar bilgilendirilmiş şekilde yapmak.

## Ne zaman
Her planlı kesinti/bakım öncesi; acil müdahaleler hariç.

## Sahip
Değişiklik yöneticisi; onay kurulu (işletme + güvenlik + müşteri temsilcisi).

## Girdiler
- Değişiklik takvimi
- Etki analizi
- MOP ve rollback

## Adımlar
1. Değişikliği sınıflandır: standart, normal, acil.
2. Etkilenecek hizmetleri ve müşterileri listele.
3. Pencereyi gerçek süre + %30 tampon olarak planla.
4. Bağımlı değişiklikleri aynı pencereye koyma; çakışmayı kontrol et.
5. Bildirimi SLA'da tanımlı süre öncesinde yap (yazılı).
6. Pencere başında 'git' kararı ver; koşullar uygun değilse ertele.
7. Pencere sonunda doğrulama yap; sonucu kayda geçir.
8. Başarısız/geri alınan değişiklikler için kök neden analizi aç.

## Kabul kanıtı
- Onaylı değişiklik kaydı
- Bildirim kanıtı (e-posta/ticket)
- Kapanış ve doğrulama notu

## Tuzaklar
- Pencereyi 'iş bitene kadar' uzatmak; SLA ve vardiya planı bozulur.
- Bildirimi sözlü yapmak; itiraz geldiğinde kanıt yok.
- Aynı gece iki riskli iş planlamak; biri ters giderse ikisi de yarım kalır.

## Kaynak
ITIL 4 değişiklik etkinleştirme (change enablement); SLA maddeleri.
