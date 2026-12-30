// Video to audio, entirely in the user's browser (ffmpeg.wasm 0.12)
(() => {
  const CORE = 'https://cdn.jsdelivr.net/npm/@ffmpeg/core@0.12.6/dist/umd/';
  const $ = id => document.getElementById(id);
  if (!$('go')) return;
  const say = t => $('s').textContent = t;
  const blobURL = async (file, type) => {
    const r = await fetch(CORE + file);
    if (!r.ok) throw new Error('The converter could not be downloaded.');
    return URL.createObjectURL(new Blob([await r.arrayBuffer()], { type }));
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
    $('go').disabled = true; $('out').innerHTML = ''; $('p').hidden = false; $('p').value = 0;
    const ff = new FFmpegWASM.FFmpeg(), log = [];
    let duration = 0, reached = 0;
    ff.on('log', ({ message }) => {
      log.push(message);
      const d = /Duration: (\d+):(\d+):([\d.]+)/.exec(message);
      if (d) duration = seconds(d);
      const t = /time=(\d+):(\d+):([\d.]+)/.exec(message);
      if (t) { reached = seconds(t); if (duration) $('p').value = Math.min(reached / duration, 0.99); }
    });
    try {
      say('Loading the converter (first time takes a while)...');
      await ff.load({ coreURL: await blobURL('ffmpeg-core.js', 'text/javascript'), wasmURL: await blobURL('ffmpeg-core.wasm', 'application/wasm') });
      const input = 'input.' + file.name.split('.').pop();
      await ff.writeFile(input, new Uint8Array(await file.arrayBuffer()));
      await ff.exec(['-i', input]);   // only reads the file details
      const tracks = log.filter(l => /Stream #0.*Audio:/.test(l)).length;
      if (!tracks) throw new Error('No audio track was found in this video.');
      const pick = tracks > 1
        ? ['-filter_complex', Array.from({ length: tracks }, (_, i) => `[0:a:${i}]`).join('') + `amix=inputs=${tracks}:duration=longest,volume=${tracks}[a]`, '-map', '[a]']
        : ['-map', '0:a:0'];
      say('Converting...');
      reached = 0;
      if (await ff.exec(['-i', input, ...pick, '-vn', ...OUTPUT[mode]]) !== 0) throw new Error('This video could not be converted.');
      const names = (await ff.listDir('/')).map(x => x.name).filter(n => /^(out\.|part)/.test(n));
      if (!names.length) throw new Error('No audio was produced.');
      const base = file.name.replace(/\.[^.]+$/, '');
      for (const n of names) {
        const data = await ff.readFile(n), a = document.createElement('a');
        const type = n.endsWith('wav') ? 'audio/wav' : n.endsWith('m4a') ? 'audio/mp4' : 'audio/mpeg';
        a.href = URL.createObjectURL(new Blob([data], { type }));
        a.download = base + (n.startsWith('part') ? '-' + n : n.slice(3));
        a.textContent = `Download ${a.download} (${(data.length / 1e6).toFixed(1)} MB)`;
        $('out').append(a);
      }
      $('p').value = 1;
      say(duration && reached < duration * 0.9 ? `Warning: only ${Math.round(reached)} s of audio from a ${Math.round(duration)} s video.` : 'Done.');
    } catch (e) {
      say(e.message || 'Conversion failed.');
      const pre = document.createElement('pre');
      pre.style.cssText = 'white-space:pre-wrap;text-align:left;font-size:12px';
      pre.textContent = log.slice(-15).join('\n');
      $('out').append(pre);
    }
    ff.terminate();
    $('go').disabled = false;
  };
})();
