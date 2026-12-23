# Kelime Durağı: YDS Kelime

YDS kelime kartları, test, gramer ve sözlük. Telefona "Ana ekrana ekle" ile kurulur, internetsiz çalışır.

- Kaynak: `kaynak/kelime-duragi-yds.html` (uygulamanın tamamı: veri, yazı tipleri ve kod).
- Yayın: `python3 build.py` → `index.html` ve `sw.js` üretilir.
- Veri düzeltmeleri: yazım, örnek ve eş anlamlı değişiklikleri `kaynak/araclar/duzeltmeler.json` içinde. `build_data.py` yeniden çalıştırılırsa ardından `python3 kaynak/araclar/duzelt.py yds kaynak/kelime-duragi-yds.html kaynak/veri-uygulama.json` çalıştırılır.
- `manifest.webmanifest` kurulum bilgisi, `icons/` uygulama simgeleri.

ÖSYM ile bağlantısı yoktur. Örnek cümleler yapay zekâ yardımıyla üretilmiştir.
