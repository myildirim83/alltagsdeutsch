#!/usr/bin/env python3
"""Builds the standalone (non-claude.ai) copy into ./web for GitHub Pages."""
import os, re, shutil
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, 'web')
os.makedirs(out, exist_ok=True)
s = open(os.path.join(here, 'alltagsdeutsch.html'), encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) >= 1, a[:60]
    s = s.replace(a, b)

AI = 'yapay zekâ ister; yalnızca çevrimiçi sürümde çalışır'
rep('Bu oyun için yapay zekâ bu görünümde kullanılamıyor.', 'Bu oyun ' + AI + '.')
rep('Konuşma partneri bu görünümde kullanılamıyor. Bu sayfayı telefonunda Chrome tarayıcısında, hesabın açıkken kullan.',
    'Konuşma partneri ' + AI + ': <a href="${APPURL}">çevrimiçi sürümü aç</a>.')
rep('Asistan bu görünümde kapalı', 'Asistan ' + AI)
rep('İstek gönderme bu görünümde kullanılamıyor. Sayfayı Chrome ile aç.', 'İstek gönderme yalnızca çevrimiçi sürümde çalışır.')
rep("const ASOFF='Gönder kapalı: yapay zekâ bu görünümde açılmadı. Sayfayı hesabın açıkken Chrome’da aç.';",
    "const ASOFF='Gönder kapalı: bu GitHub sürümünde yapay zekâ yok. Asistanı kullanmak için <a href=\"'+APPURL+'\">çevrimiçi sürümü aç</a>.';")
# mic banner for the standalone copy
i = s.index('const micBanner='); j = s.index('\n', i)
s = s[:i] + ("const micBanner=()=>capsReady&&!dict?`<details class=\"banner\"><summary><b style=\"display:inline\">Mikrofon yok</b> · ne yapmalı?</summary>"
             "Bu tarayıcı konuşma tanımayı desteklemiyor ya da mikrofon izni kapalı. Android'de <b>Chrome</b> kullan; adres çubuğundaki kilit simgesi › İzinler › Mikrofon › İzin ver. "
             "O zamana kadar klavyenin 🎤 tuşuyla söyleyebilirsin.${micErr?'<br><small>(Hata kodu: '+esc(micErr)+')</small>':''}"
             "<div class=\"acts\" style=\"margin-top:8px\"><button class=\"btn s\" data-view=\"mikrofon\">Mikrofon testi</button></div></details>`:'';") + s[j:]
# release notes and request texts stay out of the GitHub copy
i = s.index('const CHANGES=['); j = s.index('];', i) + 2
s = s[:i] + 'const CHANGES=[];' + s[j:]
assert 'Kilit ekranı kelimeleri: Kartlar' not in s
head = ('<!doctype html>\n<html lang="tr">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        '<link rel="manifest" href="manifest.json">\n')
s = head + s.replace('<meta charset="utf-8">\n', '', 1)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
# the repo also gets the source with the release notes stripped
os.makedirs(os.path.join(out, 'src'), exist_ok=True)
src = open(os.path.join(here, 'alltagsdeutsch.html'), encoding='utf-8').read()
i = src.index('const CHANGES=['); j = src.index('];', i) + 2
open(os.path.join(out, 'src', 'alltagsdeutsch.html'), 'w', encoding='utf-8').write(src[:i] + 'const CHANGES=[];' + src[j:])
shutil.copy(os.path.abspath(__file__), os.path.join(out, 'src', 'build-web.py'))
for f in ('content.json', 'grammar.json'):
    shutil.copy(os.path.join(here, f), os.path.join(out, f))
open(os.path.join(out, '.nojekyll'), 'w').close()
open(os.path.join(out, 'manifest.json'), 'w', encoding='utf-8').write(
    '{"name":"Alltagsdeutsch","short_name":"Deutsch","start_url":"./","display":"standalone",'
    '"background_color":"#ffffff","theme_color":"#ffcc00","lang":"tr"}\n')
print('built', out)
