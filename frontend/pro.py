# Runs after design.py: professional sections and optional accounts
import glob, json, re, shutil
CSS = """<style>
header{position:sticky;top:0;z-index:5;align-items:center}#auth{display:flex;gap:8px}#auth button{width:auto;margin:0;padding:7px 16px;background:transparent;color:#fff;border-color:#ffffff70}
#auth button.main{background:var(--sun);color:#17163b;border:0}
.tag{display:inline-block;background:var(--sun);color:#17163b;font-weight:700;border-radius:99px;padding:5px 18px;margin-bottom:16px}
#f{min-height:130px;cursor:pointer}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}.grid div{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}.grid h3{margin:0 0 6px}
dialog{border:0;border-radius:16px;padding:24px;width:min(360px,92vw);background:var(--card);color:var(--ink)}dialog::backdrop{background:#0009}
dialog input,dialog button{display:block;width:100%;margin:8px 0;padding:11px;font:inherit;border-radius:9px;border:1px solid var(--line)}
@media(max-width:600px){header{position:static}#auth{width:100%;justify-content:center}}
</style>"""
def cards(title, items):
    return f'<h2>{title}</h2><div class="grid">' + ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in items) + '</div>'
SECTIONS = cards('How it works', [('1. Choose a video', 'Select a file or drop it on the box.'), ('2. Pick a format', 'MP3, M4A, WAV or transcription-ready audio.'), ('3. Download', 'Convert and save your audio.')]) + \
    cards('Why use ClipToHertz', [('Free to use', 'No payment and no account needed.'), ('Private conversion', 'Your video is converted on your own device.'), ('Built for lectures', 'Split long recordings into smaller parts.')])
ACCOUNT = '<h2>Accounts</h2><p>Accounts are optional. If you create one, Google Firebase Authentication processes your email address and sign-in details. To delete your account, contact us.</p>'

UI = """<style>
body{background:var(--bg)}.hero{background:radial-gradient(ellipse at 20% 0,#6d4aff 0,transparent 55%),radial-gradient(ellipse at 85% 15%,#0f8fb8 0,transparent 50%),#17144d;padding-top:56px;padding-bottom:120px}
h1{letter-spacing:-.02em}.wave{opacity:.8;height:36px;transform:scale(.8)}
#tool{max-width:720px;margin:-96px auto 0;border:1px solid var(--line);position:relative}
#drop{display:flex;flex-direction:column;align-items:center;gap:6px;border:2px dashed var(--brand);border-radius:16px;padding:38px 14px;cursor:pointer;background:color-mix(in srgb,var(--brand) 6%,transparent);overflow-wrap:anywhere}
#drop:hover,#drop.over,#drop:focus-within{background:color-mix(in srgb,var(--brand) 15%,transparent)}#drop svg{width:52px;color:var(--brand)}#drop b{font-size:1.25rem}
#f{position:absolute;opacity:0;width:1px;height:1px;min-height:0}#m{display:none}
#pills{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:18px 0 8px}#pills button{width:auto;margin:0;background:transparent;color:var(--ink);border:1px solid var(--line);border-radius:99px;padding:9px 18px}
#pills button[aria-pressed=true]{background:var(--brand);color:var(--on);border-color:var(--brand)}
#go{width:100%;margin:10px 0;font-size:1.15rem;padding:15px}.grid div{box-shadow:0 8px 24px #17163b12}
main h3{margin-top:1em}
footer{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:24px;background:#17144d;padding:44px max(20px,calc(50% - 470px));border:0}
footer div{display:flex;flex-direction:column;gap:8px;color:#fff}footer a{color:#c9c8f5}
</style>"""
UIJS = """<script>(()=>{const f=document.getElementById('f'),m=document.getElementById('m');if(!f)return;
const d=document.createElement('label');d.id='drop';f.before(d);
d.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 16V4m0 0L7 9m5-5 5 5M4 20h16"/></svg><b>Choose a video</b><span>or drop it here (up to 500 MB)</span>';d.append(f);
const show=x=>{if(x)d.querySelector('b').textContent=x.name};f.onchange=()=>show(f.files[0]);
d.ondragover=e=>{e.preventDefault();d.classList.add('over')};d.ondragleave=()=>d.classList.remove('over');d.addEventListener('drop',e=>{d.classList.remove('over');show(e.dataTransfer.files[0])});
const p=document.createElement('div');p.id='pills';m.before(p);
[...m.options].forEach(o=>{const b=document.createElement('button');b.type='button';b.textContent={mp3:'MP3',m4a:'M4A',wav:'WAV',text:'For transcription'}[o.value];
b.setAttribute('aria-pressed',o.selected);b.onclick=()=>{m.value=o.value;[...p.children].forEach(c=>c.setAttribute('aria-pressed',c===b))};p.append(b)});})();</script>"""
def col(title, items):
    return f'<div><b>{title}</b>' + ''.join(f'<a href="{u}">{n}</a>' for u, n in items) + '</div>'
FOOTER = '<footer>' + col('Convert', [('/', 'Video to audio'), ('/mp4-to-mp3/', 'MP4 to MP3'), ('/mov-to-mp3/', 'MOV to MP3'), ('/extract-audio-from-large-video/', 'Large videos')]) + \
    col('Learn', [('/guides/', 'Guides'), ('/faq/', 'FAQ'), ('/audio-for-transcription/', 'Transcription')]) + \
    col('Company', [('/about/', 'About'), ('/contact/', 'Contact')]) + col('Legal', [('/privacy/', 'Privacy'), ('/terms/', 'Terms'), ('/disclaimer/', 'Disclaimer')]) + '</footer>'

MOBILE = """<style>
.links{display:flex;gap:20px;margin-left:auto;margin-right:12px}.logo{margin:0}
@media(max-width:800px){header{position:static;justify-content:space-between;padding:12px 14px;gap:8px}.logo{width:auto;text-align:left}#auth{width:auto}#auth button{padding:8px 12px}
.links{order:3;width:100%;margin:0;justify-content:space-between;gap:8px;overflow-x:auto;white-space:nowrap;padding:6px 0;font-size:14px}
.hero{padding:28px 14px 88px}h1{font-size:clamp(1.7rem,7vw,2.6rem)}.wave{display:none}#tool{margin:-64px 0 0;padding:14px}#drop{padding:26px 10px}}
</style>"""
TITLES = {'': 'Free Video to Audio Converter: MP3, M4A, WAV', 'mp4-to-mp3': 'MP4 to MP3 Converter: Free, No Upload', 'mov-to-mp3': 'MOV to MP3: Convert iPhone Video Free',
 'audio-for-transcription': 'Extract Audio for Transcription from Video', 'extract-audio-from-large-video': 'Extract Audio from Large Video Files Free'}
def seo(h):
    url = re.search(r'rel="canonical" href="(.*?)"', h)[1]
    site = '/'.join(url.split('/')[:3])
    slug = url[len(site):].strip('/')
    title = TITLES.get(slug) or re.search(r'<title>(.*?)</title>', h)[1].split(' | ')[0]
    full = title + ' | ClipToHertz'
    h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{full}</title>', h)
    h = re.sub(r'(property="og:title" content=")[^"]*', lambda m: m[1] + full, h)
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': site + '/'}]
    if slug:
        crumbs.append({'@type': 'ListItem', 'position': 2, 'name': title, 'item': url})
    data = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': crumbs}]
    if not slug:
        data.append({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'ClipToHertz', 'url': url})
    extra = (f'<script type="application/ld+json">{json.dumps(data)}</script><meta name="theme-color" content="#1d1a5e">'
             '<meta name="twitter:card" content="summary"><meta property="og:site_name" content="ClipToHertz">'
             '<link rel="preconnect" href="https://cdn.jsdelivr.net"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>')
    h = h.replace('<title>', extra + '<title>', 1)
    h = re.sub(r'(<a class="logo".*?</a>)(.*?)<div id="auth">', lambda m: f'{m[1]}<nav class="links" aria-label="Main">{m[2]}</nav><div id="auth">', h, flags=re.S)
    return h.replace('<header>', MOBILE + '<header>', 1)

LOOK = """<style>
header{position:relative!important;background:var(--card);border-bottom:1px solid var(--line);justify-content:space-between;align-items:center}
header .logo{color:var(--brand)}header a{color:var(--ink)}#menu{display:none}
.links{align-items:center}#auth button{color:var(--ink);border-color:var(--line)}#auth button.main{background:var(--brand);color:var(--on)}
.hero{background:var(--bg);color:var(--ink);padding:36px 16px 24px}.sub{color:var(--mute)}.wave,.tag{display:none}h1{font-size:clamp(1.8rem,5vw,3rem)}
#tool{margin:0 auto!important;box-shadow:0 10px 40px #3730c922}
#drop{background:var(--brand)!important;color:var(--on);border:2px dashed #ffffffaa;padding:34px 12px}#drop svg{color:var(--on)}#drop.over{filter:brightness(1.15)}
#pick{background:var(--card);color:var(--brand);font-weight:700;border-radius:10px;padding:10px 24px}
#p{height:16px}#pct{font-weight:700;font-size:1.3rem;display:block}
#out a{display:block;background:#0b7a46;color:#fff!important;border-radius:12px;padding:15px;margin:10px 0;font-weight:700;text-decoration:none;overflow-wrap:anywhere}
.services a{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;text-decoration:none;font-weight:700}
@media(max-width:800px){#menu{display:block;width:auto!important;margin:0!important;padding:8px 14px}
.links{display:none!important}.links.open{display:flex!important;flex-direction:column;align-items:stretch;width:100%;gap:14px;font-size:17px!important;text-align:center}
#auth{justify-content:center;width:100%}.hero{padding:22px 14px 16px}}
</style>"""
SERVICES = '<h2>Our free tools</h2><div class="grid services">' + ''.join(f'<a href="{u}">{n}</a>' for u, n in [('/', 'Video to MP3, M4A or WAV'), ('/mp4-to-mp3/', 'MP4 to MP3'), ('/mov-to-mp3/', 'MOV to MP3'), ('/audio-for-transcription/', 'Audio for transcription'), ('/extract-audio-from-large-video/', 'Large video audio extractor')]) + '</div>'
LOOKJS = """<script>(()=>{const n=document.querySelector('.links'),h=document.querySelector('header');
const a=document.getElementById('auth');n.append(a);
if(!n.querySelector('a[href="/about/"]')){const l=document.createElement('a');l.href='/about/';l.textContent='About us';n.insertBefore(l,a)}
const b=document.createElement('button');b.id='menu';b.textContent='\u2630 Menu';b.setAttribute('aria-expanded','false');h.insertBefore(b,n);
b.onclick=()=>b.setAttribute('aria-expanded',n.classList.toggle('open'));
const p=document.getElementById('p');if(!p)return;const d=document.getElementById('drop');
if(d){const k=document.createElement('span');k.id='pick';k.textContent='Choose file';d.insertBefore(k,d.querySelector('span'))}
p.max=1;const t=document.createElement('span');t.id='pct';p.before(t);p.hidden=true;
const s=document.getElementById('s'),go=document.getElementById('go');
const set=v=>{t.textContent=Math.round(Math.min(Math.max(v||0,0),1)*100)+'% converted'};
new MutationObserver(()=>set(p.value)).observe(p,{attributes:true});
go.addEventListener('click',()=>{if(!document.getElementById('f').files[0])return;p.hidden=false;p.value=0;set(0)});
new MutationObserver(()=>{if(s.textContent==='Done.'){p.value=1;set(1);s.textContent='Done. Your download is ready below.'}else if(s.textContent.startsWith('Could not')){p.hidden=true;t.textContent=''}}).observe(s,{childList:true});})();</script>"""
def final(h):
    if 'id="tool"' in h:
        h = h.replace('<h2>', SERVICES + '<h2>', 1)
    return h.replace('<header>', LOOK + '<header>', 1).replace('</html>', LOOKJS + '</html>')

def fix(h):
    h = h.replace("await ff.load();", "const log=[];ff.setLogger(l=>log.push(l.message));await ff.load();")
    old = "await ff.run('-i',input,'-vn',...args);"
    new = """await ff.run('-i',input,'-vn','-af','volumedetect',...args);
  const inTracks=log.slice(0,log.findIndex(l=>l.startsWith('Output #0'))).filter(l=>/Stream #0.*Audio:/.test(l)).length;
  if(inTracks>1){
   say('This video has '+inTracks+' audio tracks. Combining them...');
   try{ff.exit()}catch(e){}
   ff=FFmpeg.createFFmpeg({mainName:'main',corePath:'https://cdn.jsdelivr.net/npm/@ffmpeg/core-st@0.11.1/dist/ffmpeg-core.js',progress:p=>{$('p').value=p.ratio}});
   ff.setLogger(l=>log.push(l.message));await ff.load();ff.FS('writeFile',input,await FFmpeg.fetchFile(file));
   log.length=0;
   const mix=Array.from({length:inTracks},(_,i)=>'[0:a:'+i+']').join('')+'amix=inputs='+inTracks+':duration=longest,volume='+inTracks+',volumedetect[a]';
   await ff.run('-i',input,'-filter_complex',mix,'-map','[a]',...args);
  }"""
    h = h.replace(old, new)
    h = h.replace("if(!names.length) throw", "if(!names.length){info(log)} if(!names.length) throw")
    h = h.replace("say('Done.');", """const secs=x=>{const m=/(\\d+):(\\d+):([\\d.]+)/.exec(x||'');return m?m[1]*3600+m[2]*60+ +m[3]:0};
  const want=secs(log.find(l=>l.includes('Duration:'))), got=secs([...log].reverse().find(l=>l.includes('time=')&&l.includes('bitrate='))?.split('time=')[1]);
  const vol=+((log.find(l=>l.includes('max_volume:'))||'').split('max_volume:')[1]||'0').replace('dB','');
  if(want && got<want*0.9){say('Warning: the audio is only '+Math.round(got)+' s of a '+Math.round(want)+' s video. Open the details below.');info(log)}
  else if(vol<-60){say('Warning: the sound in this video is silent or nearly silent.');info(log)}
  else say('Done.');""")
    h = h.replace("const $=id=>document.getElementById(id);", """const $=id=>document.getElementById(id);
const info=log=>{const d=document.createElement('details'),p=document.createElement('pre');d.innerHTML='<summary>Technical details</summary>';
p.style.cssText='white-space:pre-wrap;text-align:left;font-size:12px';p.textContent=log.filter(l=>/Duration|Stream|rror|nvalid|ot found|volume|time=/.test(l)).slice(-25).join('\\n');d.append(p);$('out').append(d)};""")
    return h
shutil.copy('auth.js', 'site/auth.js')
for path in glob.glob('site/**/index.html', recursive=True):
    h = open(path, encoding='utf-8').read()
    h = h.replace('</head>', '').replace('<header>', CSS + '<header>', 1)
    h = h.replace('</header>', '<div id="auth"></div></header>')
    h = h.replace('<div class="hero">', '<div class="hero"><span class="tag">100% free to use</span>')
    if 'id="tool"' in h:
        h = h.replace('<h2>', SECTIONS + '<h2>', 1)
    if 'Privacy policy</h1>' in h or '<h1>Privacy policy' in h:
        h = h.replace('</main>', ACCOUNT + '</main>')
    h = h.replace('</html>', '<script type="module" src="/auth.js"></script></html>')
    h = re.sub(r'<footer>.*?</footer>', lambda m: FOOTER, h, flags=re.S)
    h = h.replace('<header>', UI + '<header>', 1).replace('</html>', UIJS + '</html>')
    h = fix(final(seo(h)))
    open(path, 'w', encoding='utf-8').write(h)
print('Pro layout added')
