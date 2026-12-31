# Run last: new look, header, footer and extra pages
import glob, os, re
src = open('build.py', encoding='utf-8').read()
SITE = re.search(r'^SITE="(.*?)"', src, re.M).group(1)
EMAIL = re.search(r'^EMAIL="(.*?)"', src, re.M).group(1)
API = re.search(r'^API = "(.*?)"', open('extras.py', encoding='utf-8').read(), re.M).group(1)

CSS = """
:root{color-scheme:light;--bg:#eef0fb;--card:#fff;--ink:#17163b;--mute:#55547a;--brand:#3730c9;--on:#fff;--sun:#ffd23f;--line:#d3d5ee}
@media(prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#100f26;--card:#1c1b3a;--ink:#eeeefc;--mute:#b1b0d4;--brand:#9d97ff;--on:#14123a;--line:#35346a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 'Atkinson Hyperlegible',system-ui,sans-serif}
h1,h2,h3,.logo{font-family:'Bricolage Grotesque',system-ui,sans-serif;line-height:1.15}
header,.hero{background:#1d1a5e;color:#fff}header{display:flex;flex-wrap:wrap;gap:8px 20px;padding:16px max(16px,calc(50% - 470px))}
header a,footer a{text-decoration:none}header a{color:#fff}.logo{font-size:1.3rem;font-weight:800;margin-right:auto;color:var(--sun)}
.hero{text-align:center;padding:40px 16px 100px}h1{font-size:clamp(2rem,6vw,3.5rem);margin:0 auto 20px;max-width:800px}
.wave{display:flex;justify-content:center;align-items:center;gap:6px;height:48px}.wave i{width:6px;border-radius:3px;background:var(--sun)}
main{max-width:760px;margin:auto;padding:24px 16px}main a{color:var(--brand)}h2{margin-top:2em}
#tool{margin-top:-90px;background:var(--card);border-radius:20px;padding:28px;text-align:center;box-shadow:0 18px 50px #1d1a5e40}
#f{display:block;width:100%;border:2px dashed var(--brand);border-radius:12px;padding:32px 12px}
select,button,#f{font:inherit;color:inherit}select,button{max-width:100%;margin:10px 4px;padding:12px 16px;border-radius:10px;border:1px solid var(--line);background:var(--card)}
button{background:var(--brand);color:var(--on);font-weight:700;cursor:pointer}button:disabled{opacity:.5}progress{width:100%;accent-color:var(--brand)}
:focus-visible{outline:3px solid var(--sun);outline-offset:2px}
footer{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 22px;padding:32px 16px;border-top:1px solid var(--line)}footer a{color:var(--mute)}.sub{margin:0 auto;max-width:600px;color:#d9d8ff}
@media(max-width:600px){header{justify-content:center;font-size:15px}.logo{width:100%;text-align:center;margin:0}.hero{padding:28px 16px 90px}#tool{padding:16px}select,button{width:100%;margin:8px 0}}
"""
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:wght@700;800&display=swap">'
NAV = [('/', 'Converter'), ('/audio-for-transcription/', 'Transcription'), ('/guides/', 'Guides'), ('/faq/', 'FAQ'), ('/contact/', 'Contact')]
FOOT = [('/mp4-to-mp3/', 'MP4 to MP3'), ('/mov-to-mp3/', 'MOV to MP3'), ('/extract-audio-from-large-video/', 'Large videos'), ('/about/', 'About'), ('/privacy/', 'Privacy'), ('/terms/', 'Terms'), ('/disclaimer/', 'Disclaimer'), ('/contact/', 'Contact')]
links = lambda items: ''.join(f'<a href="{u}">{n}</a>' for u, n in items)
mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
upload = ('If you press "Get transcript", that audio is sent to our server, processed and then deleted.' if API else 'Your files are not sent to us.')

NEW = {
 'about': ('About us', f'<p>We make a simple tool for getting the audio out of your own videos, with lectures, interviews and recordings in mind. Conversion runs in your browser using FFmpeg.</p><p>Questions or ideas: {mail}</p>'),
 'contact': ('Contact us', f'<p>Email {mail}. If something failed, tell us your device, browser, video type and file size, and the message you saw. Please do not send private recordings.</p>'),
 'privacy': ('Privacy policy', f'<p>Conversion happens on your device. {upload}</p><h2>Other services</h2><p>Code and fonts load from jsDelivr and Google Fonts, and our host may log IP address and browser type.</p><h2>Advertising and cookies</h2><p>If we show Google ads, Google and its partners may use cookies to serve ads based on your visits to this and other sites. You can turn off personalised ads in <a href="https://adssettings.google.com">Google Ads Settings</a>.</p><h2>Contact</h2><p>{mail}</p>'),
 'terms': ('Terms of use', '<p>Only convert files you own or have permission to use. Do not use the service to break copyright law, overload our server or bypass its limits.</p><p>The tool is provided as is, without guarantees. Keep a copy of your original files. We may change or stop the service.</p>'),
 'disclaimer': ('Disclaimer', '<p>Automatic transcripts contain mistakes. Check them before relying on them, especially for medical, legal or academic work. Results depend on your file, browser and device.</p>'),
 'faq': ('Frequently asked questions', '<h2>Is it free?</h2><p>Yes, with no signup.</p><h2>What is the largest video?</h2><p>500 MB. Less may work on older phones.</p><h2>Which formats can I save?</h2><p>MP3, M4A and WAV.</p><h2>Why did it fail?</h2><p>The video may have no sound, be too large for your device, or use an unsupported format.</p>'),
 'guides': ('Guides', '<p><a href="/guides/record-clear-lectures/">How to record lectures that transcribe well</a></p><p><a href="/guides/mp3-m4a-wav/">MP3, M4A or WAV: which to choose</a></p>'),
 'guides/record-clear-lectures': ('How to record lectures that transcribe well', '<p>Ask permission first. Sit near the speaker, keep the microphone uncovered and put your phone on a soft surface so desk taps are not picked up.</p><p>Switch on Do Not Disturb, record a ten second test and listen to it with headphones. Clear speech matters more than a high bitrate.</p><p>Afterwards, check names, numbers and technical terms in the transcript against your notes.</p>'),
 'guides/mp3-m4a-wav': ('MP3, M4A or WAV: which to choose', '<p><b>MP3</b> plays almost everywhere, so pick it when unsure.</p><p><b>M4A</b> usually holds similar quality in less space at the same or lower bitrate, and works well on phones.</p><p><b>WAV</b> is uncompressed and large. Use it for editing. It cannot restore quality the video already lost.</p>'),
}
wave = '<div class="wave" aria-hidden="true">' + ''.join(f'<i style="height:{h}px"></i>' for h in [10,22,38,18,46,30,14,40,48,26,12,34,44,20,36,16,8]) + '</div>'
base = open('site/about/index.html', encoding='utf-8').read()
# Your own text: content/about.html or content/about/index.html, plain text or HTML
import html
for slug, (title, body) in list(NEW.items()):
    for file in [f'content/{slug}.html', f'content/{slug}/index.html']:
        if not os.path.isfile(file):
            continue
        text = open(file, encoding='utf-8-sig', errors='replace').read().strip()
        found = re.search(r'<(?:main|body)[^>]*>(.*?)</(?:main|body)>', text, re.S)
        if found:
            text = re.sub(r'<h1.*?</h1>', '', found[1], flags=re.S).strip()
        if not text:
            continue
        if not text.startswith('<'):
            parts = []
            for block in re.split(r'\n\s*\n', text):
                block = html.escape(block.strip())
                if block.startswith('## '):
                    head, _, rest = block.partition('\n')
                    parts.append(f'<h2>{head[3:]}</h2>')
                    block = rest
                if block:
                    parts.append('<p>' + block.replace('\n', '<br>') + '</p>')
            text = ''.join(parts)
        NEW[slug] = (title, text)
        break

for slug, (title, body) in NEW.items():
    h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', base)
    h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{title}">', h)
    h = re.sub(r'rel="canonical" href=".*?"', f'rel="canonical" href="{SITE}/{slug}/"', h)
    h = re.sub(r'<main>.*?</main>', lambda m: f'<main><h1>{title}</h1>{body}</main>', h, flags=re.S)
    os.makedirs(f'site/{slug}', exist_ok=True)
    open(f'site/{slug}/index.html', 'w', encoding='utf-8').write(h)

urls = []
for path in glob.glob('site/**/index.html', recursive=True):
    h = open(path, encoding='utf-8').read()
    h = re.sub(r'<style>.*?</style>', lambda m: FONT + f'<style>{CSS}</style>', h, flags=re.S)
    h = re.sub(r'<nav>.*?</nav>', lambda m: f'<header><a class="logo" href="/">ClipToAudio</a>{links(NAV)}</header>', h, flags=re.S)
    h = re.sub(r'<main><h1>(.*?)</h1>', lambda m: f'<div class="hero"><h1>{m[1]}</h1>{wave}</div><main>', h, flags=re.S)
    h = re.sub(r'<footer>.*?</footer>', lambda m: f'<footer>{links(FOOT)}</footer>', h, flags=re.S)
    open(path, 'w', encoding='utf-8').write(h)
    for a, b in [('Turn a video into audio', 'Professional video to audio conversion'),
                 ('MP4 to MP3 without uploading', 'Convert MP4 to MP3 privately'),
                 ('Get the audio from an iPhone MOV', 'Convert iPhone MOV videos to MP3'),
                 ('Prepare a recording for transcription', 'Prepare recordings for accurate transcription'),
                 ('MP3 is the safe choice for listening.', 'MP3 offers the widest compatibility.')]:
        h = h.replace(a, b)
    h = h.replace('</h1><div class="wave"', '</h1><p class="sub">Fast, private and free. No account required.</p><div class="wave"')
    for u in ['/about/', '/contact/', '/privacy/', '/terms/', '/disclaimer/']:
        h = h.replace(f'<a href="{u}">', f'<a href="{u}" target="_blank" rel="noopener">')
    open(path, 'w', encoding='utf-8').write(h)
    urls.append(re.search(r'rel="canonical" href="(.*?)"', h)[1])
open('site/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>')
print('Design done:', len(urls), 'pages')
