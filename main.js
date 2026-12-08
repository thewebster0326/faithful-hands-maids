// ---------- Loader ----------
const loader = document.getElementById('loader');
const hideLoader = () => loader && loader.classList.add('done');
window.addEventListener('load', () => setTimeout(hideLoader, 600));
setTimeout(hideLoader, 3500); // fallback

const yr=document.getElementById('year'); if (yr) yr.textContent = new Date().getFullYear();

// ---------- Nav ----------
const nav = document.getElementById('nav');
const burger = document.getElementById('burger');
const navLinks = document.getElementById('navLinks');
const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 40);
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();
burger.addEventListener('click', () => {
  burger.classList.toggle('open');
  navLinks.classList.toggle('open');
});
document.querySelectorAll('.drop-toggle').forEach(btn => btn.addEventListener('click', e => {
  e.preventDefault();
  const li = btn.closest('.has-drop');
  const open = li.classList.toggle('open');
  btn.setAttribute('aria-expanded', open);
}));
navLinks.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
  burger.classList.remove('open');
  navLinks.classList.remove('open');
}));

// ---------- Reveal on scroll ----------
const io = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (!e.isIntersecting) return;
    const d = +e.target.dataset.delay || 0;
    setTimeout(() => e.target.classList.add('in'), d);
    io.unobserve(e.target);
  });
}, { threshold: 0.15 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// ---------- Counters ----------
const countIO = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target, end = +el.dataset.count;
    const pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
    const t0 = performance.now(), dur = 1600;
    const tick = now => {
      const p = Math.min((now - t0) / dur, 1);
      el.textContent = pre + Math.round(end * (1 - Math.pow(1 - p, 3))) + suf;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    countIO.unobserve(el);
  });
}, { threshold: 0.5 });
document.querySelectorAll('[data-count]').forEach(el => countIO.observe(el));

// ---------- 3D tilt ----------
const finePointer = window.matchMedia('(pointer: fine)').matches;
if (finePointer) {
  document.querySelectorAll('[data-tilt]').forEach(el => {
    const max = el.classList.contains('tilt-frame') ? 10 : 12;
    el.addEventListener('mousemove', ev => {
      const r = el.getBoundingClientRect();
      const x = (ev.clientX - r.left) / r.width, y = (ev.clientY - r.top) / r.height;
      el.style.transform = `perspective(1200px) rotateY(${(x - 0.5) * max}deg) rotateX(${(0.5 - y) * max}deg) translateZ(10px)`;
      el.style.setProperty('--mx', `${x * 100}%`);
      el.style.setProperty('--my', `${y * 100}%`);
    });
    el.addEventListener('mouseleave', () => { el.style.transform = 'perspective(1200px)'; });
  });
}

// ---------- WhatsApp form ----------
document.getElementById('hireForm')?.addEventListener('submit', ev => {
  ev.preventDefault();
  const f = new FormData(ev.target);
  const msg =
    `Hi Faithful Hands Maids,%0A%0AI'd like to request a match.%0A` +
    `• Name: ${encodeURIComponent(f.get('name'))}%0A` +
    `• Area: ${encodeURIComponent(f.get('area'))}%0A` +
    `• Service: ${encodeURIComponent(f.get('service'))}%0A` +
    `• Arrangement: ${encodeURIComponent(f.get('type'))}%0A` +
    (f.get('msg') ? `• Notes: ${encodeURIComponent(f.get('msg'))}` : '');
  window.open(`https://wa.me/27849642583?text=${msg}`, '_blank', 'noopener');
});

// ---------- Three.js hero scene ----------
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
(async () => {
  if (!document.getElementById('hero3d')) return;
  let THREE;
  try { THREE = await import('three'); } catch { return; }
  const canvas = document.getElementById('hero3d');
  if (!canvas) return;
  const hero = canvas.parentElement;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(50, 1, 0.1, 100);
  camera.position.set(0, 0, 14);

  // Lights
  scene.add(new THREE.HemisphereLight(0xfff1c8, 0x1a2a66, 1.6));
  const key = new THREE.PointLight(0xffe7a3, 60, 50); key.position.set(6, 6, 8); scene.add(key);
  const rim = new THREE.PointLight(0x5a7bff, 40, 50); rim.position.set(-8, -4, 4); scene.add(rim);

  const gold = new THREE.MeshStandardMaterial({ color: 0xe6c25a, metalness: 0.65, roughness: 0.25, emissive: 0x5a420c });
  const goldDim = new THREE.MeshStandardMaterial({ color: 0xe0bb55, metalness: 0.6, roughness: 0.3, emissive: 0x3a2a08, transparent: true, opacity: 0.75 });

  const group = new THREE.Group();
  scene.add(group);

  // Gold rings
  const ring1 = new THREE.Mesh(new THREE.TorusGeometry(4.2, 0.06, 24, 200), gold);
  const ring2 = new THREE.Mesh(new THREE.TorusGeometry(5.2, 0.03, 16, 200), goldDim);
  const ring3 = new THREE.Mesh(new THREE.TorusGeometry(3.3, 0.025, 16, 200), goldDim);
  ring1.rotation.x = 1.2; ring2.rotation.x = 1.4; ring2.rotation.y = 0.4; ring3.rotation.x = 0.9; ring3.rotation.y = -0.5;
  group.add(ring1, ring2, ring3);

  // Floating gems
  const gems = [];
  const gemGeos = [new THREE.OctahedronGeometry(0.35), new THREE.IcosahedronGeometry(0.3), new THREE.TetrahedronGeometry(0.35)];
  for (let i = 0; i < 18; i++) {
    const m = new THREE.Mesh(gemGeos[i % 3], gold);
    const a = (i / 18) * Math.PI * 2;
    const rad = 5 + Math.random() * 4;
    m.position.set(Math.cos(a) * rad * 1.3, (Math.random() - 0.5) * 9, -6 - Math.random() * 6);
    m.userData = { speed: 0.2 + Math.random() * 0.6, off: Math.random() * 10 };
    m.scale.setScalar(0.4 + Math.random() * 0.6);
    gems.push(m); scene.add(m);
  }

  // Sparkle particles
  const N = 900;
  const pos = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) {
    pos[i * 3] = (Math.random() - 0.5) * 40;
    pos[i * 3 + 1] = (Math.random() - 0.5) * 24;
    pos[i * 3 + 2] = (Math.random() - 0.5) * 20 - 4;
  }
  const pGeo = new THREE.BufferGeometry();
  pGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const dot = document.createElement('canvas'); dot.width = dot.height = 32;
  const g = dot.getContext('2d'); const grd = g.createRadialGradient(16, 16, 0, 16, 16, 16);
  grd.addColorStop(0, 'rgba(255,240,190,1)'); grd.addColorStop(0.4, 'rgba(212,175,55,.6)'); grd.addColorStop(1, 'rgba(212,175,55,0)');
  g.fillStyle = grd; g.fillRect(0, 0, 32, 32);
  const particles = new THREE.Points(pGeo, new THREE.PointsMaterial({
    size: 0.16, map: new THREE.CanvasTexture(dot), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  }));
  scene.add(particles);

  const resize = () => {
    const w = hero.clientWidth, h = hero.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h; camera.updateProjectionMatrix();
    group.position.x = w > 900 ? 4.2 : 0;
    group.position.y = w > 900 ? 0 : 2.5;
  };
  resize();
  window.addEventListener('resize', resize);

  const mouse = { x: 0, y: 0 };
  window.addEventListener('mousemove', e => {
    mouse.x = (e.clientX / window.innerWidth - 0.5) * 2;
    mouse.y = (e.clientY / window.innerHeight - 0.5) * 2;
  });

  let visible = true;
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(hero);

  const clock = new THREE.Clock();
  const render = () => {
    requestAnimationFrame(render);
    if (!visible) return;
    const t = reduce ? 0 : clock.getElapsedTime();
    ring1.rotation.z = t * 0.25;
    ring2.rotation.z = -t * 0.15;
    ring3.rotation.z = t * 0.35;
    group.rotation.y += ((mouse.x * 0.35) - group.rotation.y) * 0.04;
    group.rotation.x += ((mouse.y * 0.2) - group.rotation.x) * 0.04;
    gems.forEach(m => {
      m.rotation.x = t * m.userData.speed;
      m.rotation.y = t * m.userData.speed * 1.3;
      m.position.y += Math.sin(t * m.userData.speed + m.userData.off) * 0.004;
    });
    particles.rotation.y = t * 0.02;
    camera.position.x += (mouse.x * 0.8 - camera.position.x) * 0.03;
    camera.position.y += (-mouse.y * 0.5 - camera.position.y) * 0.03;
    camera.lookAt(0, 0, 0);
    renderer.render(scene, camera);
  };
  render();
})();

// ---------- Parallax background images ----------
const parallax = [...document.querySelectorAll('[data-parallax]')];
if (parallax.length && !reduce) {
  const onPar = () => {
    parallax.forEach(img => {
      const r = img.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > window.innerHeight) return;
      const p = (r.top + r.height / 2 - window.innerHeight / 2) / window.innerHeight;
      img.style.transform = `translateY(${p * -60}px) scale(1.04)`;
    });
  };
  window.addEventListener('scroll', onPar, { passive: true });
  onPar();
}
