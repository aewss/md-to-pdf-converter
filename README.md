# MD to PDF Converter

Bu script, herhangi bir Markdown (`.md`) dosyasını alıp şık CSS tasarımlı profesyonel bir PDF dosyasına çevirir.

## Kurulum

Bilgisayarında Python yüklü olması gerekiyor. Yüklüyse terminali/komut satırını aç ve şu komutlarla kütüphaneleri kur:

```bash
pip install -r requirements.txt
playwright install chromium
```

*(Not: `playwright install chromium` komutu, PDF'i basabilmek için arka planda çalışan tarayıcı motorunu indirir. Bir kez çalıştırman yeterlidir.)*

## Kullanım

Çevirmek istediğin `.md` dosyasını bu klasöre at. Sonra terminalde şu komutu çalıştır:

```bash
python md2pdf.py senindosyan.md
```

Program çalışacak ve saniyeler içinde aynı dizine `senindosyan.pdf` dosyasını jilet gibi oluşturup bırakacak.

## Stil Değiştirme (İsteğe Bağlı)
Program ilk çalıştığında klasöre bir `style.css` dosyası bırakır. İstersen bu dosyanın içindeki ayarları değiştirerek PDF'in yazı tipini, renklerini ve görünümünü kafana göre ayarlayabilirsin.
