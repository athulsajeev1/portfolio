"""
Inject comprehensive visual enhancements into Baseportfolio.html:
1. Enhanced CSS (scroll animations, better cards, professional polish)
2. Scroll-triggered reveal JS at end of body
"""

path = r'c:\Users\acer\portfolio(1)\Baseportfolio.html'

with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# ─────────────── EXTRA CSS TO INJECT ───────────────
extra_css = """
  /* ═══════════════════════════════════════════════
     ENHANCED ANIMATIONS & PROFESSIONAL POLISH
  ═══════════════════════════════════════════════ */

  /* Custom scrollbar */
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: var(--bg); }
  ::-webkit-scrollbar-thumb { background: var(--neon); border-radius: 3px; }
  ::-webkit-scrollbar-thumb:hover { background: var(--neon2); }

  /* ── NAV ENHANCEMENTS ── */
  nav {
    transition: background 0.4s ease, box-shadow 0.4s ease;
  }
  nav.scrolled {
    background: rgba(10,10,15,0.98);
    box-shadow: 0 2px 40px rgba(0,0,0,0.5);
  }
  .nav-logo {
    position: relative;
    transition: color 0.3s;
  }
  .nav-logo::after {
    content: '';
    position: absolute;
    bottom: -4px; left: 0;
    width: 100%; height: 1px;
    background: linear-gradient(90deg, var(--neon), var(--neon2));
    transform: scaleX(0);
    transform-origin: left;
    transition: transform 0.3s ease;
  }
  .nav-logo:hover::after { transform: scaleX(1); }
  .nav-links a {
    position: relative;
    padding-bottom: 2px;
  }
  .nav-links a::after {
    content: '';
    position: absolute; bottom: -2px; left: 0;
    width: 0; height: 1px;
    background: var(--neon2);
    transition: width 0.3s ease;
  }
  .nav-links a:hover::after { width: 100%; }

  /* ── HERO ENHANCEMENTS ── */
  .hero-glow {
    animation: glowPulse 6s ease-in-out infinite;
  }
  .hero-glow2 {
    animation: glowPulse 8s ease-in-out infinite 2s;
  }
  @keyframes glowPulse {
    0%, 100% { opacity: 0.8; transform: translateX(-50%) scale(1); }
    50% { opacity: 1; transform: translateX(-50%) scale(1.08); }
  }
  .hero-glow2 {
    animation: glowPulse2 8s ease-in-out infinite 2s;
  }
  @keyframes glowPulse2 {
    0%, 100% { opacity: 0.8; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.1); }
  }
  .hero-grid-bg {
    animation: gridShift 20s linear infinite;
  }
  @keyframes gridShift {
    0% { background-position: 0 0; }
    100% { background-position: 60px 60px; }
  }

  /* Hero name typewriter cursor */
  .hero-eyebrow::before {
    content: '> ';
    color: var(--neon);
    opacity: 0.7;
  }

  /* Better CTA buttons */
  .btn {
    position: relative;
    overflow: hidden;
  }
  .btn::before {
    content: '';
    position: absolute; top: 0; left: -100%;
    width: 100%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.05), transparent);
    transition: left 0.5s ease;
  }
  .btn:hover::before { left: 100%; }
  .btn-primary {
    box-shadow: 0 0 20px rgba(124,111,255,0.3);
  }
  .btn-primary:hover {
    box-shadow: 0 0 30px rgba(124,111,255,0.5);
    transform: translateY(-1px);
  }
  .btn-ghost:hover {
    transform: translateY(-1px);
  }

  /* Photo frame animated glow */
  .hero-photo-frame {
    filter: drop-shadow(0 0 30px rgba(124,111,255,0.25));
    transition: filter 0.4s ease;
  }
  .hero-photo-frame:hover {
    filter: drop-shadow(0 0 50px rgba(0,229,255,0.35));
  }

  /* ── SCROLL REVEAL BASE ── */
  .reveal {
    opacity: 0;
    transform: translateY(32px);
    transition: opacity 0.65s cubic-bezier(0.25, 0.46, 0.45, 0.94),
                transform 0.65s cubic-bezier(0.25, 0.46, 0.45, 0.94);
  }
  .reveal.visible {
    opacity: 1;
    transform: translateY(0);
  }
  .reveal-left {
    opacity: 0;
    transform: translateX(-32px);
    transition: opacity 0.65s ease, transform 0.65s ease;
  }
  .reveal-left.visible { opacity: 1; transform: translateX(0); }
  .reveal-right {
    opacity: 0;
    transform: translateX(32px);
    transition: opacity 0.65s ease, transform 0.65s ease;
  }
  .reveal-right.visible { opacity: 1; transform: translateX(0); }

  /* Stagger delays for grid children */
  .projects-grid .project-card:nth-child(1) { transition-delay: 0s; }
  .projects-grid .project-card:nth-child(2) { transition-delay: 0.1s; }
  .projects-grid .project-card:nth-child(3) { transition-delay: 0.2s; }
  .projects-grid .project-card:nth-child(4) { transition-delay: 0.3s; }
  .projects-grid .project-card:nth-child(5) { transition-delay: 0.4s; }
  .projects-grid .project-card:nth-child(6) { transition-delay: 0.5s; }

  .achievements-grid .achievement-card:nth-child(1) { transition-delay: 0s; }
  .achievements-grid .achievement-card:nth-child(2) { transition-delay: 0.12s; }
  .achievements-grid .achievement-card:nth-child(3) { transition-delay: 0.24s; }
  .achievements-grid .achievement-card:nth-child(4) { transition-delay: 0.36s; }

  /* ── SECTION ENHANCEMENTS ── */
  .section-label {
    display: inline-flex; align-items: center; gap: 0.75rem;
  }
  .section-label::before {
    content: '';
    display: inline-block;
    width: 24px; height: 1px;
    background: var(--neon);
  }

  /* ── ABOUT / STAT CARDS ── */
  .about-grid { align-items: start; }
  .stat-card {
    transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
    cursor: default;
  }
  .stat-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 12px 40px rgba(124,111,255,0.18);
    border-color: rgba(124,111,255,0.4);
  }
  .stat-num {
    font-size: 2.4rem;
    background: linear-gradient(135deg, var(--neon), var(--neon2));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
  }

  /* ── SKILLS ENHANCEMENTS ── */
  .skill-category {
    transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
  }
  .skill-category:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 32px rgba(124,111,255,0.12);
    border-color: rgba(124,111,255,0.35);
  }
  .skill-pill {
    transition: background 0.2s, border-color 0.2s, color 0.2s, transform 0.2s;
    cursor: default;
  }
  .skill-pill:hover {
    background: rgba(124,111,255,0.18);
    border-color: var(--neon);
    color: var(--neon);
    transform: scale(1.05);
  }

  /* ── PROJECT CARD ENHANCEMENTS ── */
  .project-card {
    transition: transform 0.35s cubic-bezier(0.25, 0.46, 0.45, 0.94),
                border-color 0.35s ease,
                box-shadow 0.35s ease;
    background: linear-gradient(145deg, var(--surface) 0%, var(--bg) 100%);
  }
  .project-card:hover {
    transform: translateY(-8px);
    border-color: rgba(124,111,255,0.5);
    box-shadow: 0 20px 60px rgba(124,111,255,0.12), 0 0 0 1px rgba(124,111,255,0.1);
  }
  .project-card::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, var(--neon), var(--neon2), var(--neon3));
    opacity: 0; transition: opacity 0.35s;
    border-radius: 4px 4px 0 0;
  }
  .project-card:hover::before { opacity: 1; }
  .project-title {
    transition: color 0.2s;
  }
  .project-card:hover .project-title { color: var(--neon2); }
  .project-tech span {
    transition: background 0.2s, border-color 0.2s, color 0.2s;
  }
  .project-tech span:hover {
    background: rgba(0,229,255,0.12);
    color: var(--neon2);
    border-color: var(--neon2);
  }

  /* ── ACHIEVEMENT ENHANCEMENTS ── */
  .achievement-card {
    transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
    background: linear-gradient(145deg, var(--surface), #12121a);
  }
  .achievement-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 40px rgba(255,111,255,0.1);
    border-color: rgba(255,111,255,0.35);
  }
  .achievement-icon {
    transition: transform 0.3s ease;
    font-size: 1.4rem;
  }
  .achievement-card:hover .achievement-icon {
    transform: scale(1.15) rotate(5deg);
  }

  /* ── CERT ENHANCEMENTS ── */
  .cert-item {
    transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    background: linear-gradient(145deg, var(--surface), #12121a);
  }
  .cert-item:hover {
    transform: translateX(6px);
    border-color: rgba(0,229,255,0.4);
    box-shadow: -4px 0 20px rgba(0,229,255,0.08);
  }
  .cert-dot {
    box-shadow: 0 0 8px rgba(0,229,255,0.5);
  }

  /* ── CONTACT ENHANCEMENTS ── */
  .contact-link {
    transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    background: linear-gradient(145deg, var(--surface), #12121a);
  }
  .contact-link:hover {
    transform: translateX(6px);
    border-color: rgba(124,111,255,0.4);
    box-shadow: -4px 0 20px rgba(124,111,255,0.08);
  }
  .form-group input, .form-group textarea {
    transition: border-color 0.3s ease, box-shadow 0.3s ease;
  }
  .form-group input:focus, .form-group textarea:focus {
    border-color: var(--neon);
    box-shadow: 0 0 0 3px rgba(124,111,255,0.12);
  }
  .form-submit {
    transition: transform 0.25s ease, box-shadow 0.25s ease, opacity 0.25s ease;
    box-shadow: 0 4px 20px rgba(124,111,255,0.25);
  }
  .form-submit:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 30px rgba(124,111,255,0.4);
    opacity: 1 !important;
  }

  /* ── FOOTER ── */
  footer {
    position: relative; overflow: hidden;
  }
  footer::before {
    content: '';
    position: absolute; top: 0; left: 10%; right: 10%;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--neon), var(--neon2), transparent);
    opacity: 0.5;
  }

  /* ── DECORATIVE CORNER BRACKETS on cards ── */
  .project-card, .achievement-card, .stat-card {
    position: relative;
  }

  /* ── SECTION BACKGROUND SEPARATORS ── */
  #skills, #contact { background: var(--surface); }
  #projects, #achievements, #education { background: var(--bg); }

  /* ── ABOUT SECTION body text ── */
  .about-text p {
    position: relative; padding-left: 0;
    line-height: 1.9;
    color: var(--muted);
  }

  /* ── EDUCATION TIMELINE ── */
  .edu-item {
    transition: background 0.3s ease;
    border-radius: 4px;
    padding: 1.5rem;
    border-bottom: 1px solid var(--border);
    border-left: 2px solid transparent;
    transition: border-color 0.3s ease, background 0.3s ease;
  }
  .edu-item:hover {
    border-left-color: var(--neon);
    background: rgba(124,111,255,0.03);
  }

  /* ── FLOATING PARTICLES in hero ── */
  .particle {
    position: absolute;
    border-radius: 50%;
    pointer-events: none;
    animation: floatParticle var(--dur, 8s) ease-in-out infinite var(--delay, 0s);
    opacity: 0.3;
  }
  @keyframes floatParticle {
    0%, 100% { transform: translate(0, 0); opacity: 0.3; }
    33% { transform: translate(var(--tx1, 20px), var(--ty1, -30px)); opacity: 0.6; }
    66% { transform: translate(var(--tx2, -15px), var(--ty2, 20px)); opacity: 0.4; }
  }

  /* ── MOBILE RESPONSIVE ── */
  @media (max-width: 768px) {
    nav { padding: 1rem 1.5rem; }
    .nav-links { gap: 1.2rem; }
    .hero-inner { flex-direction: column-reverse; gap: 3rem; text-align: center; }
    .hero-text { text-align: center; }
    .hero-tagline { max-width: 100%; }
    .hero-cta { justify-content: center; flex-wrap: wrap; }
    .hero-photo-wrap { width: 220px; margin: 0 auto; }
    .hero-photo-frame { width: 220px; height: 260px; }
    .about-grid { grid-template-columns: 1fr; }
    .about-stats { grid-template-columns: 1fr 1fr; }
    .achievements-grid { grid-template-columns: 1fr; }
    .contact-grid { grid-template-columns: 1fr; }
    .section-inner { padding: 5rem 1.5rem; }
    .edu-item { grid-template-columns: 1fr; gap: 0.5rem; }
    .projects-grid .project-card:nth-child(n) { transition-delay: 0s; }
  }
  @media (max-width: 480px) {
    .about-stats { grid-template-columns: 1fr; }
    .hero-cta { flex-direction: column; align-items: center; }
    .hero { padding: 7rem 1.5rem 4rem; }
  }
"""

# Find the closing style tag (right before </style></head><body>)
style_close = '</style>'
idx = content.find(style_close)
if idx == -1:
    print("ERROR: could not find </style>")
    exit(1)

# Inject extra CSS just before </style>
content = content[:idx] + extra_css + '\n' + content[idx:]
print(f"CSS injected at position {idx}")

# ─────────────── JAVASCRIPT TO INJECT ───────────────
js_code = """
<script>
// ── NAV scroll class ──
window.addEventListener('scroll', () => {
  const nav = document.querySelector('nav');
  if (nav) nav.classList.toggle('scrolled', window.scrollY > 60);
});

// ── Scroll Reveal ──
const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.classList.add('visible');
      revealObserver.unobserve(e.target);
    }
  });
}, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

// Apply reveal classes and observe elements
document.addEventListener('DOMContentLoaded', () => {
  // Section titles and labels
  document.querySelectorAll('.section-title, .section-label').forEach((el, i) => {
    el.classList.add('reveal');
    el.style.transitionDelay = '0s';
    revealObserver.observe(el);
  });

  // Project cards
  document.querySelectorAll('.project-card').forEach((el, i) => {
    el.classList.add('reveal');
    revealObserver.observe(el);
  });

  // Achievement cards
  document.querySelectorAll('.achievement-card').forEach((el, i) => {
    el.classList.add('reveal');
    revealObserver.observe(el);
  });

  // Cert items with stagger
  document.querySelectorAll('.cert-item').forEach((el, i) => {
    el.classList.add('reveal');
    el.style.transitionDelay = (i * 0.08) + 's';
    revealObserver.observe(el);
  });

  // Stat cards
  document.querySelectorAll('.stat-card').forEach((el, i) => {
    el.classList.add('reveal');
    el.style.transitionDelay = (i * 0.1) + 's';
    revealObserver.observe(el);
  });

  // Skill categories
  document.querySelectorAll('.skill-category').forEach((el, i) => {
    el.classList.add('reveal');
    el.style.transitionDelay = (i * 0.07) + 's';
    revealObserver.observe(el);
  });

  // Education items
  document.querySelectorAll('.edu-item').forEach((el, i) => {
    el.classList.add('reveal');
    el.style.transitionDelay = (i * 0.12) + 's';
    revealObserver.observe(el);
  });

  // Contact items
  document.querySelectorAll('.contact-link').forEach((el, i) => {
    el.classList.add('reveal');
    el.style.transitionDelay = (i * 0.08) + 's';
    revealObserver.observe(el);
  });

  // About text
  document.querySelectorAll('.about-text p').forEach((el, i) => {
    el.classList.add('reveal');
    el.style.transitionDelay = (i * 0.12) + 's';
    revealObserver.observe(el);
  });

  // Add floating particles to hero
  const hero = document.querySelector('.hero');
  if (hero) {
    const colors = ['124,111,255', '0,229,255', '255,111,255'];
    for (let i = 0; i < 12; i++) {
      const p = document.createElement('div');
      p.className = 'particle';
      const size = Math.random() * 4 + 2;
      const color = colors[Math.floor(Math.random() * colors.length)];
      p.style.cssText = `
        width: ${size}px;
        height: ${size}px;
        background: rgba(${color}, 0.6);
        left: ${Math.random() * 100}%;
        top: ${Math.random() * 100}%;
        --dur: ${6 + Math.random() * 8}s;
        --delay: ${Math.random() * 4}s;
        --tx1: ${(Math.random() - 0.5) * 60}px;
        --ty1: ${(Math.random() - 0.5) * 60}px;
        --tx2: ${(Math.random() - 0.5) * 60}px;
        --ty2: ${(Math.random() - 0.5) * 60}px;
      `;
      hero.appendChild(p);
    }
  }

  // Typed counter animation for stat cards
  const statNums = document.querySelectorAll('.stat-num');
  const counterObserver = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const el = e.target;
        const target = el.textContent;
        const num = parseFloat(target.replace(/[^0-9.]/g, ''));
        const suffix = target.replace(/[0-9.]/g, '');
        if (!isNaN(num) && num > 0) {
          let start = 0;
          const duration = 1200;
          const step = (timestamp) => {
            if (!start) start = timestamp;
            const progress = Math.min((timestamp - start) / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3);
            const current = (num * eased).toFixed(num % 1 !== 0 ? 1 : 0);
            el.textContent = current + suffix;
            if (progress < 1) requestAnimationFrame(step);
          };
          requestAnimationFrame(step);
        }
        counterObserver.unobserve(el);
      }
    });
  }, { threshold: 0.5 });
  statNums.forEach(el => counterObserver.observe(el));
});

// ── Active nav highlight on scroll ──
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav-links a[href^="#"]');
window.addEventListener('scroll', () => {
  let current = '';
  sections.forEach(section => {
    if (window.scrollY >= section.offsetTop - 120) {
      current = section.id;
    }
  });
  navLinks.forEach(link => {
    link.style.color = link.getAttribute('href') === '#' + current ? 'var(--neon2)' : '';
  });
}, { passive: true });
</script>
"""

# Inject JS just before the closing </body> tag
body_close = '</body>'
idx2 = content.rfind(body_close)
if idx2 == -1:
    print("ERROR: could not find </body>")
    exit(1)

# Insert JS before the existing <script type=module src=app.js> if possible; just before </body>
script_tag = '<script type="module" src="app.js"></script>'
script_idx = content.rfind(script_tag)
if script_idx != -1:
    # Insert before app.js script
    content = content[:script_idx] + js_code + '\n' + content[script_idx:]
else:
    content = content[:idx2] + js_code + '\n' + content[idx2:]

print("JS injected")

# ─── Also add scroll indicator to hero and footer ───
# Add hero scroll indicator if not present
hero_inner_close = '</div>\n  </div>\n</section>\n\n<section id="about"'
hero_scroll_html = """
  <div class="hero-scroll">
    <span>Scroll</span>
    <div class="scroll-arrow"></div>
  </div>"""
# The hero section ends before <section id="about"> 
# It may already have a scroll indicator - check
if 'hero-scroll' not in content:
    # Find end of hero section by looking for first </section> after hero
    hero_start = content.find('<section class="hero"')
    if hero_start != -1:
        hero_end = content.find('</section>', hero_start)
        if hero_end != -1:
            content = content[:hero_end] + hero_scroll_html + '\n' + content[hero_end:]
            print("Hero scroll indicator added")

# Add footer if not present
if '<footer>' not in content:
    # Insert footer before </body>
    body_close_idx = content.rfind('</body>')
    footer_html = """
<footer>
  <p>ATHUL SAJEEV &nbsp;·&nbsp; CS Engineer &amp; AI Enthusiast &nbsp;·&nbsp; Built with passion</p>
</footer>
"""
    content = content[:body_close_idx] + footer_html + content[body_close_idx:]
    print("Footer added")

with open(path, 'w', encoding='utf-8', newline='\n') as f:
    f.write(content)

print(f"Done. File size: {len(content):,} bytes")
