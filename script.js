// ===== HERO ENTRADA STAGGERED =====
// Eyebrow → headline → subtext → CTA → aside. Delay inline via data-rise (ms).
function initHeroMotion() {
  const hero = document.getElementById('hero');
  if (!hero) return;
  const items = hero.querySelectorAll('[data-rise]');
  if (!items.length) return;

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduced) {
    items.forEach(el => el.classList.add('rise-in'));
    return;
  }

  const obs = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target;
      const delay = parseInt(el.dataset.rise, 10) || 0;
      setTimeout(() => el.classList.add('rise-in'), delay);
      obs.unobserve(el);
    });
  }, { threshold: 0.1, rootMargin: '0px 0px -5% 0px' });

  items.forEach(el => obs.observe(el));
}

// ===== INTERSECTION OBSERVER =====
function initReveal() {
  const obs = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const el = e.target;
        if (el.classList.contains('pain-item')) {
          const idx = parseInt(el.dataset.idx || 0);
          setTimeout(() => el.classList.add('visible'), idx * 150);
        } else {
          el.classList.add('visible');
        }
        obs.unobserve(el);
      }
    });
  }, {threshold: 0.12});
  document.querySelectorAll('.reveal, .reveal-left, .pain-item').forEach(el => obs.observe(el));
}

// ===== ANIMATED COUNTER =====
function initCounter() {
  const el = document.getElementById('social-counter');
  if (!el) return;
  const target = 2400;
  let started = false;
  const obs = new IntersectionObserver(entries => {
    if (entries[0].isIntersecting && !started) {
      started = true;
      let val = 0;
      const step = Math.ceil(target / 60);
      const timer = setInterval(() => {
        val = Math.min(val + step, target);
        el.textContent = '+' + val.toLocaleString('pt-BR');
        if (val >= target) clearInterval(timer);
      }, 30);
    }
  }, {threshold: 0.5});
  obs.observe(el);
}

// ===== CAROUSEL =====
function initCarousel() {
  const track = document.querySelector('.carousel-track');
  const dots = document.querySelectorAll('.carousel-dots span');
  if (!track) return;
  const cards = track.querySelectorAll('.demo-card');
  let current = 0;
  let startX = 0;
  const visibleCount = () => window.innerWidth >= 900 ? 2 : 1;

  function goTo(idx) {
    const vc = visibleCount();
    const max = Math.max(0, cards.length - vc);
    current = Math.max(0, Math.min(idx, max));
    const cardW = cards[0].offsetWidth + 24;
    track.style.transform = `translateX(-${current * cardW}px)`;
    dots.forEach((d, i) => d.classList.toggle('active', i === current));
  }
  document.querySelector('.carousel-btn.prev')?.addEventListener('click', () => goTo(current - 1));
  document.querySelector('.carousel-btn.next')?.addEventListener('click', () => goTo(current + 1));
  dots.forEach((d, i) => d.addEventListener('click', () => goTo(i)));

  // Touch swipe
  track.addEventListener('touchstart', e => { startX = e.touches[0].clientX; }, {passive: true});
  track.addEventListener('touchend', e => {
    const diff = startX - e.changedTouches[0].clientX;
    if (Math.abs(diff) > 50) diff > 0 ? goTo(current + 1) : goTo(current - 1);
  });
  window.addEventListener('resize', () => goTo(current));
  goTo(0);
}

// ===== WAVEFORM BARS INIT =====
function buildWaveform(container) {
  container.innerHTML = '';
  for (let i = 0; i < 20; i++) {
    const bar = document.createElement('div');
    bar.className = 'wf-bar';
    const h = Math.random() * 16 + 6;
    const dur = (Math.random() * 0.6 + 0.6).toFixed(2) + 's';
    const delay = (i * 0.04).toFixed(2) + 's';
    bar.style.cssText = `--h:${h}px;--dur:${dur};animation-delay:${delay}`;
    container.appendChild(bar);
  }
}

// ===== AUDIO PLAYERS =====
function initAudioPlayers() {
  document.querySelectorAll('.demo-card').forEach(card => {
    const dim = card.dataset.dim;
    const audioEl = card.querySelector('audio');
    const playBtn = card.querySelector('.play-btn');
    const waveform = card.querySelector('.waveform');
    const progressFill = card.querySelector('.progress-fill');
    const progressTrack = card.querySelector('.progress-track');
    const timerEl = card.querySelector('.player-timer');
    const badgeHz = card.querySelector('.badge-hz');
    const codeNum = card.querySelector('.card-code');
    const footerEl = card.querySelector('.card-footer');
    const postDemo = document.getElementById('post-demo-cta');

    buildWaveform(waveform);

    // Restore localStorage state
    const lsKey = `cqa_demo_${dim}_played`;
    if (localStorage.getItem(lsKey)) {
      playBtn.innerHTML = `<svg width="20" height="20" viewBox="0 0 24 24" fill="white"><path d="M9 16.2L4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4L9 16.2z"/></svg>`;
      playBtn.classList.add('played');
      if (footerEl) { footerEl.textContent = '✓ Código ativado'; footerEl.classList.add('activated'); }
    }

    function fmt(s) {
      const m = Math.floor(s / 60), sec = Math.floor(s % 60);
      return `${m}:${sec.toString().padStart(2,'0')}`;
    }

    audioEl.addEventListener('timeupdate', () => {
      if (audioEl.duration) {
        progressFill.style.width = (audioEl.currentTime / audioEl.duration * 100) + '%';
        timerEl.textContent = `${fmt(audioEl.currentTime)} / ${fmt(audioEl.duration)}`;
      }
    });

    audioEl.addEventListener('loadedmetadata', () => {
      timerEl.textContent = `0:00 / ${fmt(audioEl.duration)}`;
    });

    function markPlayed() {
      localStorage.setItem(lsKey, 'true');
      waveform.classList.remove('playing');
      card.classList.remove('playing');
      codeNum.classList.remove('playing-glow');
      if (badgeHz) { badgeHz.textContent = badgeHz.dataset.hz; badgeHz.classList.remove('activating'); }
      playBtn.innerHTML = `<svg width="20" height="20" viewBox="0 0 24 24" fill="white"><path d="M9 16.2L4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4L9 16.2z"/></svg>`;
      playBtn.classList.add('played');
      if (footerEl) { footerEl.textContent = '✓ Código ativado'; footerEl.classList.add('activated'); }
      if (postDemo) postDemo.classList.add('show');
    }

    audioEl.addEventListener('ended', markPlayed);

    // 30s limit
    audioEl.addEventListener('timeupdate', () => {
      if (audioEl.currentTime >= 30 && !audioEl.paused) { audioEl.pause(); markPlayed(); }
    });

    progressTrack?.addEventListener('click', e => {
      if (playBtn.classList.contains('played')) return;
      const rect = progressTrack.getBoundingClientRect();
      const pct = (e.clientX - rect.left) / rect.width;
      if (audioEl.duration) audioEl.currentTime = pct * Math.min(audioEl.duration, 30);
    });

    playBtn.addEventListener('click', () => {
      if (playBtn.classList.contains('played')) return;
      if (audioEl.paused) {
        // Pause all others
        document.querySelectorAll('.demo-card audio').forEach(a => {
          if (a !== audioEl) { a.pause(); }
        });
        document.querySelectorAll('.demo-card').forEach(c => {
          if (c !== card) {
            c.classList.remove('playing');
            c.querySelector('.waveform')?.classList.remove('playing');
            c.querySelector('.card-code')?.classList.remove('playing-glow');
            const bHz = c.querySelector('.badge-hz');
            if (bHz) { bHz.textContent = bHz.dataset.hz; bHz.classList.remove('activating'); }
            c.querySelector('.play-btn').innerHTML = playIcon();
          }
        });
        audioEl.play();
        waveform.classList.add('playing');
        card.classList.add('playing');
        codeNum.classList.add('playing-glow');
        if (badgeHz) { badgeHz.dataset.hz = badgeHz.dataset.hz || badgeHz.textContent; badgeHz.textContent = 'ATIVANDO...'; badgeHz.classList.add('activating'); }
        playBtn.innerHTML = pauseIcon();
      } else {
        audioEl.pause();
        waveform.classList.remove('playing');
        card.classList.remove('playing');
        codeNum.classList.remove('playing-glow');
        if (badgeHz) { badgeHz.textContent = badgeHz.dataset.hz; badgeHz.classList.remove('activating'); }
        playBtn.innerHTML = playIcon();
      }
    });
  });

  // ============================================================
  // BOTÃO "OUVIR AGORA" — scroll, highlight e autoplay do card 1
  // ============================================================
  const btnOuvir = document.getElementById('btn-ouvir-agora');
  if (btnOuvir) {
    btnOuvir.addEventListener('click', () => {
      const firstCard = document.querySelector('.demo-card');
      if (!firstCard) return;

      // Scroll suave até o card
      firstCard.scrollIntoView({ behavior: 'smooth', block: 'center' });

      // Highlight: adiciona classe de destaque temporário
      firstCard.classList.add('card-highlight');
      setTimeout(() => firstCard.classList.remove('card-highlight'), 2200);

      // Autoplay após scroll (espera scroll terminar ~700ms)
      setTimeout(() => {
        const audio   = firstCard.querySelector('audio');
        const playBtn = firstCard.querySelector('.play-btn');
        if (audio && playBtn && audio.paused && firstCard.getAttribute('data-played') !== 'true') {
          audio.play();
          playBtn.classList.add('playing');
          playBtn.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="white"><rect x="6" y="4" width="4" height="16"/><rect x="14" y="4" width="4" height="16"/></svg>';
        }
      }, 750);
    });
  }

  // ============================================================
  // CTA ANTECIPADO — surge 2s antes do áudio terminar
  // ============================================================
  document.querySelectorAll('.demo-card').forEach(card => {
    const audio = card.querySelector('audio');
    if (!audio) return;
    let earlyCtaShown = false;

    audio.addEventListener('timeupdate', () => {
      if (!earlyCtaShown && !isNaN(audio.duration) && audio.duration > 0) {
        const remaining = audio.duration - audio.currentTime;
        if (remaining <= 2 && remaining > 0) {
          earlyCtaShown = true;
          const cta = document.getElementById('post-demo-cta');
          if (cta && !cta.classList.contains('show')) {
            cta.classList.add('show');
            cta.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
          }
        }
      }
    });
  });
}

function playIcon() {
  return `<svg width="20" height="20" viewBox="0 0 24 24" fill="white"><polygon points="5,3 19,12 5,21"/></svg>`;
}
function pauseIcon() {
  return `<svg width="20" height="20" viewBox="0 0 24 24" fill="white"><rect x="6" y="4" width="4" height="16"/><rect x="14" y="4" width="4" height="16"/></svg>`;
}

// ===== FAQ =====
function initFaq() {
  document.querySelectorAll('.faq-item').forEach(item => {
    item.querySelector('.faq-q').addEventListener('click', () => {
      const wasOpen = item.classList.contains('open');
      document.querySelectorAll('.faq-item').forEach(i => i.classList.remove('open'));
      if (!wasOpen) item.classList.add('open');
    });
  });
}

// ===== BOOT =====
document.addEventListener('DOMContentLoaded', () => {
  initHeroMotion();
  initReveal();
  initCounter();
  initCarousel();
  initAudioPlayers();
  initFaq();
});
