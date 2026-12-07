# Büyülü Yapboz — Android projesi

Oyunun kendisi `app/src/main/assets/index.html` dosyasında. Uygulama bu dosyayı tam ekran,
dikey modda, internetsiz açar (fontlar içinde gömülü).

## APK'yı derlemenin iki yolu

### 1. GitHub ile (bilgisayara bir şey kurmadan)
1. GitHub'da yeni bir depo aç ve bu klasörün içeriğini yükle.
2. Depoda **Actions** sekmesine gir; "APK derle" kendiliğinden çalışır (birkaç dakika).
3. Bitince çalıştırmanın sayfasındaki **Artifacts** bölümünden `BuyuluYapboz-apk` dosyasını indir,
   zip'i aç, içindeki `.apk`'yı telefona at ve kur.

### 2. Android Studio ile
1. Android Studio'da **Open** ile bu klasörü aç, Gradle eşitlemesinin bitmesini bekle.
2. **Build → Build App Bundle(s) / APK(s) → Build APK(s)**.
3. APK: `app/build/outputs/apk/`. Telefon USB ile bağlıysa ▶ (Run) ile doğrudan da kurabilirsin.

## Telefona kurarken
Ayarlar'da "bilinmeyen kaynaklardan uygulama yükleme" iznini, APK'yı açtığın uygulama
(Dosyalar, Chrome vb.) için açman gerekir.

## Güncelleme
`index.html` değiştiğinde `app/build.gradle` içindeki `versionCode`'u 1 artırıp yeniden derle.
Aynı anahtarla imzalandığı sürece yeni APK eskisinin üstüne kurulur ve ilerlemen korunur.
(GitHub yolunda her derleme farklı bir debug anahtarı kullanabilir; üstüne kurulmazsa eskisini
kaldırıp yenisini kur.)
