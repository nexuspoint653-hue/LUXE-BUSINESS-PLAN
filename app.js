(() => {
  const EASE = 'cubic-bezier(0.16, 1, 0.3, 1)';
  const LS_BOOKINGS = 'metroBookings';
  const LS_SIGNUPS = 'metroEmailSignups';

  // TODO: Connect to real backend API on all localStorage operations
  const readJSON = (key, fallback = []) => {
    try { return JSON.parse(localStorage.getItem(key) || JSON.stringify(fallback)); }
    catch { return fallback; }
  };
  const writeJSON = (key, data) => localStorage.setItem(key, JSON.stringify(data));

  const qs = (s, p = document) => p.querySelector(s);
  const qsa = (s, p = document) => [...p.querySelectorAll(s)];

  function initGlobalNav() {
    const header = qs('.site-header');
    const toggle = qs('[data-menu-toggle]');
    const overlay = qs('[data-mobile-overlay]');
    if (header) {
      const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 10);
      onScroll();
      window.addEventListener('scroll', onScroll);
    }
    if (toggle && overlay) {
      toggle.addEventListener('click', () => overlay.classList.toggle('open'));
      qsa('a', overlay).forEach((a) => a.addEventListener('click', () => overlay.classList.remove('open')));
    }
    qsa('a[href^="#"]').forEach((a) => {
      a.addEventListener('click', (e) => {
        const id = a.getAttribute('href');
        const target = id && id.length > 1 ? qs(id) : null;
        if (target) {
          e.preventDefault();
          target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      });
    });
  }

  function initGearSelector() {
    const row = qs('[data-gear-row]');
    const detail = qs('[data-service-detail]');
    if (!row || !detail) return;
    const serviceDetails = {
      brakes: ['Brake Service', 'Complete brake inspections, rotor resurfacing, and premium pad replacement with safety-first diagnostics.'],
      oil: ['Oil Change', '$55 full synthetic oil change with filter and quality top-off checks in under 30 minutes.'],
      diag: ['Engine Diagnostics', 'Same-day scan and deep diagnostics to isolate warning lights, idle issues, and hidden faults.'],
      tires: ['Tire Service', 'New and used tire installation, patching, balancing, and seasonal swaps for every budget.'],
      trans: ['Transmission', 'Automatic and manual transmission inspections, maintenance, and repair with transparent estimates.'],
      ac: ['A/C & Heating', 'Cabin climate diagnostics and recharge service to keep you comfortable all year.']
    };
    const items = qsa('.gear-item', row);
    items.forEach((item, index) => {
      item.addEventListener('click', () => {
        items.forEach((x) => x.classList.remove('active', 'neighbor-spin'));
        item.classList.add('active');
        if (items[index - 1]) items[index - 1].classList.add('neighbor-spin');
        if (items[index + 1]) items[index + 1].classList.add('neighbor-spin');
        const [title, text] = serviceDetails[item.dataset.service] || ['Service', 'Book your next appointment now.'];
        detail.innerHTML = `<h3>${title}</h3><p>${text}</p><a class="btn btn-primary" href="booking.html">Book This Service</a>`;
      });
    });
  }

  function initServiceReel() {
    const track = qs('[data-reel]');
    if (!track) return;
    track.innerHTML += track.innerHTML;
  }

  function initStepsObserver() {
    const steps = qsa('.step-card');
    if (!steps.length) return;
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          steps.forEach((s) => s.classList.remove('active'));
          entry.target.classList.add('active');
        }
      });
    }, { threshold: 0.55 });
    steps.forEach((step) => obs.observe(step));
  }

  function initReviewsSlider() {
    const slider = qs('[data-slider]');
    if (!slider) return;
    const track = qs('[data-review-track]');
    const viewport = qs('.review-viewport', slider);
    const cards = qsa('.review-card', track);
    const prev = qs('[data-prev]');
    const next = qs('[data-next]');
    const dotsWrap = qs('[data-dots]');
    let idx = 0;
    const perView = () => window.innerWidth < 980 ? 1 : 3;
    const pages = () => Math.max(1, cards.length - perView() + 1);
    const render = () => {
      const gap = 16;
      const viewportWidth = viewport?.getBoundingClientRect().width || 0;
      const cardWidth = perView() === 1
        ? viewportWidth
        : (viewportWidth - gap * (perView() - 1)) / perView();
      cards.forEach((card) => { card.style.width = `${cardWidth}px`; });
      track.style.transition = `transform .45s ${EASE}`;
      track.style.transform = `translateX(${-idx * (cardWidth + gap)}px)`;
      qsa('button', dotsWrap).forEach((d, i) => d.classList.toggle('active', i === idx));
    };
    const buildDots = () => {
      dotsWrap.innerHTML = '';
      for (let i = 0; i < pages(); i++) {
        const b = document.createElement('button');
        b.type = 'button';
        b.addEventListener('click', () => { idx = i; render(); });
        dotsWrap.appendChild(b);
      }
      render();
    };
    prev?.addEventListener('click', () => { idx = (idx - 1 + pages()) % pages(); render(); });
    next?.addEventListener('click', () => { idx = (idx + 1) % pages(); render(); });
    let timer = setInterval(() => { idx = (idx + 1) % pages(); render(); }, 4000);
    slider.addEventListener('mouseenter', () => clearInterval(timer));
    slider.addEventListener('mouseleave', () => timer = setInterval(() => { idx = (idx + 1) % pages(); render(); }, 4000));
    window.addEventListener('resize', buildDots);
    buildDots();
  }

  function initSignupForm() {
    const form = qs('[data-signup-form]');
    const card = qs('[data-signup-card]');
    if (!form || !card) return;
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const email = new FormData(form).get('email')?.toString().trim();
      if (!email) return;
      const list = readJSON(LS_SIGNUPS, []);
      list.push({ email, timestamp: new Date().toISOString() });
      writeJSON(LS_SIGNUPS, list);
      card.innerHTML = '<h2>Thanks! One more thing — we\'d love your review.</h2><a class="btn btn-primary" href="https://google.com" target="_blank" rel="noreferrer">Leave a Google Review</a>';
    });
  }

  function initBooking() {
    const form = qs('[data-booking-form]');
    if (!form) return;

    const steps = qsa('.booking-step', form);
    const dots = qsa('.booking-progress .dot');
    const fill = qs('[data-progress-fill]');
    const serviceCards = qsa('.service-select', form);
    const calendarEl = qs('[data-calendar]');
    const timeGrid = qs('[data-time-grid]');
    const confirmCard = qs('[data-confirm-card]');

    const state = { step: 1, service: '', date: '', time: '', name: '', phone: '', email: '', year: '', make: '', model: '', notes: '' };
    let current = new Date();

    function goto(step) {
      state.step = Math.max(1, Math.min(4, step));
      steps.forEach((s) => s.classList.toggle('active', Number(s.dataset.step) === state.step));
      dots.forEach((d, i) => d.classList.toggle('active', i < state.step));
      if (fill) fill.style.width = `${((state.step - 1) / 3) * 100}%`;
      updateNavButtons();
      if (state.step === 4) {
        confirmCard.innerHTML = `<p><strong>Service:</strong> ${state.service}</p><p><strong>Date:</strong> ${state.date}</p><p><strong>Time:</strong> ${state.time}</p><p><strong>Name:</strong> ${state.name}</p><p><strong>Vehicle:</strong> ${state.year} ${state.make} ${state.model}</p>`;
      }
    }

    function updateNavButtons() {
      qsa('[data-step="1"] [data-next]', form)[0].disabled = !state.service;
      qsa('[data-step="2"] [data-next]', form)[0].disabled = !(state.date && state.time);
    }

    serviceCards.forEach((c) => c.addEventListener('click', () => {
      serviceCards.forEach((x) => x.classList.remove('selected'));
      c.classList.add('selected');
      state.service = c.dataset.value || '';
      updateNavButtons();
    }));

    function renderCalendar() {
      const month = current.getMonth();
      const year = current.getFullYear();
      const first = new Date(year, month, 1);
      const last = new Date(year, month + 1, 0);
      const start = first.getDay();
      const total = last.getDate();
      calendarEl.innerHTML = '';
      const header = document.createElement('div');
      header.className = 'calendar-header';
      const prev = document.createElement('button'); prev.type = 'button'; prev.className = 'btn btn-outline'; prev.textContent = '←';
      const next = document.createElement('button'); next.type = 'button'; next.className = 'btn btn-outline'; next.textContent = '→';
      const title = document.createElement('h3');
      title.textContent = current.toLocaleString('en-US', { month: 'long', year: 'numeric' });
      header.append(prev, title, next);

      const grid = document.createElement('div');
      grid.className = 'calendar-grid';
      ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].forEach((n) => {
        const d = document.createElement('div'); d.className = 'day-name'; d.textContent = n; grid.appendChild(d);
      });
      for (let i = 0; i < start; i++) {
        const empty = document.createElement('div');
        grid.appendChild(empty);
      }
      const today = new Date(); today.setHours(0,0,0,0);
      for (let day = 1; day <= total; day++) {
        const date = new Date(year, month, day);
        const cell = document.createElement('button');
        cell.type = 'button';
        cell.className = 'day';
        cell.textContent = String(day);
        const iso = date.toISOString().slice(0, 10);
        if (date < today) cell.classList.add('disabled');
        if (iso === new Date().toISOString().slice(0,10)) cell.classList.add('today');
        if (state.date === iso) cell.classList.add('selected');
        cell.addEventListener('click', () => {
          if (cell.classList.contains('disabled')) return;
          state.date = iso;
          qsa('.day', grid).forEach((d) => d.classList.remove('selected'));
          cell.classList.add('selected');
          updateNavButtons();
        });
        grid.appendChild(cell);
      }
      prev.addEventListener('click', () => { current = new Date(year, month - 1, 1); renderCalendar(); });
      next.addEventListener('click', () => { current = new Date(year, month + 1, 1); renderCalendar(); });
      calendarEl.append(header, grid);
    }

    function renderTimes() {
      const slots = ['8:00 AM','9:00 AM','10:00 AM','11:00 AM','12:00 PM','1:00 PM','2:00 PM','3:00 PM','4:00 PM','5:00 PM'];
      timeGrid.innerHTML = '';
      slots.forEach((t) => {
        const b = document.createElement('button'); b.type = 'button'; b.className = 'time-slot'; b.textContent = t;
        if (state.time === t) b.classList.add('selected');
        b.addEventListener('click', () => {
          state.time = t;
          qsa('.time-slot', timeGrid).forEach((x) => x.classList.remove('selected'));
          b.classList.add('selected');
          updateNavButtons();
        });
        timeGrid.appendChild(b);
      });
    }

    qsa('[data-next]', form).forEach((btn) => btn.addEventListener('click', () => {
      if (state.step === 3) {
        const requiredInputs = qsa('[name=\"name\"], [name=\"phone\"], [name=\"email\"], [name=\"year\"], [name=\"make\"], [name=\"model\"]', form);
        if (!requiredInputs.every((input) => input.checkValidity())) {
          form.reportValidity();
          return;
        }
        const fd = new FormData(form);
        state.name = String(fd.get('name') || '');
        state.phone = String(fd.get('phone') || '');
        state.email = String(fd.get('email') || '');
        state.year = String(fd.get('year') || '');
        state.make = String(fd.get('make') || '');
        state.model = String(fd.get('model') || '');
        state.notes = String(fd.get('notes') || '');
      }
      goto(state.step + 1);
    }));
    qsa('[data-back]', form).forEach((btn) => btn.addEventListener('click', () => goto(state.step - 1)));

    const phoneInput = qs('[data-phone]', form);
    if (phoneInput) phoneInput.addEventListener('input', () => {
      const n = phoneInput.value.replace(/\D/g, '').slice(0, 10);
      const p1 = n.slice(0,3), p2 = n.slice(3,6), p3 = n.slice(6,10);
      phoneInput.value = n.length > 6 ? `(${p1}) ${p2}-${p3}` : n.length > 3 ? `(${p1}) ${p2}` : p1;
    });

    const email = qs('input[name="email"]', form);
    if (email) email.addEventListener('blur', () => {
      if (!email.value) return;
      email.setCustomValidity(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value) ? '' : 'Please enter a valid email.');
      email.reportValidity();
    });

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const id = Math.random().toString(36).slice(2, 8).toUpperCase();
      const bookings = readJSON(LS_BOOKINGS, []);
      bookings.push({ id, ...state, timestamp: new Date().toISOString(), status: 'Pending' });
      writeJSON(LS_BOOKINGS, bookings);
      runConfetti();
      const step4 = qs('[data-step="4"]', form);
      step4.innerHTML = `<div class="confirm-card"><h2>You're booked! Check your email for confirmation.</h2><p>We'll call to confirm within 1 hour.</p><p><strong>Booking ID:</strong> ${id}</p></div>`;
    });

    renderCalendar();
    renderTimes();
    goto(1);
  }

  function runConfetti() {
    const canvas = qs('#confetti-canvas');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    const dpr = window.devicePixelRatio || 1;
    const resize = () => {
      canvas.width = innerWidth * dpr;
      canvas.height = innerHeight * dpr;
      canvas.style.width = `${innerWidth}px`;
      canvas.style.height = `${innerHeight}px`;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    const particles = Array.from({ length: 140 }, () => ({ x: Math.random() * innerWidth, y: -20 - Math.random() * innerHeight, w: 6 + Math.random() * 6, h: 8 + Math.random() * 8, v: 2 + Math.random() * 6, vx: -2 + Math.random() * 4, c: Math.random() > .5 ? '#D0121C' : '#F5F5F5' }));
    let frame = 0;
    (function tick() {
      frame++;
      ctx.clearRect(0, 0, innerWidth, innerHeight);
      particles.forEach((p) => {
        p.y += p.v;
        p.x += p.vx;
        ctx.fillStyle = p.c;
        ctx.fillRect(p.x, p.y, p.w, p.h);
      });
      if (frame < 150) requestAnimationFrame(tick); else ctx.clearRect(0, 0, innerWidth, innerHeight);
    })();
  }

  function initAdmin() {
    const loginWrap = qs('[data-admin-login]');
    const dash = qs('[data-admin-dashboard]');
    if (!loginWrap || !dash) return;

    const loginForm = qs('[data-admin-login-form]');
    const error = qs('[data-admin-error]');
    const logout = qs('[data-admin-logout]');

    const showDash = () => {
      loginWrap.classList.add('hidden');
      dash.classList.remove('hidden');
      renderAdmin();
    };

    if (localStorage.getItem('adminLoggedIn') === 'true') showDash();

    loginForm?.addEventListener('submit', (e) => {
      e.preventDefault();
      const fd = new FormData(loginForm);
      const email = String(fd.get('email') || '').trim();
      const pass = String(fd.get('password') || '').trim();
      if (email === 'admin' && pass === 'metro2026') {
        localStorage.setItem('adminLoggedIn', 'true');
        error.textContent = '';
        showDash();
      } else error.textContent = 'Invalid credentials. Use admin / metro2026';
    });

    logout?.addEventListener('click', () => {
      localStorage.removeItem('adminLoggedIn');
      dash.classList.add('hidden');
      loginWrap.classList.remove('hidden');
    });

    function renderAdmin() {
      const bookings = readJSON(LS_BOOKINGS, []);
      const signups = readJSON(LS_SIGNUPS, []);
      const today = new Date().toISOString().slice(0, 10);
      const weekOut = new Date(); weekOut.setDate(weekOut.getDate() + 7);

      qs('[data-stat-total]').textContent = String(bookings.length);
      qs('[data-stat-today]').textContent = String(bookings.filter((b) => b.date === today).length);
      qs('[data-stat-pending]').textContent = String(bookings.filter((b) => b.status === 'Pending').length);
      qs('[data-stat-week]').textContent = String(bookings.filter((b) => b.date && new Date(b.date) <= weekOut).length);

      const body = qs('[data-bookings-body]');
      const svcFilter = qs('[data-filter-service]');
      const statusFilter = qs('[data-filter-status]');
      const dateFilter = qs('[data-filter-date]');
      const searchFilter = qs('[data-filter-search]');
      const uniqueServices = [...new Set(bookings.map((b) => b.service).filter(Boolean))];
      svcFilter.innerHTML = '<option value="">All Services</option>' + uniqueServices.map((s) => `<option>${s}</option>`).join('');

      const redraw = () => {
        const s = (searchFilter.value || '').toLowerCase();
        const f = bookings.filter((b) =>
          (!svcFilter.value || b.service === svcFilter.value) &&
          (!statusFilter.value || b.status === statusFilter.value) &&
          (!dateFilter.value || b.date === dateFilter.value) &&
          (!s || (b.name || '').toLowerCase().includes(s) || (b.phone || '').toLowerCase().includes(s))
        );
        body.innerHTML = f.map((b) => `<tr>
          <td>${b.id}</td><td>${b.name || ''}</td><td>${b.phone || ''}</td><td>${b.service || ''}</td><td>${b.date || ''}</td><td>${b.time || ''}</td>
          <td>${[b.year,b.make,b.model].filter(Boolean).join(' ')}</td>
          <td><span class="badge ${b.status}">${b.status}</span></td>
          <td>
            <button class="action-btn" data-confirm="${b.id}">Confirm</button>
            <a class="action-btn" href="tel:${(b.phone || '').replace(/\D/g, '')}" style="display:inline-flex;align-items:center;gap:6px"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" width="14" height="14" aria-hidden="true"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07 19.5 19.5 0 01-6-6 19.79 19.79 0 01-3.07-8.67A2 2 0 014.11 2h3a2 2 0 012 1.72 12.84 12.84 0 00.7 2.81 2 2 0 01-.45 2.11L8.09 9.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45 12.84 12.84 0 002.81.7A2 2 0 0122 16.92z"/></svg>Call</a>
            <button class="action-btn" data-delete="${b.id}">Delete</button>
          </td>
        </tr>`).join('');

        qsa('[data-confirm]', body).forEach((btn) => btn.addEventListener('click', () => updateStatus(btn.dataset.confirm, 'Confirmed')));
        qsa('[data-delete]', body).forEach((btn) => btn.addEventListener('click', () => deleteBooking(btn.dataset.delete)));
      };

      const updateStatus = (id, status) => {
        const next = readJSON(LS_BOOKINGS, []).map((b) => b.id === id ? { ...b, status } : b);
        writeJSON(LS_BOOKINGS, next);
        renderAdmin();
      };
      const deleteBooking = (id) => {
        const next = readJSON(LS_BOOKINGS, []).filter((b) => b.id !== id);
        writeJSON(LS_BOOKINGS, next);
        renderAdmin();
      };

      [svcFilter, statusFilter, dateFilter, searchFilter].forEach((el) => el.addEventListener('input', redraw));
      redraw();

      const signupsBody = qs('[data-signups-body]');
      signupsBody.innerHTML = signups.map((s) => `<tr><td>${s.email}</td><td>${new Date(s.timestamp).toLocaleString()}</td></tr>`).join('') || '<tr><td colspan="2">No signups yet.</td></tr>';
    }
  }

  initGlobalNav();
  initGearSelector();
  initServiceReel();
  initStepsObserver();
  initReviewsSlider();
  initSignupForm();
  initBooking();
  initAdmin();
})();
