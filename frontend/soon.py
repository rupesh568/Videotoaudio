# import glob

# SOON = {
#     '>Transcription</a>': '>Transcription (soon)</a>',
#     'convert, then request a transcript.': 'convert to get small audio files. Transcripts are coming soon.',
#     'Choose For transcription, convert, then press Get transcript when that service is available. Check the text for mistakes.':
#         'Not yet. Transcripts are coming soon. You can already choose For transcription to prepare the audio.',
#     '</footer>': '</footer><style>#auth{display:none!important}</style>',
# }
# for f in glob.glob('site/**/index.html', recursive=True):
#     h = open(f, encoding='utf-8').read()
#     for old, new in SOON.items():
#         h = h.replace(old, new)
#     open(f, 'w', encoding='utf-8').write(h)

# open('site/_headers', 'w').write('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n')

# Hides transcripts until the backend is live. Remove 'soon.py' from run.py to bring them back.


# import glob, os, re, shutil

# PAGES = ['audio-for-transcription', 'guides/transcribe-lecture-video']
# for p in PAGES:
#     shutil.rmtree('site/' + p, ignore_errors=True)
# links = '|'.join(PAGES)

# WORDS = {
#     'MP3, M4A, WAV or transcription audio.': 'MP3, M4A or WAV.',
#     'MP3, M4A, WAV or transcription-ready audio.': 'MP3, M4A or WAV.',
#     'For lectures and interviews, use the transcription option to get small mono files.': '',
#     ' Audio is sent to a server only if you ask for a transcript.': '',
#     'Audio is sent to a server only if you request a transcript.': '',
#     'Conversion happens on your device. Only if you press "Get transcript" is that audio sent to our server.':
#         'Your video is processed on your device and is not uploaded.',
# }
# HIDE = '<style>#auth{display:none!important}.tabs{grid-template-columns:1fr!important}#pills button:nth-child(4){display:none}</style>'

# for f in glob.glob('site/**/index.html', recursive=True):
#     h = open(f, encoding='utf-8').read()
#     h = re.sub(rf'<p><a href="/(?:{links})/">.*?</a></p>', '', h)
#     h = re.sub(r'<h2>Video transcription</h2><p>.*?</p>', '', h, flags=re.S)
#     h = re.sub(rf'<a href="/(?:{links})/"[^>]*>.*?</a>', '', h)
#     h = re.sub(r'<div><h3>(?:Made|Built) for [^<]*</h3><p>.*?</p></div>', '', h)
#     h = re.sub(r'<details class="q"><summary>Can I get a transcript\?</summary>.*?</details>', '', h, flags=re.S)
#     for old, new in WORDS.items():
#         h = h.replace(old, new)
#     h = h.replace('</footer>', '</footer>' + HIDE)
#     open(f, 'w', encoding='utf-8').write(h)

# s = open('site/sitemap.xml', encoding='utf-8').read()
# s = re.sub(rf'<url><loc>[^<]*/(?:{links})/</loc></url>', '', s)
# open('site/sitemap.xml', 'w', encoding='utf-8').write(s)

# open('site/_headers', 'w').write('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n')




# Hides transcripts until the backend is live. Remove 'soon.py' from run.py to bring them back.
# 

# Hides transcripts until the backend is live. Remove 'soon.py' from run.py to bring them back.
import glob, os, re, shutil

PAGES = ['audio-for-transcription', 'guides/transcribe-lecture-video']
for p in PAGES:
    shutil.rmtree('site/' + p, ignore_errors=True)
links = '|'.join(PAGES)

WORDS = {
    'MP3, M4A, WAV or transcription audio.': 'MP3, M4A or WAV.',
    'MP3, M4A, WAV or transcription-ready audio.': 'MP3, M4A or WAV.',
    'For lectures and interviews, use the transcription option to get small mono files.': '',
    ' Audio is sent to a server only if you ask for a transcript.': '',
    'Audio is sent to a server only if you request a transcript.': '',
    'Conversion happens on your device. Only if you press "Get transcript" is that audio sent to our server.':
        'Your video is processed on your device and is not uploaded.',
}
HIDE = '<style>.tabs{display:none!important}.links a[href="/"]{display:block!important}#pills button:nth-child(4){display:none}</style>'
#below is login and signup that is being hidden temporarily ,you can remove the below line if you want to show them once you setup authentication;
HIDE = '<style>#auth,.tabs{display:none!important}.links a[href="/"]{display:block!important}#pills button:nth-child(4){display:none}</style>'
for f in glob.glob('site/**/index.html', recursive=True):
    h = open(f, encoding='utf-8').read()
    h = re.sub(rf'<p><a href="/(?:{links})/">.*?</a></p>', '', h)
    h = re.sub(r'<h2>Video transcription</h2><p>.*?</p>', '', h, flags=re.S)
    h = re.sub(rf'<a href="/(?:{links})/"[^>]*>.*?</a>', '', h)
    h = re.sub(r'<div><h3>(?:Made|Built) for [^<]*</h3><p>.*?</p></div>', '', h)
    h = re.sub(r'<details class="q"><summary>Can I get a transcript\?</summary>.*?</details>', '', h, flags=re.S)
    for old, new in WORDS.items():
        h = h.replace(old, new)
    h = h.replace('</footer>', '</footer>' + HIDE)
    open(f, 'w', encoding='utf-8').write(h)

s = open('site/sitemap.xml', encoding='utf-8').read()
s = re.sub(rf'<url><loc>[^<]*/(?:{links})/</loc></url>', '', s)
open('site/sitemap.xml', 'w', encoding='utf-8').write(s)

open('site/_headers', 'w').write('/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n')

