const box = document.getElementById('out');
if (box) new MutationObserver(() => {
  box.querySelectorAll('a[download*="part"]:not([data-t])').forEach(a => {
    a.dataset.t = 1;
    const b = document.createElement('button'), res = document.createElement('div');
    b.textContent = 'Get transcript (uploads this audio)';
    a.after(b, res);
    b.onclick = async () => {
      b.disabled = true; res.textContent = 'Transcribing. This can take several minutes.';
      try {
        const form = new FormData();
        form.append('file', await (await fetch(a.href)).blob(), 'audio.mp3');
        const r = await fetch(window.API + '/transcribe', { method: 'POST', body: form });
        const d = await r.json();
        if (!r.ok) throw new Error(d.detail);
        res.textContent = '';
        for (const [ext, text] of [['txt', d.text], ['srt', d.srt]]) {
          const link = document.createElement('a');
          link.href = URL.createObjectURL(new Blob([text], { type: 'text/plain' }));
          link.download = a.download.replace('.mp3', '.' + ext);
          link.textContent = 'Download ' + ext.toUpperCase() + ' ';
          res.append(link);
        }
      } catch (e) { res.textContent = 'Transcription failed: ' + e.message; b.disabled = false; }
    };
  });
}).observe(box, { childList: true });
