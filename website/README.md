# BirlikCraft Mobile web sitesi

Tek sayfalık tanıtım sitesi. Arka planda Three.js (r128) ile gerçek zamanlı çizilen voxel bir dünya var: uçan adalar, kale, şelale ve bulut denizi. Sayfa kaydırıldıkça kamera bu dünyanın içinde ilerler.

- `index.src.html`: düzenlenecek kaynak dosya.
- `build.py`: `assets/mc.ttf` yazı tipini sayfaya gömerek `index.html` dosyasını üretir (`python3 build.py`).
- `index.html` ve `assets/` klasörü: yayına konacak dosyalar. Bunları herhangi bir statik sunucuya (birlikcraft.com, GitHub Pages vb.) yüklemek yeterli.

APK bağlantısı yayınlanınca `index.src.html` içindeki `DOWNLOAD_URL` değerini doldurup `build.py` dosyasını yeniden çalıştırın.
