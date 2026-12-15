# Point-to-point I/O testi

## Grup
Devreye Alma

## Amaç
Her I/O noktasının fiziksel terminalden kontrol kartına kadar tek tek doğrulanmasını kayıt altına almak.

## Ne zaman
Loop check öncesi veya onunla birlikte; kablajın yeni yapıldığı her durumda.

## Sahip
Devreye alma teknisyeni; kontrol mühendisi gözetiminde.

## Girdiler
- I/O listesi ve marshalling çizimleri
- Kablo etiketleri
- Test formu

## Adımlar
1. Pano ve marshalling bağlantılarını çizimle karşılaştır.
2. Her noktayı terminale sinyal vererek (veya kontak kapatarak) test et.
3. Kontrol kartındaki LED/durum göstergesini ve yazılım tarafını birlikte doğrula.
4. Nokta numarası, kart kanalı ve adres eşleşmesini forma yaz.
5. Yanlış etiketli kabloları düzelt ve etiketi yenile.
6. Tekrarlı testte aynı sonucu aldığını doğrula.
7. Test edilmeyen nokta kalmadığını sayarak kanıtla (toplam = test edilen).
8. Formu imzala, dijital kopyayı sisteme yükle.

## Kabul kanıtı
- Toplam nokta sayısı = test edilen nokta sayısı kanıtı
- İmzalı I/O test formları
- Düzeltilen etiket/bağlantı listesi

## Tuzaklar
- Nokta sayısını 'yaklaşık' kapatmak; eksik kalan nokta devreye almada bulunur.
- Toprak/ekran bağlantısını test etmemek; gürültü sonradan 'gizemli arıza' olur.
- Test formunu tek kişinin doldurup ikinci imza olmaması.

## Kaynak
Marshalling çizimleri; IEC 61131-3 (kontrol programlama) terminolojisi; tesis test prosedürü.
