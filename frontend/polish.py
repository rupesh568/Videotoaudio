# # Phone fixes, clearer headline, home page content and extra guides
# import glob, json, re
# SITE = re.search(r'^SITE="(.*?)"', open('build.py', encoding='utf-8').read(), re.M)[1]
# CSS = """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap"><style>
# body,h1,h2,h3,.logo,button{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important}h1{font-weight:800;letter-spacing:-.03em}
# .sub{display:none}.free{font-size:clamp(1.15rem,4.5vw,1.5rem);font-weight:800;color:var(--brand);margin:0 0 8px}
# .chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}.chips span{background:#dcf5e6;color:#0a5c36;border-radius:99px;padding:5px 14px;font-weight:600;font-size:.9rem}
# #p,#pct{display:none!important}#bar{width:100%;height:18px;accent-color:var(--brand)}#label{display:block;font-weight:800;font-size:1.15rem}#out audio{width:100%}
# details.q{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:10px 0}details.q summary{font-weight:600;cursor:pointer}
# @media(max-width:800px){.links.open{text-align:left!important;align-items:flex-start!important}#auth{justify-content:flex-start!important}}
# .hero{background:radial-gradient(circle at 15% 10%,#8b5cf6 0,transparent 45%),radial-gradient(circle at 90% 20%,#0ea5b7 0,transparent 45%),#17144d!important;color:#fff!important;padding:40px 14px 34px!important}
# .hero h1{color:#fff}.free{color:#ffd23f!important}.chips span{background:#ffffff1f;color:#fff;border:1px solid #ffffff40}
# .hero .wave{display:flex!important;margin-top:18px}.wave i{animation:beat 1.2s ease-in-out infinite alternate}.wave i:nth-child(3n){animation-delay:.4s}.wave i:nth-child(3n+1){animation-delay:.8s}
# @keyframes beat{to{transform:scaleY(.35)}}@media(prefers-reduced-motion:reduce){.wave i{animation:none}}
# #tool{margin-top:16px!important}
# .hero{background:linear-gradient(#fff,#eef0fb)!important;color:#17163b!important;padding:28px 14px 8px!important}
# .hero h1{color:#17163b;font-size:clamp(1.8rem,4vw,2.8rem);max-width:900px;margin-bottom:8px}.free{color:#3730c9!important;font-size:clamp(1.05rem,2.5vw,1.3rem)!important;margin-bottom:12px}
# .chips span{background:#fff;color:#3730c9;border:1px solid #c9c6ff}.hero .wave{display:none!important}
# @media(max-width:600px){.hero{padding:22px 16px 4px!important}.hero h1{font-size:2.05rem;line-height:1.1;margin-bottom:12px}.hero h1 em{display:block;font-style:normal;color:#3730c9}
# .free{color:#44436b!important;font-size:.95rem!important;font-weight:600}.chips{display:none}#tool{margin-top:6px!important;padding:12px!important}#drop{padding:22px 10px!important}}
# .hero h1 em{font-style:normal;color:#3730c9}
# </style>"""
# def cards(items):
#     return '<div class="grid services">' + ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in items) + '</div>'
# FAQ = [('Is it really free?', 'Yes. There is no payment, signup or watermark.'),
#  ('Is my video uploaded?', 'Not for conversion. It happens in your browser. Audio is sent to a server only if you ask for a transcript.'),
#  ('Which videos work?', 'Common files such as MP4, MOV, MKV and WEBM. A damaged or unusual file may fail.'),
#  ('How large can my video be?', 'Up to 500 MB. Phones have less memory, so very large files may fail on them.'),
#  ('Why is the first conversion slow?', 'Your browser first downloads the converter, about 30 MB. Mobile data charges may apply.'),
#  ('Where is my download?', 'Usually in your Downloads folder. On iPhone, look in the Files app under Downloads.'),
#  ('Which format should I choose?', 'MP3 for most uses, M4A for a smaller modern file, WAV for editing.'),
#  ('Can I get a transcript?', 'Choose For transcription, convert, then press Get transcript when that service is available. Check the text for mistakes.')]
# MORE = '''<h2>Extract audio from any everyday video</h2>
# <p>A video file holds pictures and sound together. When you only need the sound, such as a lecture you want to hear on the bus, an interview you need to type up, or a recording of your own practice session, the picture just takes up space. ClipToAudio reads the audio from your video and saves it as a separate file that is usually far smaller.</p>
# <p>Common video types include MP4 from most phones and cameras, MOV from iPhone, MKV from screen recorders, WEBM from web recordings and AVI from older devices. A file can use an unusual codec inside a familiar type, so if one fails, the page shows a message.</p>
# <h2>MP3, M4A or WAV?</h2>
# <h3>MP3</h3><p>The safest choice. It plays on nearly every phone, computer, car stereo and speaker. We save it at 192 kbps, which suits speech and everyday music listening.</p>
# <h3>M4A</h3><p>A modern compressed format that works well on phones and tablets. Choose it if your player supports it and you like efficient files.</p>
# <h3>WAV</h3><p>Uncompressed audio for editing software. Files are large, about 10 MB per minute for typical stereo sound. Converting to WAV cannot restore detail that the video already lost.</p>
# <h2>Who uses a video to audio converter?</h2>
# <p><b>Students</b> can revise recorded lectures by listening. <b>Podcasters</b> can take the sound from a filmed interview. <b>Musicians</b> can review a rehearsal without watching it. <b>Teams</b> can keep the audio of a meeting they have permission to record.</p>
# <h2>Tips for better audio</h2>
# <p>The result can only be as good as the sound in the video. Record close to the speaker, avoid wind and background music, and keep the original file until you have checked the audio. For long videos, use a computer, choose MP3 or M4A and close other tabs.</p>
# <h2>Privacy and fair use</h2>
# <p>Conversion runs inside your browser, so your video is not uploaded to create the audio. Only convert videos you made or have permission to use. See our <a href="/privacy/">privacy policy</a> and <a href="/terms/">terms</a>.</p>'''
# HOME = '<h2>Our free tools</h2><div class="grid services">' + ''.join(f'<a href="{u}">{n}</a>' for u, n in [('/', 'Video to audio converter'), ('/mp4-to-mp3/', 'MP4 to MP3 converter'), ('/mov-to-mp3/', 'MOV to MP3 converter'), ('/audio-for-transcription/', 'Video transcription audio'), ('/extract-audio-from-large-video/', 'Large video audio extractor')]) + '</div>' + \
#  '<h2>How to convert video to audio</h2>' + cards([('1. Choose your video', 'Tap the box and pick a file from your gallery, downloads or files.'), ('2. Choose a format', 'MP3, M4A, WAV or transcription audio.'), ('3. Convert', 'Keep this page open while the progress bar runs.'), ('4. Download', 'Listen to the result, then save it to your device.')]) + \
#  '<h2>Why use ClipToAudio</h2>' + cards([('Free', 'No fees, signup or watermark.'), ('Private conversion', 'Your video stays on your device while it is converted.'), ('Any modern device', 'Works in the browser, with nothing to install.'), ('Made for long talks', 'Transcription audio is split into 40 minute parts.')]) + \
#  '<h2>Video transcription</h2><p>Turn a lecture or interview into text: pick <b>For transcription</b> above, convert, then request a transcript. <a href="/guides/transcribe-lecture-video/">Read the step by step guide</a>.</p>' + \
#  MORE + '<h2>Frequently asked questions</h2>' + ''.join(f'<details class="q"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
# GUIDES = {
#  'extract-audio-on-android': ('How to Extract Audio from a Video on Android', '<p>Open ClipToAudio in your browser and tap the upload box. Choose your video from the gallery or file manager. If a video is missing, open the file manager option and look in Downloads or the folder of the app that saved it.</p><h2>Convert and save</h2><p>Pick MP3, press Convert and keep the screen on. When the download button appears, tap it. The audio is normally saved in Downloads.</p><h2>If it fails</h2><p>Close other apps and try a shorter or smaller video, or use a computer.</p>'),
#  'extract-audio-on-iphone': ('How to Extract Audio from a Video on iPhone', '<p>Open ClipToAudio in Safari and tap the upload box. Choose Photo Library for a camera video, or Choose File for one saved in Files.</p><h2>Convert and save</h2><p>Pick MP3 or M4A and press Convert. Stay on the page until it finishes, then tap Download. Find the audio in the Files app under Downloads.</p><h2>Long videos</h2><p>Picking a long video can take a while before the page responds. A computer is better for very large recordings.</p>'),
#  'transcribe-lecture-video': ('How to Turn a Lecture Video into Text', '<p>Ask permission before recording or sharing a lecture. Choose the video, select For transcription and press Convert. Long recordings are split into 40 minute parts.</p><h2>Get the text</h2><p>Press Get transcript under each part when the service is available, then download TXT for notes or SRT for subtitles. SRT times start at zero in each part.</p><h2>Check it</h2><p>Compare names, numbers and technical terms with your notes. Noise and music reduce accuracy.</p>')}
# base = open('site/guides/mp3-m4a-wav/index.html', encoding='utf-8').read()
# for slug, (title, body) in GUIDES.items():
#     h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', base, flags=re.S)
#     h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', h)
#     h = re.sub(r'((?:name="description"|property="og:description"|property="og:title") content=")[^"]*', lambda m: m[1] + title, h)
#     h = h.replace('/guides/mp3-m4a-wav/', f'/guides/{slug}/')
#     h = re.sub(r'<h1>.*?</h1>', f'<h1>{title}</h1>', h)
#     h = re.sub(r'<main>.*?</main>', lambda m: f'<main>{body}<p><a href="/">Open the converter</a></p></main>', h, flags=re.S)
#     import os; os.makedirs(f'site/guides/{slug}', exist_ok=True)
#     open(f'site/guides/{slug}/index.html', 'w', encoding='utf-8').write(h)
# urls = []
# for path in glob.glob('site/**/index.html', recursive=True):
#     h = open(path, encoding='utf-8').read()
#     url = re.search(r'rel="canonical" href="(.*?)"', h)[1]; urls.append(url)
#     if url.rstrip('/') == SITE.rstrip('/'):
#         h = re.sub(r'<h2>.*</main>', lambda m: HOME + '</main>', h, count=1, flags=re.S)
#         h = re.sub(r'<h1>.*?</h1>', '<h1>Video to Audio <em>Converter</em></h1><p class="free">100% Free. No Signup. No Watermark.</p><div class="chips"><span>MP3, M4A, WAV</span><span>Works on phones</span><span>Nothing to install</span></div>', h)
#     if url.endswith('/guides/'):
#         h = h.replace('</main>', ''.join(f'<p><a href="/guides/{s}/">{t}</a></p>' for s, (t, b) in GUIDES.items()) + '</main>')
#     h = h.replace('accept="video/*,.mkv" ', '').replace('<header>', CSS + '<header>', 1)
#     open(path, 'w', encoding='utf-8').write(h)
# open('site/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>')
# print('Polish done:', len(urls), 'pages')


# Phone fixes, clearer headline, home page content and extra guides
# import glob, json, re
# SITE = re.search(r'^SITE="(.*?)"', open('build.py', encoding='utf-8').read(), re.M)[1]
# CSS = """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap"><style>
# body,h1,h2,h3,.logo,button{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important}h1{font-weight:800;letter-spacing:-.03em}
# .sub{display:none}.free{font-size:clamp(1.15rem,4.5vw,1.5rem);font-weight:800;color:var(--brand);margin:0 0 8px}
# .chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}.chips span{background:#dcf5e6;color:#0a5c36;border-radius:99px;padding:5px 14px;font-weight:600;font-size:.9rem}
# #p,#pct{display:none!important}#bar{width:100%;height:18px;accent-color:var(--brand)}#label{display:block;font-weight:800;font-size:1.15rem}#out audio{width:100%}
# details.q{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:10px 0}details.q summary{font-weight:600;cursor:pointer}
# @media(max-width:800px){.links.open{text-align:left!important;align-items:flex-start!important}#auth{justify-content:flex-start!important}}
# .hero{background:radial-gradient(circle at 15% 10%,#8b5cf6 0,transparent 45%),radial-gradient(circle at 90% 20%,#0ea5b7 0,transparent 45%),#17144d!important;color:#fff!important;padding:40px 14px 34px!important}
# .hero h1{color:#fff}.free{color:#ffd23f!important}.chips span{background:#ffffff1f;color:#fff;border:1px solid #ffffff40}
# .hero .wave{display:flex!important;margin-top:18px}.wave i{animation:beat 1.2s ease-in-out infinite alternate}.wave i:nth-child(3n){animation-delay:.4s}.wave i:nth-child(3n+1){animation-delay:.8s}
# @keyframes beat{to{transform:scaleY(.35)}}@media(prefers-reduced-motion:reduce){.wave i{animation:none}}
# #tool{margin-top:16px!important}
# .hero{background:linear-gradient(#fff,#eef0fb)!important;color:#17163b!important;padding:28px 14px 8px!important}
# .hero h1{color:#17163b;font-size:clamp(1.8rem,4vw,2.8rem);max-width:900px;margin-bottom:8px}.free{color:#3730c9!important;font-size:clamp(1.05rem,2.5vw,1.3rem)!important;margin-bottom:12px}
# .chips span{background:#fff;color:#3730c9;border:1px solid #c9c6ff}.hero .wave{display:none!important}
# @media(max-width:600px){.hero{padding:22px 16px 4px!important}.hero h1{font-size:2.05rem;line-height:1.1;margin-bottom:12px}.hero h1 em{display:block;font-style:normal;color:#3730c9}
# .free{color:#44436b!important;font-size:.95rem!important;font-weight:600}.chips{display:none}#tool{margin-top:6px!important;padding:12px!important}#drop{padding:22px 10px!important}}
# .hero h1 em{font-style:normal;color:#3730c9}
# .eyebrow{margin:0 0 6px;font-size:.72rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#6a68a0}
# .hero .wave{display:flex!important;height:48px!important;gap:6px;zoom:.6;margin:10px 0 0;transform:none!important;opacity:1}
# .hero .wave i{width:6px;background:#3730c9}
# @media(max-width:600px){#tool{margin-top:4px!important}}
# </style>"""
# def cards(items):
#     return '<div class="grid services">' + ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in items) + '</div>'
# FAQ = [('Is it really free?', 'Yes. There is no payment, signup or watermark.'),
#  ('Is my video uploaded?', 'Not for conversion. It happens in your browser. Audio is sent to a server only if you ask for a transcript.'),
#  ('Which videos work?', 'Common files such as MP4, MOV, MKV and WEBM. A damaged or unusual file may fail.'),
#  ('How large can my video be?', 'Up to 500 MB. Phones have less memory, so very large files may fail on them.'),
#  ('Why is the first conversion slow?', 'Your browser first downloads the converter, about 30 MB. Mobile data charges may apply.'),
#  ('Where is my download?', 'Usually in your Downloads folder. On iPhone, look in the Files app under Downloads.'),
#  ('Which format should I choose?', 'MP3 for most uses, M4A for a smaller modern file, WAV for editing.'),
#  ('Can I get a transcript?', 'Choose For transcription, convert, then press Get transcript when that service is available. Check the text for mistakes.')]
# MORE = '''<h2>Extract audio from any everyday video</h2>
# <p>A video file holds pictures and sound together. When you only need the sound, such as a lecture you want to hear on the bus, an interview you need to type up, or a recording of your own practice session, the picture just takes up space. ClipToAudio reads the audio from your video and saves it as a separate file that is usually far smaller.</p>
# <p>Common video types include MP4 from most phones and cameras, MOV from iPhone, MKV from screen recorders, WEBM from web recordings and AVI from older devices. A file can use an unusual codec inside a familiar type, so if one fails, the page shows a message.</p>
# <h2>MP3, M4A or WAV?</h2>
# <h3>MP3</h3><p>The safest choice. It plays on nearly every phone, computer, car stereo and speaker. We save it at 192 kbps, which suits speech and everyday music listening.</p>
# <h3>M4A</h3><p>A modern compressed format that works well on phones and tablets. Choose it if your player supports it and you like efficient files.</p>
# <h3>WAV</h3><p>Uncompressed audio for editing software. Files are large, about 10 MB per minute for typical stereo sound. Converting to WAV cannot restore detail that the video already lost.</p>
# <h2>Who uses a video to audio converter?</h2>
# <p><b>Students</b> can revise recorded lectures by listening. <b>Podcasters</b> can take the sound from a filmed interview. <b>Musicians</b> can review a rehearsal without watching it. <b>Teams</b> can keep the audio of a meeting they have permission to record.</p>
# <h2>Tips for better audio</h2>
# <p>The result can only be as good as the sound in the video. Record close to the speaker, avoid wind and background music, and keep the original file until you have checked the audio. For long videos, use a computer, choose MP3 or M4A and close other tabs.</p>
# <h2>Privacy and fair use</h2>
# <p>Conversion runs inside your browser, so your video is not uploaded to create the audio. Only convert videos you made or have permission to use. See our <a href="/privacy/">privacy policy</a> and <a href="/terms/">terms</a>.</p>'''
# HOME = '<h2>Our free tools</h2><div class="grid services">' + ''.join(f'<a href="{u}">{n}</a>' for u, n in [('/', 'Video to audio converter'), ('/mp4-to-mp3/', 'MP4 to MP3 converter'), ('/mov-to-mp3/', 'MOV to MP3 converter'), ('/audio-for-transcription/', 'Video transcription audio'), ('/extract-audio-from-large-video/', 'Large video audio extractor')]) + '</div>' + \
#  '<h2>How to convert video to audio</h2>' + cards([('1. Choose your video', 'Tap the box and pick a file from your gallery, downloads or files.'), ('2. Choose a format', 'MP3, M4A, WAV or transcription audio.'), ('3. Convert', 'Keep this page open while the progress bar runs.'), ('4. Download', 'Listen to the result, then save it to your device.')]) + \
#  '<h2>Why use ClipToAudio</h2>' + cards([('Free', 'No fees, signup or watermark.'), ('Private conversion', 'Your video stays on your device while it is converted.'), ('Any modern device', 'Works in the browser, with nothing to install.'), ('Made for long talks', 'Transcription audio is split into 40 minute parts.')]) + \
#  '<h2>Video transcription</h2><p>Turn a lecture or interview into text: pick <b>For transcription</b> above, convert, then request a transcript. <a href="/guides/transcribe-lecture-video/">Read the step by step guide</a>.</p>' + \
#  MORE + '<h2>Frequently asked questions</h2>' + ''.join(f'<details class="q"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
# GUIDES = {
#  'extract-audio-on-android': ('How to Extract Audio from a Video on Android', '<p>Open ClipToAudio in your browser and tap the upload box. Choose your video from the gallery or file manager. If a video is missing, open the file manager option and look in Downloads or the folder of the app that saved it.</p><h2>Convert and save</h2><p>Pick MP3, press Convert and keep the screen on. When the download button appears, tap it. The audio is normally saved in Downloads.</p><h2>If it fails</h2><p>Close other apps and try a shorter or smaller video, or use a computer.</p>'),
#  'extract-audio-on-iphone': ('How to Extract Audio from a Video on iPhone', '<p>Open ClipToAudio in Safari and tap the upload box. Choose Photo Library for a camera video, or Choose File for one saved in Files.</p><h2>Convert and save</h2><p>Pick MP3 or M4A and press Convert. Stay on the page until it finishes, then tap Download. Find the audio in the Files app under Downloads.</p><h2>Long videos</h2><p>Picking a long video can take a while before the page responds. A computer is better for very large recordings.</p>'),
#  'transcribe-lecture-video': ('How to Turn a Lecture Video into Text', '<p>Ask permission before recording or sharing a lecture. Choose the video, select For transcription and press Convert. Long recordings are split into 40 minute parts.</p><h2>Get the text</h2><p>Press Get transcript under each part when the service is available, then download TXT for notes or SRT for subtitles. SRT times start at zero in each part.</p><h2>Check it</h2><p>Compare names, numbers and technical terms with your notes. Noise and music reduce accuracy.</p>')}
# base = open('site/guides/mp3-m4a-wav/index.html', encoding='utf-8').read()
# for slug, (title, body) in GUIDES.items():
#     h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', base, flags=re.S)
#     h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', h)
#     h = re.sub(r'((?:name="description"|property="og:description"|property="og:title") content=")[^"]*', lambda m: m[1] + title, h)
#     h = h.replace('/guides/mp3-m4a-wav/', f'/guides/{slug}/')
#     h = re.sub(r'<h1>.*?</h1>', f'<h1>{title}</h1>', h)
#     h = re.sub(r'<main>.*?</main>', lambda m: f'<main>{body}<p><a href="/">Open the converter</a></p></main>', h, flags=re.S)
#     import os; os.makedirs(f'site/guides/{slug}', exist_ok=True)
#     open(f'site/guides/{slug}/index.html', 'w', encoding='utf-8').write(h)
# urls = []
# for path in glob.glob('site/**/index.html', recursive=True):
#     h = open(path, encoding='utf-8').read()
#     url = re.search(r'rel="canonical" href="(.*?)"', h)[1]; urls.append(url)
#     if url.rstrip('/') == SITE.rstrip('/'):
#         h = re.sub(r'<h2>.*</main>', lambda m: HOME + '</main>', h, count=1, flags=re.S)
#         h = re.sub(r'<h1>.*?</h1>', '<p class="eyebrow">Professional audio extraction</p><h1>Video to Audio <em>Converter</em></h1><p class="free">100% Free. No Signup. No Watermark.</p><div class="chips"><span>MP3, M4A, WAV</span><span>Works on phones</span><span>Nothing to install</span></div>', h)
#     if url.endswith('/guides/'):
#         h = h.replace('</main>', ''.join(f'<p><a href="/guides/{s}/">{t}</a></p>' for s, (t, b) in GUIDES.items()) + '</main>')
#     h = h.replace('accept="video/*,.mkv" ', '').replace('<header>', CSS + '<header>', 1)
#     open(path, 'w', encoding='utf-8').write(h)
# open('site/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>')
# print('Polish done:', len(urls), 'pages')


# Phone fixes, clearer headline, home page content and extra guides
# import glob, json, re
# SITE = re.search(r'^SITE="(.*?)"', open('build.py', encoding='utf-8').read(), re.M)[1]
# CSS = """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap"><style>
# body,h1,h2,h3,.logo,button{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important}h1{font-weight:800;letter-spacing:-.03em}
# .sub{display:none}.free{font-size:clamp(1.15rem,4.5vw,1.5rem);font-weight:800;color:var(--brand);margin:0 0 8px}
# .chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}.chips span{background:#dcf5e6;color:#0a5c36;border-radius:99px;padding:5px 14px;font-weight:600;font-size:.9rem}
# #p,#pct{display:none!important}#bar{width:100%;height:18px;accent-color:var(--brand)}#label{display:block;font-weight:800;font-size:1.15rem}#out audio{width:100%}
# details.q{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:10px 0}details.q summary{font-weight:600;cursor:pointer}
# @media(max-width:800px){.links.open{text-align:left!important;align-items:flex-start!important}#auth{justify-content:flex-start!important}}
# .hero{background:radial-gradient(circle at 15% 10%,#8b5cf6 0,transparent 45%),radial-gradient(circle at 90% 20%,#0ea5b7 0,transparent 45%),#17144d!important;color:#fff!important;padding:40px 14px 34px!important}
# .hero h1{color:#fff}.free{color:#ffd23f!important}.chips span{background:#ffffff1f;color:#fff;border:1px solid #ffffff40}
# .hero .wave{display:flex!important;margin-top:18px}.wave i{animation:beat 1.2s ease-in-out infinite alternate}.wave i:nth-child(3n){animation-delay:.4s}.wave i:nth-child(3n+1){animation-delay:.8s}
# @keyframes beat{to{transform:scaleY(.35)}}@media(prefers-reduced-motion:reduce){.wave i{animation:none}}
# #tool{margin-top:16px!important}
# .hero{background:linear-gradient(#fff,#eef0fb)!important;color:#17163b!important;padding:28px 14px 8px!important}
# .hero h1{color:#17163b;font-size:clamp(1.8rem,4vw,2.8rem);max-width:900px;margin-bottom:8px}.free{color:#3730c9!important;font-size:clamp(1.05rem,2.5vw,1.3rem)!important;margin-bottom:12px}
# .chips span{background:#fff;color:#3730c9;border:1px solid #c9c6ff}.hero .wave{display:none!important}
# @media(max-width:600px){.hero{padding:22px 16px 4px!important}.hero h1{font-size:2.05rem;line-height:1.1;margin-bottom:12px}.hero h1 em{display:block;font-style:normal;color:#3730c9}
# .free{color:#44436b!important;font-size:.95rem!important;font-weight:600}.chips{display:none}#tool{margin-top:6px!important;padding:12px!important}#drop{padding:22px 10px!important}}
# .hero h1 em{font-style:normal;color:#3730c9}
# .eyebrow{margin:0 0 6px;font-size:.72rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#6a68a0}
# .hero .wave{display:flex!important;height:48px!important;gap:6px;zoom:.6;margin:10px 0 0;transform:none!important;opacity:1}
# .hero .wave i{width:6px;background:#3730c9}
# @media(max-width:600px){#tool{margin-top:4px!important}}
# .tabs{display:none}@media(max-width:800px){.tabs{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:8px 14px;background:var(--card);border-bottom:1px solid var(--line)}
# .tabs a{text-align:center;text-decoration:none;font-weight:800;font-size:.95rem;padding:10px;border-radius:10px;color:var(--ink);background:var(--bg)}
# .tabs a[aria-current]{background:var(--brand);color:var(--on)}
# .links a[href="/"],.links a[href="/audio-for-transcription/"]{display:none}}
# </style>"""
# def cards(items):
#     return '<div class="grid services">' + ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in items) + '</div>'
# FAQ = [('Is it really free?', 'Yes. There is no payment, signup or watermark.'),
#  ('Is my video uploaded?', 'Not for conversion. It happens in your browser. Audio is sent to a server only if you ask for a transcript.'),
#  ('Which videos work?', 'Common files such as MP4, MOV, MKV and WEBM. A damaged or unusual file may fail.'),
#  ('How large can my video be?', 'Up to 500 MB. Phones have less memory, so very large files may fail on them.'),
#  ('Why is the first conversion slow?', 'Your browser first downloads the converter, about 30 MB. Mobile data charges may apply.'),
#  ('Where is my download?', 'Usually in your Downloads folder. On iPhone, look in the Files app under Downloads.'),
#  ('Which format should I choose?', 'MP3 for most uses, M4A for a smaller modern file, WAV for editing.'),
#  ('Can I get a transcript?', 'Choose For transcription, convert, then press Get transcript when that service is available. Check the text for mistakes.')]
# MORE = '''<h2>Extract audio from any everyday video</h2>
# <p>A video file holds pictures and sound together. When you only need the sound, such as a lecture you want to hear on the bus, an interview you need to type up, or a recording of your own practice session, the picture just takes up space. ClipToAudio reads the audio from your video and saves it as a separate file that is usually far smaller.</p>
# <p>Common video types include MP4 from most phones and cameras, MOV from iPhone, MKV from screen recorders, WEBM from web recordings and AVI from older devices. A file can use an unusual codec inside a familiar type, so if one fails, the page shows a message.</p>
# <h2>MP3, M4A or WAV?</h2>
# <h3>MP3</h3><p>The safest choice. It plays on nearly every phone, computer, car stereo and speaker. We save it at 192 kbps, which suits speech and everyday music listening.</p>
# <h3>M4A</h3><p>A modern compressed format that works well on phones and tablets. Choose it if your player supports it and you like efficient files.</p>
# <h3>WAV</h3><p>Uncompressed audio for editing software. Files are large, about 10 MB per minute for typical stereo sound. Converting to WAV cannot restore detail that the video already lost.</p>
# <h2>Who uses a video to audio converter?</h2>
# <p><b>Students</b> can revise recorded lectures by listening. <b>Podcasters</b> can take the sound from a filmed interview. <b>Musicians</b> can review a rehearsal without watching it. <b>Teams</b> can keep the audio of a meeting they have permission to record.</p>
# <h2>Tips for better audio</h2>
# <p>The result can only be as good as the sound in the video. Record close to the speaker, avoid wind and background music, and keep the original file until you have checked the audio. For long videos, use a computer, choose MP3 or M4A and close other tabs.</p>
# <h2>Privacy and fair use</h2>
# <p>Conversion runs inside your browser, so your video is not uploaded to create the audio. Only convert videos you made or have permission to use. See our <a href="/privacy/">privacy policy</a> and <a href="/terms/">terms</a>.</p>'''
# HOME = '<h2>Our free tools</h2><div class="grid services">' + ''.join(f'<a href="{u}">{n}</a>' for u, n in [('/', 'Video to audio converter'), ('/mp4-to-mp3/', 'MP4 to MP3 converter'), ('/mov-to-mp3/', 'MOV to MP3 converter'), ('/audio-for-transcription/', 'Video transcription audio'), ('/extract-audio-from-large-video/', 'Large video audio extractor')]) + '</div>' + \
#  '<h2>How to convert video to audio</h2>' + cards([('1. Choose your video', 'Tap the box and pick a file from your gallery, downloads or files.'), ('2. Choose a format', 'MP3, M4A, WAV or transcription audio.'), ('3. Convert', 'Keep this page open while the progress bar runs.'), ('4. Download', 'Listen to the result, then save it to your device.')]) + \
#  '<h2>Why use ClipToAudio</h2>' + cards([('Free', 'No fees, signup or watermark.'), ('Private conversion', 'Your video stays on your device while it is converted.'), ('Any modern device', 'Works in the browser, with nothing to install.'), ('Made for long talks', 'Transcription audio is split into 40 minute parts.')]) + \
#  '<h2>Video transcription</h2><p>Turn a lecture or interview into text: pick <b>For transcription</b> above, convert, then request a transcript. <a href="/guides/transcribe-lecture-video/">Read the step by step guide</a>.</p>' + \
#  MORE + '<h2>Frequently asked questions</h2>' + ''.join(f'<details class="q"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
# GUIDES = {
#  'extract-audio-on-android': ('How to Extract Audio from a Video on Android', '<p>Open ClipToAudio in your browser and tap the upload box. Choose your video from the gallery or file manager. If a video is missing, open the file manager option and look in Downloads or the folder of the app that saved it.</p><h2>Convert and save</h2><p>Pick MP3, press Convert and keep the screen on. When the download button appears, tap it. The audio is normally saved in Downloads.</p><h2>If it fails</h2><p>Close other apps and try a shorter or smaller video, or use a computer.</p>'),
#  'extract-audio-on-iphone': ('How to Extract Audio from a Video on iPhone', '<p>Open ClipToAudio in Safari and tap the upload box. Choose Photo Library for a camera video, or Choose File for one saved in Files.</p><h2>Convert and save</h2><p>Pick MP3 or M4A and press Convert. Stay on the page until it finishes, then tap Download. Find the audio in the Files app under Downloads.</p><h2>Long videos</h2><p>Picking a long video can take a while before the page responds. A computer is better for very large recordings.</p>'),
#  'transcribe-lecture-video': ('How to Turn a Lecture Video into Text', '<p>Ask permission before recording or sharing a lecture. Choose the video, select For transcription and press Convert. Long recordings are split into 40 minute parts.</p><h2>Get the text</h2><p>Press Get transcript under each part when the service is available, then download TXT for notes or SRT for subtitles. SRT times start at zero in each part.</p><h2>Check it</h2><p>Compare names, numbers and technical terms with your notes. Noise and music reduce accuracy.</p>')}
# base = open('site/guides/mp3-m4a-wav/index.html', encoding='utf-8').read()
# for slug, (title, body) in GUIDES.items():
#     h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', base, flags=re.S)
#     h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', h)
#     h = re.sub(r'((?:name="description"|property="og:description"|property="og:title") content=")[^"]*', lambda m: m[1] + title, h)
#     h = h.replace('/guides/mp3-m4a-wav/', f'/guides/{slug}/')
#     h = re.sub(r'<h1>.*?</h1>', f'<h1>{title}</h1>', h)
#     h = re.sub(r'<main>.*?</main>', lambda m: f'<main>{body}<p><a href="/">Open the converter</a></p></main>', h, flags=re.S)
#     import os; os.makedirs(f'site/guides/{slug}', exist_ok=True)
#     open(f'site/guides/{slug}/index.html', 'w', encoding='utf-8').write(h)
# urls = []
# for path in glob.glob('site/**/index.html', recursive=True):
#     h = open(path, encoding='utf-8').read()
#     url = re.search(r'rel="canonical" href="(.*?)"', h)[1]; urls.append(url)
#     if url.rstrip('/') == SITE.rstrip('/'):
#         h = re.sub(r'<h2>.*</main>', lambda m: HOME + '</main>', h, count=1, flags=re.S)
#         h = re.sub(r'<h1>.*?</h1>', '<p class="eyebrow">Professional audio extraction</p><h1>Video to Audio <em>Converter</em></h1><p class="free">100% Free. No Signup. No Watermark.</p><div class="chips"><span>MP3, M4A, WAV</span><span>Works on phones</span><span>Nothing to install</span></div>', h)
#     if url.endswith('/guides/'):
#         h = h.replace('</main>', ''.join(f'<p><a href="/guides/{s}/">{t}</a></p>' for s, (t, b) in GUIDES.items()) + '</main>')
#     tab = lambda u, n: f'<a href="{u}"' + (' aria-current="page"' if url.rstrip('/') == SITE.rstrip('/') + u.rstrip('/') else '') + f'>{n}</a>'
#     h = h.replace('</header>', '</header><nav class="tabs" aria-label="Tools">' + tab('/', 'Converter') + tab('/audio-for-transcription/', 'Transcription') + '</nav>', 1)
#     h = h.replace('accept="video/*,.mkv" ', '').replace('<header>', CSS + '<header>', 1)
#     open(path, 'w', encoding='utf-8').write(h)
# open('site/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>')
# print('Polish done:', len(urls), 'pages')






# Phone fixes, clearer headline, home page content and extra guides
import glob, json, re
SITE = re.search(r'^SITE="(.*?)"', open('build.py', encoding='utf-8').read(), re.M)[1]
CSS = """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap"><style>
body,h1,h2,h3,.logo,button{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important}h1{font-weight:800;letter-spacing:-.03em}
.sub{display:none}.free{font-size:clamp(1.15rem,4.5vw,1.5rem);font-weight:800;color:var(--brand);margin:0 0 8px}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}.chips span{background:#dcf5e6;color:#0a5c36;border-radius:99px;padding:5px 14px;font-weight:600;font-size:.9rem}
#p,#pct{display:none!important}#bar{width:100%;height:18px;accent-color:var(--brand)}#label{display:block;font-weight:800;font-size:1.15rem}#out audio{width:100%}
details.q{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:10px 0}details.q summary{font-weight:600;cursor:pointer}
@media(max-width:800px){.links.open{text-align:left!important;align-items:flex-start!important}#auth{justify-content:flex-start!important}}
.hero{background:radial-gradient(circle at 15% 10%,#8b5cf6 0,transparent 45%),radial-gradient(circle at 90% 20%,#0ea5b7 0,transparent 45%),#17144d!important;color:#fff!important;padding:40px 14px 34px!important}
.hero h1{color:#fff}.free{color:#ffd23f!important}.chips span{background:#ffffff1f;color:#fff;border:1px solid #ffffff40}
.hero .wave{display:flex!important;margin-top:18px}.wave i{animation:beat 1.2s ease-in-out infinite alternate}.wave i:nth-child(3n){animation-delay:.4s}.wave i:nth-child(3n+1){animation-delay:.8s}
@keyframes beat{to{transform:scaleY(.35)}}@media(prefers-reduced-motion:reduce){.wave i{animation:none}}
#tool{margin-top:16px!important}
.hero{background:linear-gradient(#fff,#eef0fb)!important;color:#17163b!important;padding:28px 14px 8px!important}
.hero h1{color:#17163b;font-size:clamp(1.8rem,4vw,2.8rem);max-width:900px;margin-bottom:8px}.free{color:#3730c9!important;font-size:clamp(1.05rem,2.5vw,1.3rem)!important;margin-bottom:12px}
.chips span{background:#fff;color:#3730c9;border:1px solid #c9c6ff}.hero .wave{display:none!important}
@media(max-width:600px){.hero{padding:22px 16px 4px!important}.hero h1{font-size:2.05rem;line-height:1.1;margin-bottom:12px}.hero h1 em{display:block;font-style:normal;color:#3730c9}
.free{color:#44436b!important;font-size:.95rem!important;font-weight:600}.chips{display:none}#tool{margin-top:6px!important;padding:12px!important}#drop{padding:22px 10px!important}}
.hero h1 em{font-style:normal;color:#3730c9}
.eyebrow{margin:0 0 6px;font-size:.72rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#6a68a0}
.hero .wave{display:flex!important;height:48px!important;gap:6px;zoom:.6;margin:10px 0 0;transform:none!important;opacity:1}
.hero .wave i{width:6px;background:#3730c9}
@media(max-width:600px){#tool{margin-top:4px!important}}
.tabs{display:none}@media(max-width:800px){.tabs{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:8px 14px;background:var(--card);border-bottom:1px solid var(--line)}
.tabs a{text-align:center;text-decoration:none;font-weight:800;font-size:.95rem;padding:10px;border-radius:10px;color:var(--ink);background:var(--bg)}
.tabs a[aria-current]{background:var(--brand);color:var(--on)}
.links a[href="/"],.links a[href="/audio-for-transcription/"]{display:none}}
</style>"""
def cards(items):
    return '<div class="grid services">' + ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in items) + '</div>'
FAQ = [('Is it really free?', 'Yes. There is no payment, signup or watermark.'),
 ('Is my video uploaded?', 'Not for conversion. It happens in your browser. Audio is sent to a server only if you ask for a transcript.'),
 ('Which videos work?', 'Common files such as MP4, MOV, MKV and WEBM. A damaged or unusual file may fail.'),
 ('How large can my video be?', 'Up to 500 MB. Phones have less memory, so very large files may fail on them.'),
 ('Why is the first conversion slow?', 'Your browser first downloads the converter, about 30 MB. Mobile data charges may apply.'),
 ('Where is my download?', 'Usually in your Downloads folder. On iPhone, look in the Files app under Downloads.'),
 ('Which format should I choose?', 'MP3 for most uses, M4A for a smaller modern file, WAV for editing.'),
 ('Can I get a transcript?', 'Choose For transcription, convert, then press Get transcript when that service is available. Check the text for mistakes.')]
MORE = '''<h2>Extract audio from any everyday video</h2>
<p>A video file holds pictures and sound together. When you only need the sound, such as a lecture you want to hear on the bus, an interview you need to type up, or a recording of your own practice session, the picture just takes up space. ClipToAudio reads the audio from your video and saves it as a separate file that is usually far smaller.</p>
<p>Common video types include MP4 from most phones and cameras, MOV from iPhone, MKV from screen recorders, WEBM from web recordings and AVI from older devices. A file can use an unusual codec inside a familiar type, so if one fails, the page shows a message.</p>
<h2>MP3, M4A or WAV?</h2>
<h3>MP3</h3><p>The safest choice. It plays on nearly every phone, computer, car stereo and speaker. We save it at 192 kbps, which suits speech and everyday music listening.</p>
<h3>M4A</h3><p>A modern compressed format that works well on phones and tablets. Choose it if your player supports it and you like efficient files.</p>
<h3>WAV</h3><p>Uncompressed audio for editing software. Files are large, about 10 MB per minute for typical stereo sound. Converting to WAV cannot restore detail that the video already lost.</p>
<h2>Who uses a video to audio converter?</h2>
<p><b>Students</b> can revise recorded lectures by listening. <b>Podcasters</b> can take the sound from a filmed interview. <b>Musicians</b> can review a rehearsal without watching it. <b>Teams</b> can keep the audio of a meeting they have permission to record.</p>
<h2>Tips for better audio</h2>
<p>The result can only be as good as the sound in the video. Record close to the speaker, avoid wind and background music, and keep the original file until you have checked the audio. For long videos, use a computer, choose MP3 or M4A and close other tabs.</p>
<h2>Privacy and fair use</h2>
<p>Conversion runs inside your browser, so your video is not uploaded to create the audio. Only convert videos you made or have permission to use. See our <a href="/privacy/">privacy policy</a> and <a href="/terms/">terms</a>.</p>'''
HOME = '<h2>Our free tools</h2><div class="grid services">' + ''.join(f'<a href="{u}">{n}</a>' for u, n in [('/', 'Video to audio converter'), ('/mp4-to-mp3/', 'MP4 to MP3 converter'), ('/mov-to-mp3/', 'MOV to MP3 converter'), ('/audio-for-transcription/', 'Video transcription audio'), ('/extract-audio-from-large-video/', 'Large video audio extractor')]) + '</div>' + \
 '<h2>How to convert video to audio</h2>' + cards([('1. Choose your video', 'Tap the box and pick a file from your gallery, downloads or files.'), ('2. Choose a format', 'MP3, M4A, WAV or transcription audio.'), ('3. Convert', 'Keep this page open while the progress bar runs.'), ('4. Download', 'Listen to the result, then save it to your device.')]) + \
 '<h2>Why use ClipToAudio</h2>' + cards([('Free', 'No fees, signup or watermark.'), ('Private conversion', 'Your video stays on your device while it is converted.'), ('Any modern device', 'Works in the browser, with nothing to install.'), ('Made for long talks', 'Transcription audio is split into 40 minute parts.')]) + \
 '<h2>Video transcription</h2><p>Turn a lecture or interview into text: pick <b>For transcription</b> above, convert, then request a transcript. <a href="/guides/transcribe-lecture-video/">Read the step by step guide</a>.</p>' + \
 MORE + '<h2>Frequently asked questions</h2>' + ''.join(f'<details class="q"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
GUIDES = {
 'extract-audio-on-android': ('How to Extract Audio from a Video on Android', '<p>Open ClipToAudio in your browser and tap the upload box. Choose your video from the gallery or file manager. If a video is missing, open the file manager option and look in Downloads or the folder of the app that saved it.</p><h2>Convert and save</h2><p>Pick MP3, press Convert and keep the screen on. When the download button appears, tap it. The audio is normally saved in Downloads.</p><h2>If it fails</h2><p>Close other apps and try a shorter or smaller video, or use a computer.</p>'),
 'extract-audio-on-iphone': ('How to Extract Audio from a Video on iPhone', '<p>Open ClipToAudio in Safari and tap the upload box. Choose Photo Library for a camera video, or Choose File for one saved in Files.</p><h2>Convert and save</h2><p>Pick MP3 or M4A and press Convert. Stay on the page until it finishes, then tap Download. Find the audio in the Files app under Downloads.</p><h2>Long videos</h2><p>Picking a long video can take a while before the page responds. A computer is better for very large recordings.</p>'),
 'transcribe-lecture-video': ('How to Turn a Lecture Video into Text', '<p>Ask permission before recording or sharing a lecture. Choose the video, select For transcription and press Convert. Long recordings are split into 40 minute parts.</p><h2>Get the text</h2><p>Press Get transcript under each part when the service is available, then download TXT for notes or SRT for subtitles. SRT times start at zero in each part.</p><h2>Check it</h2><p>Compare names, numbers and technical terms with your notes. Noise and music reduce accuracy.</p>')}
base = open('site/guides/mp3-m4a-wav/index.html', encoding='utf-8').read()
for slug, (title, body) in GUIDES.items():
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', base, flags=re.S)
    h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', h)
    h = re.sub(r'((?:name="description"|property="og:description"|property="og:title") content=")[^"]*', lambda m: m[1] + title, h)
    h = h.replace('/guides/mp3-m4a-wav/', f'/guides/{slug}/')
    h = re.sub(r'<h1>.*?</h1>', f'<h1>{title}</h1>', h)
    h = re.sub(r'<main>.*?</main>', lambda m: f'<main>{body}<p><a href="/">Open the converter</a></p></main>', h, flags=re.S)
    import os; os.makedirs(f'site/guides/{slug}', exist_ok=True)
    open(f'site/guides/{slug}/index.html', 'w', encoding='utf-8').write(h)
urls = []
for path in glob.glob('site/**/index.html', recursive=True):
    h = open(path, encoding='utf-8').read()
    url = re.search(r'rel="canonical" href="(.*?)"', h)[1]; urls.append(url)
    if url.rstrip('/') == SITE.rstrip('/'):
        h = re.sub(r'<h2>.*</main>', lambda m: HOME + '</main>', h, count=1, flags=re.S)
        h = re.sub(r'<h1>.*?</h1>', '<p class="eyebrow">Professional audio extraction</p><h1>Video to Audio <em>Converter</em></h1><p class="free">100% Free. No Signup. No Watermark.</p><div class="chips"><span>MP3, M4A, WAV</span><span>Works on phones</span><span>Nothing to install</span></div>', h)
    if url.endswith('/guides/'):
        h = h.replace('</main>', ''.join(f'<p><a href="/guides/{s}/">{t}</a></p>' for s, (t, b) in GUIDES.items()) + '</main>')
    tab = lambda u, n: f'<a href="{u}"' + (' aria-current="page"' if url.rstrip('/') == SITE.rstrip('/') + u.rstrip('/') else '') + f'>{n}</a>'
    h = h.replace('</header>', '</header><nav class="tabs" aria-label="Tools">' + tab('/', 'Converter') + tab('/audio-for-transcription/', 'Transcription') + '</nav>', 1)
    year = __import__('datetime').date.today().year
    foot = lambda m: (m[0].replace('>About</a>', '>About us</a>').replace('>Contact</a>', '>Contact us</a>')
        .replace('</footer>', f'<p style="grid-column:1/-1;margin:0;padding-top:18px;border-top:1px solid #ffffff30;text-align:center;color:#c9c8f5;font-size:.9rem">&copy; {year} ClipToAudio. All rights reserved.</p></footer>'))
    h = re.sub(r'<footer>.*?</footer>', foot, h, flags=re.S).replace('Sound' + 'Lift', 'ClipToAudio')
    h = h.replace('accept="video/*,.mkv" ', '').replace('<header>', CSS + '<header>', 1)
    open(path, 'w', encoding='utf-8').write(h)
open('site/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>')
print('Polish done:', len(urls), 'pages')
