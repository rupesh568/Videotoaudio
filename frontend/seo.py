# Run after build.py and extras.py
import glob, json, os, re

PAGES = {
 '': ('Free video to audio converter for MP3, M4A and WAV. Your video stays on your device. No signup.', [
   ('Which format should I pick?', 'MP3 for listening and sharing, M4A for a modern compressed file, WAV for editing.'),
   ('Is my video uploaded?', 'No. Converting happens inside your browser.')]),
 'mp4-to-mp3': ('Convert MP4 to MP3 in your browser. No upload, no signup, no watermark.', [
   ('Will the MP3 sound better than the MP4?', 'No. Converting cannot add detail that the video did not have.'),
   ('Why is the first conversion slow?', 'The converter has to download before it can start.')]),
 'mov-to-mp3': ('Turn an iPhone MOV video into an MP3 without uploading it. Simple steps for iPhone and computer.', [
   ('Does it change my original video?', 'No. It only creates a new audio file.'),
   ('My long clip fails on iPhone. What now?', 'Try it on a computer, which usually has more free memory.')]),
 'audio-for-transcription': ('Extract small mono MP3 audio from lectures and interviews, split into parts ready for transcription.', [
   ('Why split the audio?', 'Smaller parts fit more upload limits and are quicker to retry.'),
   ('Should I check the transcript?', 'Yes. Automatic transcripts can get names, numbers and accents wrong.')]),
 'extract-audio-from-large-video': ('Extract audio from large videos up to 500 MB in your browser, with no upload wait.', [
   ('Why is there a size limit?', 'The browser holds the video in memory while it works.'),
   ('What if my file is over 500 MB?', 'Use a desktop program such as VLC, or cut the video into shorter parts first.')]),
}
ICON = "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='%230b6e69'/><path d='M8 13v6M13 8v16M19 11v10M24 14v4' stroke='white' stroke-width='3'/></svg>"
DROP = """<script>const t=document.getElementById('tool');
t.ondragover=e=>e.preventDefault();
t.ondrop=e=>{e.preventDefault();if(e.dataTransfer.files.length)document.getElementById('f').files=e.dataTransfer.files};</script>"""

for path in glob.glob('site/**/index.html', recursive=True):
    slug = os.path.dirname(os.path.relpath(path, 'site')).replace('\\', '/')
    h = open(path, encoding='utf-8').read()
    if 'rel="icon"' in h:
        continue
    title = re.search(r'<title>(.*?)</title>', h).group(1)
    url = re.search(r'rel="canonical" href="(.*?)"', h).group(1)
    head = f'<link rel="icon" href="{ICON}">'.replace("'", '%27')
    if slug in PAGES:
        desc, faq = PAGES[slug]
        h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', h)
        data = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': title, 'url': url,
                'description': desc, 'applicationCategory': 'MultimediaApplication', 'operatingSystem': 'Any',
                'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}
        head += (f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
                 f'<meta property="og:url" content="{url}"><meta property="og:type" content="website">'
                 f'<script type="application/ld+json">{json.dumps(data)}</script>')
        qa = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)
        h = h.replace('</main>', f'<h2>Questions</h2>{qa}</main>' + DROP)
    h = h.replace('<style>', head + '<style>', 1)
    open(path, 'w', encoding='utf-8').write(h)

open('site/404.html', 'w').write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Page not found</title><h1>Page not found</h1><a href="/">Go to the converter</a>')
print('SEO added')
