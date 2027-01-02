import os
SITE="https://cliptohertz.online"  # change, then run: python build.py
EMAIL="hello@cliptohertz.online"
CSS="""
:root{color-scheme:light;--bg:#f3f6f8;--card:#fff;--ink:#14232e;--mute:#526572;--acc:#0b6e69;--on:#fff;--line:#cbd7de}
@media(prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#0f1a22;--card:#172631;--ink:#e8f0f4;--mute:#a4b7c2;--acc:#55d0c4;--on:#06231f;--line:#2e4554}}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,sans-serif}
main,nav,footer{max-width:680px;margin:auto;padding:16px}
a{color:var(--acc);margin-right:12px}h1{font-size:2rem;line-height:1.2}
#tool{background:var(--card);border:2px dashed var(--acc);border-radius:12px;padding:20px}
select,button,input{font:inherit;max-width:100%;margin:6px 0;padding:8px}
button{background:var(--acc);color:var(--on);border:0;border-radius:6px;padding:10px 22px}
button:disabled{opacity:.5}progress{width:100%}footer{color:var(--mute);border-top:1px solid var(--line)}
"""
JS="""
const $=id=>document.getElementById(id);
$('go').onclick=async()=>{
 const file=$('f').files[0], mode=$('m').value, out=$('out'), say=t=>$('s').textContent=t;
 if(!file){say('Choose a video first.');return}
 if(file.size>500e6){say('This file is over 500 MB, which can crash a browser. Try a shorter video.');return}
 $('go').disabled=true; out.innerHTML=''; let ff;
 try{
  say('Loading the converter (first time takes a while)...');
  ff=FFmpeg.createFFmpeg({mainName:'main',corePath:'https://cdn.jsdelivr.net/npm/@ffmpeg/core-st@0.11.1/dist/ffmpeg-core.js',progress:p=>{$('p').value=p.ratio}});
  await ff.load();
  const input='in.'+file.name.split('.').pop();
  ff.FS('writeFile',input,await FFmpeg.fetchFile(file));
  say('Converting...');
  const args={mp3:['-b:a','192k','out.mp3'],m4a:['-c:a','aac','-b:a','192k','out.m4a'],wav:['out.wav'],
   text:['-ac','1','-ar','16000','-b:a','64k','-f','segment','-segment_time','2400','part%03d.mp3']}[mode];
  await ff.run('-i',input,'-vn',...args);
  const names=ff.FS('readdir','/').filter(n=>/^(out\\.|part)/.test(n));
  if(!names.length) throw new Error('no audio');
  const base=file.name.replace(/\\.[^.]+$/,'');
  for(const n of names){
   const data=ff.FS('readFile',n), a=document.createElement('a');
   a.href=URL.createObjectURL(new Blob([data.buffer],{type:'audio/'+(n.endsWith('wav')?'wav':n.endsWith('m4a')?'mp4':'mpeg')}));
   a.download=base+(n.startsWith('part')?'-'+n:n.slice(3));
   a.textContent='Download '+a.download+' ('+(data.length/1e6).toFixed(1)+' MB)';
   a.style.display='block'; out.append(a);
  }
  say('Done.');
 }catch(e){say('Could not convert. Check that the video has sound, or try a smaller file or another browser.')}
 try{ff.exit()}catch(e){}
 $('go').disabled=false;
};
"""
def tool(mode):
    opts=[('mp3','MP3 (plays everywhere)'),('m4a','M4A'),('wav','WAV (large, for editing)'),('text','For transcription: small MP3, split every 40 min')]
    o=''.join(f'<option value="{v}"{" selected" if v==mode else ""}>{t}</option>' for v,t in opts)
    return f'<div id="tool"><input type="file" id="f" accept="video/*,.mkv" aria-label="Video file"><br><select id="m" aria-label="Output">{o}</select> <button id="go">Convert</button><progress id="p" value="0" aria-label="Progress"></progress><div id="s" aria-live="polite"></div><div id="out"></div></div><p>Your video is processed on your device and is not uploaded.</p><script src="https://cdn.jsdelivr.net/npm/@ffmpeg/ffmpeg@0.11.6/dist/ffmpeg.min.js"></script><script>{JS}</script>'
P={
'':('Video to Audio Converter for Long Recordings','Turn a video into audio','mp3',
 '<h2>How it works</h2><p>Choose a video, pick a format and press Convert. MP3 is the safe choice for listening. WAV suits editing but makes big files. For lectures and interviews, use the transcription option to get small mono files.</p><h2>Limits</h2><p>Files up to 500 MB. Phones have less memory than laptops, so large videos work better on a computer.</p>'),
'mp4-to-mp3':('MP4 to MP3 Converter, No Upload','MP4 to MP3 without uploading','mp3',
 '<p>An MP4 holds picture and sound together. This keeps the sound and saves it as a 192 kbps MP3. A higher setting cannot restore detail the original never had.</p><h2>If it fails</h2><p>Play the MP4 first to confirm it has sound. Screen recordings are sometimes silent because the microphone was off.</p>'),
'mov-to-mp3':('MOV to MP3 for iPhone Videos','Get the audio from an iPhone MOV','mp3',
 '<h2>On iPhone</h2><ol><li>In Photos, open the video, tap Share, then Save to Files.</li><li>Come back here and choose that file.</li><li>Convert, then download the MP3 to Files.</li></ol><p>Keep the screen on while it works. For long 4K clips, use a computer.</p>'),
'audio-for-transcription':('Extract Audio for Transcription, Split Long Files','Prepare a recording for transcription','text',
 '<p>Transcription services often limit upload size. This option makes 16 kHz mono MP3 at 64 kbps, about 29 MB per hour, cut every 40 minutes so each part is about 19 MB. Check your service\'s own limit.</p><h2>Better transcripts</h2><p>Record close to the speaker and avoid background music. A sentence may be split between two parts, so check the joins.</p>'),
'extract-audio-from-large-video':('Extract Audio From a Large Video','Extract audio from a large video','mp3',
 '<p>There is no upload to wait for, but your device needs enough memory. The limit here is 500 MB.</p><h2>For bigger files</h2><p>Use the free desktop program VLC (Media, then Convert / Save), or export a shorter section first. Close other tabs before converting.</p>'),
}
EXTRA={'privacy':('Privacy Policy',f'<p>Videos you choose stay in your browser and are not sent to us. The converter code loads from jsDelivr, and our host may log visits such as IP address and browser type. If we add ads or analytics, this page will be updated first. Contact: {EMAIL}</p>'),
'about':('About',f'<p>A small free tool for getting audio out of your own videos. Built with FFmpeg through ffmpeg.wasm. Only convert files you have the right to use. Contact: {EMAIL}</p>')}
def page(slug,title,h1,body):
    path='/'+slug+('/' if slug else '')
    nav=''.join(f'<a href="/{s}{"/" if s else ""}">{n}</a>' for s,n in [('','Video to audio'),('mp4-to-mp3','MP4 to MP3'),('mov-to-mp3','MOV to MP3'),('audio-for-transcription','For transcription'),('extract-audio-from-large-video','Large videos')])
    html=f'<!doctype html><html lang="en-US"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{h1}. Free, in your browser."><link rel="canonical" href="{SITE}{path}"><style>{CSS}</style><nav>{nav}</nav><main><h1>{h1}</h1>{body}</main><footer><a href="/about/">About</a><a href="/privacy/">Privacy</a></footer></html>'
    d='site'+path; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(html)
    return SITE+path
urls=[page(s,t,h,tool(m)+b) for s,(t,h,m,b) in P.items()]
urls+=[page(s,t,t,b) for s,(t,b) in EXTRA.items()]
open('site/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in urls)+'</urlset>')
open('site/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
