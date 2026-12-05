# Alltagsdeutsch

Türkçe konuşanlar için gündelik ve resmî Almanca: dersler, sesli tekrar, kartlar, konuşma oyunları, ezber.

- Uygulama: https://myildirim83.github.io/alltagsdeutsch/
- claude.ai sürümü (yapay zekâ özellikleriyle): https://claude.ai/artifact/SLXiGzVAQ5amQeuJaSBhGd

## Güncelleme kuralı
Her değişiklik iki yere birden yüklenir:
1. `src/alltagsdeutsch.html` düzenlenir ve claude.ai Artifact'i olarak aynı linke yayınlanır (`content.json`, `grammar.json` ile).
2. `python3 src/build-web.py` ile kök dizindeki `index.html` yeniden üretilir ve `main` dalına push edilir (GitHub Pages).

`build-web.py`, kaynak dosyayı ve JSON'ları bir üst klasörde bekler: depoyu klonladıktan sonra `src/alltagsdeutsch.html`, `src/build-web.py`, `content.json` ve `grammar.json` dosyalarını aynı klasöre koyup orada çalıştır; çıktı `web/` klasörüne yazılır.
