// Paste your Firebase web app config here (Firebase console > Project settings)
const config = { apiKey: "", authDomain: "", projectId: "", appId: "" };

const bar = document.getElementById('auth');
const box = document.createElement('dialog');
document.body.append(box);
let fb, auth, user = null;

function open(mode) {
  const signup = mode === 'signup';
  box.innerHTML = `<h2>${signup ? 'Create account' : 'Log in'}</h2>
    <input id="em" type="email" placeholder="Email" autocomplete="email">
    <input id="pw" type="password" placeholder="Password (6+ characters)" autocomplete="${signup ? 'new-password' : 'current-password'}">
    <button id="ok">${signup ? 'Sign up' : 'Log in'}</button><button id="gg">Continue with Google</button>
    ${signup ? '' : '<button id="rs">Forgot password</button>'}<button id="x">Close</button><p id="msg" role="status"></p>`;
  const $ = s => box.querySelector(s);
  const run = async (action, done) => {
    if (!auth) { $('#msg').textContent = 'Accounts are coming soon. The converter works without one.'; return; }
    try { await action(); done ? ($('#msg').textContent = done) : box.close(); }
    catch (e) { $('#msg').textContent = 'That did not work. Check your details and try again.'; }
  };
  $('#ok').onclick = () => run(() => (signup ? fb.createUserWithEmailAndPassword : fb.signInWithEmailAndPassword)(auth, $('#em').value, $('#pw').value));
  $('#gg').onclick = () => run(() => fb.signInWithPopup(auth, new fb.GoogleAuthProvider()));
  if (!signup) $('#rs').onclick = () => run(() => fb.sendPasswordResetEmail(auth, $('#em').value), 'If that account exists, a reset email is on its way.');
  $('#x').onclick = () => box.close();
  box.showModal();
}

function draw() {
  bar.innerHTML = user ? '<button id="lo">Log out</button>' : '<button id="li">Log in</button><button id="su" class="main">Sign up</button>';
  if (user) bar.querySelector('#lo').onclick = () => fb.signOut(auth);
  else {
    bar.querySelector('#li').onclick = () => open('login');
    bar.querySelector('#su').onclick = () => open('signup');
  }
}
draw();

if (config.apiKey) {
  const base = 'https://www.gstatic.com/firebasejs/10.12.0/';
  const { initializeApp } = await import(base + 'firebase-app.js');
  fb = await import(base + 'firebase-auth.js');
  auth = fb.getAuth(initializeApp(config));
  fb.onAuthStateChanged(auth, u => { user = u; draw(); });
}
