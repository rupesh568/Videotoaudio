# Run after build.py: adds AI transcripts and corrects the privacy wording
import glob, shutil
API = "http://localhost:8000"   # e.g. "http://localhost:8000" or your Cloud Run URL. Empty = AI off.
shutil.copy('transcribe.js', 'site/transcribe.js')
for f in glob.glob('site/**/index.html', recursive=True):
    h = open(f).read()
    if API:
        h = h.replace('Your video is processed on your device and is not uploaded.',
            'Conversion happens on your device. Only if you press "Get transcript" is that audio sent to our server.')
        h = h.replace('Videos you choose stay in your browser and are not sent to us.',
            'Videos stay in your browser. If you press "Get transcript", that audio is sent to our server on Google Cloud, processed, then deleted.')
        h = h.replace('</html>', f'<script>window.API="{API}"</script><script src="/transcribe.js"></script></html>')
    open(f, 'w').write(h)
