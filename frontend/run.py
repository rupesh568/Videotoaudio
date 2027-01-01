import glob, os, shutil, subprocess, sys, urllib.request
for script in ['build.py', 'extras.py', 'seo.py', 'design.py', 'pro.py', 'polish.py','soon.py','keywords.py','ga.py']:
    subprocess.run([sys.executable, script], check=True)

# These two small files must come from your own site, so download them once
os.makedirs('vendor', exist_ok=True)
for name in ['ffmpeg.js', '814.ffmpeg.js']:
    if not os.path.exists('vendor/' + name):
        url = 'https://cdn.jsdelivr.net/npm/@ffmpeg/ffmpeg@0.12.15/dist/umd/' + name
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as r, open('vendor/' + name, 'wb') as out:
            out.write(r.read())
shutil.copytree('vendor', 'site/vendor', dirs_exist_ok=True)
shutil.copy('convert.js', 'site/convert.js')
for f in glob.glob('site/**/index.html', recursive=True):
    h = open(f, encoding='utf-8').read()
    h = h.replace('</html>', '<script src="/vendor/ffmpeg.js"></script><script src="/convert.js"></script></html>')
    open(f, 'w', encoding='utf-8').write(h)
subprocess.run([sys.executable, '-m', 'http.server', '5500', '-d', 'site'])
