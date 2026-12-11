# Osmanlıca Q – Fonetik

Türkçe Q klavye kas hafızasını koruyarak Osmanlı Türkçesi yazmak için açık kaynak bir klavye düzeni.

Bu proje sıfırdan hazırlanmıştır. Ana tasarım ilkesi, sık kullanılan harfleri Türkçe Q üzerindeki en yakın sese vermektir:

- `a → ع` (ayın), `e → ا` (elif), `Shift+e → آ` (medli elif)
- `ğ → غ` (gayın), `g → گ` (gef/gâf)
- `k → ك` (kef), `Shift+k → ق` (kaf)
- `s → س`, `Shift+s → ث`, `AltGr+s → ص`
- `ş → ش`, `c → ج`, `ç → چ`, `x → خ`
- `n → ن`, `Shift+n → ڭ`, `q → ڭ` (sağır kef / nazal n)
- `w → ء`, `Shift+w → ؤ`, `AltGr+w → ئ` (hemze ailesi)
- `ı/i/y → ی`; `o/ö/u/ü/v → و`
- Yinelenen sesli tuşlarının Shift katmanı aynı ailedeki biçimleri verir: `Shift+u/v → ؤ`, `Shift+i → ئ`, `Shift+ı → ى`

Tam eşleme: [Tuş düzeni](docs/TUS_DUZENI.md)

Kurulum seçeneklerinin ayrıntılı karşılaştırması: [Türkçe kurulum kılavuzu](docs/KURULUM.md)

## Neden iki çıktı var?

- `windows/osmanlica_q.klc`: Windows'a yerel klavye olarak kurulabilen MSKLC kaynağıdır. Çalışırken ek bir uygulama istemez.
- `keyman/source/`: Aynı düzenin Windows, macOS, Linux, Android ve iOS için derlenebilen Keyman kaynağıdır. Mobilde uzun basma menüleri vardır.

İki çıktı da tek gerçek kaynak olan `layout/layout.json` dosyasından üretilir; böylece platformlar birbirinden sapmaz.

## Kaynaktan üretme

Python 3 ile:

```powershell
python tools/generate.py
```

Keyman paketini derlemek için Keyman Developer veya `@keymanapp/kmc` kurulu olmalıdır:

```powershell
npm install -g @keymanapp/kmc
tools/build-keyman.ps1
```

Üretilen dosyalar:

- `windows/osmanlica_q.klc`
- `keyman/source/osmanlica_q.kmn`
- `keyman/source/osmanlica_q.keyman-touch-layout`
- `docs/TUS_DUZENI.md`

## Windows'a yerel kurulum

1. Microsoft Keyboard Layout Creator 1.4 ile `windows/osmanlica_q.klc` dosyasını açın.
2. **Project → Build DLL and Setup Package** seçeneğini kullanın.
3. Oluşan klasörde `setup.exe` dosyasını çalıştırın.
4. `Win + Boşluk` ile **Osmanlıca Q - Fonetik** düzenini seçin.

Derlenmiş Windows ZIP paketi [GitHub Releases](https://github.com/Noxob/osmanlica-q/releases) sayfasından indirilip MSKLC olmadan doğrudan kurulabilir.

## Keyman paketiyle hemen kullanma

`keyman/build/osmanlica_q.kmp` paketi Keyman uygulamasına kurulabilir. Aynı `.kmp` dosyası Windows, Android ve iOS'ta kullanılabilir; mobil uygulamalarda alternatif harfler uzun basma menüsünde görünür.

## Test

```powershell
python -m unittest discover -s tests -v
```

GitHub Actions her gönderimde kaynakları yeniden üretir, eşlemeleri test eder ve Keyman paketini derlenebilir eser olarak ekler.

## Yazım ve Unicode tercihleri

Metin, sunum biçimleri (`ﻙ` gibi Arabic Presentation Forms) yerine gerçek Unicode harfleriyle üretilir. Osmanlı metni için `ك` U+0643 ve `ی` U+06CC kullanılır. Harflerin başta, ortada ve sonda birleşmesini Word, tarayıcı veya kullandığınız yazı tipi gerçekleştirir.

Bu bir otomatik Latin harflerinden Osmanlı imlasına çevirici değildir. Her tuş doğrudan bir Osmanlı harfi üretir; kelimenin doğru imlası yazara aittir.

## Lisans

MIT — ayrıntılar için [LICENSE](LICENSE).
