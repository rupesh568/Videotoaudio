// Video to audio, entirely in the user's browser (ffmpeg.wasm 0.12)
(() => {
  const CORE = 'https://cdn.jsdelivr.net/npm/@ffmpeg/core@0.12.6/dist/umd/';
  const $ = id => document.getElementById(id);
  if (!$('go')) return;
  const say = t => $('s').textContent = t;
  const bar = document.createElement('progress'), label = document.createElement('span');
  bar.id = 'bar'; bar.max = 100; label.id = 'label'; bar.hidden = true; $('s').before(label, bar);
  const show = (stage, part) => { const n = Math.round(Math.min(Math.max(part || 0, 0), 1) * 100); bar.hidden = false; bar.value = n; label.textContent = `${stage}: ${n}%`; };
  const readFile = file => new Promise((ok, no) => {
    const r = new FileReader();
    r.onprogress = e => show('Loading your video', e.loaded / file.size);
    r.onload = () => { show('Loading your video', 1); ok(new Uint8Array(r.result)); };
    r.onerror = () => no(new Error('Your device could not read this file. Save it to the phone first, then try again.'));
    r.readAsArrayBuffer(file);
  });
  const blobURL = async (file, type) => {
    const r = await fetch(CORE + file);
    if (!r.ok) throw new Error('The converter could not be downloaded.');
    const reader = r.body.getReader(), chunks = [];
    for (let got = 0;;) {
      const { done, value } = await reader.read();
      if (done) break;
      chunks.push(value); got += value.length;
      if (file.endsWith('wasm')) show('Preparing the converter', got / 32.2e6);
    }
    return URL.createObjectURL(new Blob(chunks, { type }));
  };
  const OUTPUT = {
    mp3: ['-b:a', '192k', 'out.mp3'], m4a: ['-c:a', 'aac', '-b:a', '192k', 'out.m4a'], wav: ['out.wav'],
    text: ['-ac', '1', '-ar', '16000', '-b:a', '64k', '-f', 'segment', '-segment_time', '2400', 'part%03d.mp3']
  };
  const seconds = m => m ? m[1] * 3600 + m[2] * 60 + +m[3] : 0;

  $('go').onclick = async () => {
    const file = $('f').files[0], mode = $('m').value;
    if (!file) return say('Choose a video first.');
    if (file.size > 500e6) return say('Please choose a file under 500 MB.');
    $('go').disabled = true; $('out').innerHTML = ''; bar.hidden = true; label.textContent = '';
    const ff = new FFmpegWASM.FFmpeg(), log = [];
    let duration = 0, reached = 0, converting = false;
    ff.on('log', ({ message }) => {
      log.push(message);
      const d = /Duration: (\d+):(\d+):([\d.]+)/.exec(message);
      if (d) duration = seconds(d);
      const t = /time=(\d+):(\d+):([\d.]+)/.exec(message);
      if (t) { reached = seconds(t); if (duration && converting) show('Converting', Math.min(reached / duration, 0.99)); }
    });
    try {
      say('Loading the converter (first time takes a while)...');
      await ff.load({ coreURL: await blobURL('ffmpeg-core.js', 'text/javascript'), wasmURL: await blobURL('ffmpeg-core.wasm', 'application/wasm') });
      const input = 'input.' + file.name.split('.').pop();
      await ff.writeFile(input, await readFile(file));
      await ff.exec(['-i', input]);   // only reads the file details
      const tracks = log.filter(l => /Stream #0.*Audio:/.test(l)).length;
      if (!tracks) throw new Error('No audio track was found in this video.');
      const pick = tracks > 1
        ? ['-filter_complex', Array.from({ length: tracks }, (_, i) => `[0:a:${i}]`).join('') + `amix=inputs=${tracks}:duration=longest,volume=${tracks}[a]`, '-map', '[a]']
        : ['-map', '0:a:0'];
      say('Converting...');
      reached = 0; converting = true; show('Converting', 0);
      if (await ff.exec(['-i', input, ...pick, '-vn', ...OUTPUT[mode]]) !== 0) throw new Error('This video could not be converted.');
      const names = (await ff.listDir('/')).map(x => x.name).filter(n => /^(out\.|part)/.test(n));
      if (!names.length) throw new Error('No audio was produced.');
      const base = file.name.replace(/\.[^.]+$/, '');
      for (const n of names) {
        const data = await ff.readFile(n), a = document.createElement('a');
        const type = n.endsWith('wav') ? 'audio/wav' : n.endsWith('m4a') ? 'audio/mp4' : 'audio/mpeg';
        a.href = URL.createObjectURL(new Blob([data], { type }));
        a.download = base + (n.startsWith('part') ? '-' + n : n.slice(3));
        a.textContent = `⬇ Download ${a.download} (${(data.length / 1e6).toFixed(1)} MB)`;
        const player = document.createElement('audio');
        player.controls = true; player.src = a.href;
        $('out').append(player, a);
      }
      show('Converting', 1);
      say(duration && reached < duration * 0.9 ? `Warning: only ${Math.round(reached)} s of audio from a ${Math.round(duration)} s video.` : 'Done.');
    } catch (e) {
      say(e.message || 'Conversion failed.'); bar.hidden = true; label.textContent = '';
      const pre = document.createElement('pre');
      pre.style.cssText = 'white-space:pre-wrap;text-align:left;font-size:12px';
      pre.textContent = log.slice(-15).join('\n');
      $('out').append(pre);
    }
    ff.terminate();
    $('go').disabled = false;
  };
})();
