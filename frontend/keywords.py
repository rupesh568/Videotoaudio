# SEO pages and titles based on keyword research. Run after soon.py and before ga.py.
import json, os, re

SITE = re.search(r'^SITE="(.*?)"', open('build.py', encoding='utf-8').read(), re.M)[1].rstrip('/')
read = lambda p: open(p, encoding='utf-8').read()
def write(p, h):
    open(p, 'w', encoding='utf-8').write(h)

def meta(h, title, desc):
    h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{title}</title>', h)
    return re.sub(r'((?:name="description"|property="og:title"|property="og:description") content=")[^"]*',
                  lambda m: m[1] + (title if 'og:title' in m[1] else desc), h)

HOW = '''<p>To convert a video to audio, open the <a href="/">ClipToHertz converter</a>, choose your video, pick MP3, press Convert and download the file. It is free, needs no account, and your video is not uploaded for conversion.</p>
<h2>Convert video to audio online</h2>
<ol><li>Open the converter on your phone or computer.</li><li>Tap the upload box and choose a video.</li><li>Pick MP3, M4A or WAV.</li><li>Press Convert and keep the page open.</li><li>Play the result, then tap Download.</li></ol>
<h2>Convert video to audio on iPhone</h2>
<p>Use the steps above in Safari, or build a shortcut in Apple's Shortcuts app with the Encode Media action set to audio only. Our <a href="/guides/extract-audio-on-iphone/">iPhone guide</a> explains both.</p>
<h2>Convert video to audio on Android</h2>
<p>Open the converter in your browser and choose the video from your gallery or files. See the <a href="/guides/extract-audio-on-android/">Android guide</a>.</p>
<h2>Convert video to audio on a computer with VLC</h2>
<p>VLC is a free desktop player. Open Media, choose Convert / Save, add your video, select an audio MP3 profile, name the output file and press Start. It is useful for files too large for a browser.</p>
<h2>Which format should you choose?</h2>
<p>MP3 plays almost everywhere. M4A works well on modern phones. WAV is large and meant for editing. <a href="/guides/mp3-m4a-wav/">Compare the three formats</a>.</p>
<h2>If it does not work</h2>
<p>Play the video first to check that it has sound. Try a smaller file, close other tabs or use a computer.</p>
<h2>Only convert what you may use</h2>
<p>Use videos you made or have permission to convert.</p>'''

IPHONE = '''<p>You can turn an iPhone video into audio in your browser or with Apple's Shortcuts app.</p>
<h2>Method 1: ClipToHertz in Safari</h2>
<ol><li>Open <a href="/">the converter</a> and tap the upload box.</li><li>Choose Photo Library for a camera video, or Choose File for one saved in Files.</li><li>Pick MP3 or M4A and press Convert. Stay on the page.</li><li>Tap Download, then look in the Files app under Downloads.</li></ol>
<h2>Method 2: the Shortcuts app</h2>
<ol><li>Open Shortcuts and create a new shortcut.</li><li>Add the Select Photos action and limit it to videos.</li><li>Add Encode Media and turn on Audio Only.</li><li>Add Save File, then run the shortcut.</li></ol>
<p>This saves M4A audio. Menu names can differ between iOS versions.</p>
<h2>Long videos</h2>
<p>A long video can take a while to load. If the page closes or stops, try a shorter clip or use a computer.</p>'''

# New how-to page
slug = 'guides/how-to-convert-video-to-audio'
url = f'{SITE}/{slug}/'
title = 'How to Convert Video to Audio (iPhone, Android, PC)'
desc = 'Convert a video to audio for free: simple steps online, on iPhone, on Android and on a computer.'
h = read('site/guides/mp3-m4a-wav/index.html')
h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', h, flags=re.S)
h = meta(h, title, desc).replace(f'{SITE}/guides/mp3-m4a-wav/', url)
h = re.sub(r'<h1>.*?</h1>', '<h1>How to Convert Video to Audio</h1>', h)
h = re.sub(r'<main>.*?</main>', lambda m: f'<main>{HOW}</main>', h, flags=re.S)
crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'How to convert video to audio', 'item': url}]}
h = h.replace('<title>', f'<script type="application/ld+json">{json.dumps(crumbs)}</script><title>', 1)
os.makedirs('site/' + slug, exist_ok=True)
write(f'site/{slug}/index.html', h)

# Stronger iPhone guide
p = 'site/guides/extract-audio-on-iphone/index.html'
h = meta(read(p), 'How to Convert Video to Audio on iPhone', 'Two free ways to get audio from an iPhone video: in Safari or with the Shortcuts app.')
h = re.sub(r'<h1>.*?</h1>', '<h1>How to Convert Video to Audio on iPhone</h1>', h)
write(p, re.sub(r'<main>.*?</main>', lambda m: f'<main>{IPHONE}</main>', h, flags=re.S))

# Home page and guide list
h = meta(read('site/index.html'), 'ClipToHertz: Free Video to Audio Converter Online',
         'Convert video to audio online for free. Save MP3, M4A or WAV in your browser with no signup, watermark or video upload.')
write('site/index.html', h.replace('<h2>Why use ', f'<p><a href="/{slug}/">Read: how to convert video to audio on any device</a></p><h2>Why use ', 1))
p = 'site/guides/index.html'
write(p, read(p).replace('</main>', f'<p><a href="/{slug}/">How to convert video to audio</a></p></main>'))
s = read('site/sitemap.xml')
if url not in s:
    write('site/sitemap.xml', s.replace('</urlset>', f'<url><loc>{url}</loc></url></urlset>'))
# Intro line Google can use as the search snippet
h = read('site/index.html')
intro = '<p>ClipToHertz is a free online video to audio converter. Turn MP4, MOV and other videos into MP3, M4A or WAV on your phone or computer, without signup or watermark.</p>'
write('site/index.html', h.replace('<h2>Our free tools</h2>', intro + '<h2>Our free tools</h2>', 1))

# A real icon file, which search engines can fetch
write('site/favicon.svg', "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='#0b6e69'/><path d='M8 13v6M13 8v16M19 11v10M24 14v4' stroke='white' stroke-width='3'/></svg>")
import glob
for p in glob.glob('site/**/index.html', recursive=True):
    h = re.sub(r'<link rel="icon" href="data:.*?">', '', read(p))
    write(p, h.replace('<title>', '<link rel="icon" type="image/svg+xml" href="/favicon.svg"><title>', 1))
print('Keyword pages added')
