# Kurulum kılavuzu

Osmanlıca Q iki farklı biçimde kullanılabilir. Tuş eşlemeleri aynıdır; yalnızca kurulum yöntemi değişir.

## Hangisini seçmeliyim?

| Seçenek | Windows | Android | iPhone/iPad | Ek uygulama | Öneri |
|---|---:|---:|---:|---:|---|
| Yerel Windows paketi (`setup.exe`) | Evet | Hayır | Hayır | Hayır | Yalnızca Windows kullanıyorsanız |
| Keyman paketi (`osmanlica_q.kmp`) | Evet | Evet | Evet | Keyman | Aynı düzeni bilgisayar ve telefonda kullanacaksanız |

## Windows: yerel klavye

1. [GitHub sürümlerinden](https://github.com/Noxob/osmanlica-q/releases) `osmanlica-q-windows-<sürüm>.zip` dosyasını indirin.
2. ZIP dosyasını bir klasöre çıkarın. Kurulum programını doğrudan ZIP içinden çalıştırmayın.
3. Çıkardığınız klasörde `setup.exe` dosyasını çalıştırın.
4. Windows yönetici onayı isterse kabul edin.
5. Kurulum tamamlandıktan sonra `Win + Boşluk` tuşlarına basın.
6. **Osmanlıca Q - Fonetik** düzenini seçin.

Klavye listede hemen görünmezse oturumu kapatıp açın veya bilgisayarı yeniden başlatın.
Önceki bir sürüm kuruluysa yeni paketi çalıştırmadan önce eski sürümü kaldırın.

### Kaldırma

Windows **Ayarlar → Uygulamalar → Yüklü uygulamalar** bölümünde **Osmanlıca Q - Fonetik** öğesini bulun ve kaldırın. Sonra gerekirse oturumu kapatıp açın.

## Windows: Keyman paketi

1. Keyman for Windows uygulamasını kurun.
2. `osmanlica_q.kmp` dosyasına çift tıklayın.
3. Keyman'ın kurulum penceresinde paketi yükleyin.
4. Keyman menüsünden **Osmanlıca Q – Fonetik** klavyesini seçin.

Bu yöntemde Windows'a ait yerel `setup.exe` yerine Keyman çalışır. Avantajı, aynı paketin mobilde de kullanılabilmesidir.

## Android

1. Google Play'den **Keyman** uygulamasını kurun.
2. Telefona `osmanlica_q.kmp` dosyasını indirin veya gönderin.
3. Dosyayı Keyman ile açın. Olmazsa Keyman içindeki **Install from local file / Yerel dosyadan yükle** seçeneğini kullanın.
4. Android klavye ayarlarında Keyman'ı etkinleştirin.
5. Keyman içinde **Osmanlıca Q – Fonetik** düzenini seçin.

Mobil düzende alternatif harfler tuşa uzun basılarak seçilir. Rakam ekranında harekeler rakam tuşlarının uzun basma menüsündedir.

## iPhone ve iPad

1. App Store'dan **Keyman** uygulamasını kurun.
2. `osmanlica_q.kmp` dosyasını iPhone/iPad'e indirin veya AirDrop ile gönderin.
3. Dosyayı paylaşım menüsünden Keyman ile açın; gerekirse Keyman içindeki yerel dosyadan kurma seçeneğini kullanın.
4. iOS'ta **Ayarlar → Genel → Klavye → Klavyeler → Yeni Klavye Ekle** yolunu açın ve Keyman'ı ekleyin.
5. Dünya simgesine basılı tutarak Keyman'a, ardından **Osmanlıca Q – Fonetik** düzenine geçin.

## Temel kullanım

- `a → ع`, `e → ا`, `Shift+e → آ`
- `g → گ`, `ğ → غ`, `k → ك`, `Shift+k → ق`
- `n → ن`, `Shift+n → ڭ`; ayrıca `q → ڭ`
- `w → ء`, `Shift+w → ؤ`, `AltGr+w → ئ`
- `s → س`, `Shift+s → ث`, `AltGr+s → ص`
- `z → ز`, `Shift+z → ذ`, `AltGr+z → ظ`
- `u/v → و`, `Shift+u/v → ؤ`
- `i → ی`, `Shift+i → ئ`; `ı → ی`, `Shift+ı → ى`

Eksiksiz eşleme için [Tuş düzeni](TUS_DUZENI.md) sayfasına bakın.

## Önemli not

Bu klavye Latin harfli bir kelimeyi otomatik olarak Osmanlı imlasına çevirmez. Her tuş doğrudan bir Unicode harfi yazar. Doğru elif, ayın, kef veya kaf seçimi kelimenin kökenine ve Osmanlı imlasına bağlıdır.
