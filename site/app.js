(() => {
  const $ = (id) => document.getElementById(id);
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch { return store.mem[k] ?? null; } },
    set(k, v) { store.mem[k] = v; try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
    del(k) { delete store.mem[k]; try { localStorage.removeItem(k); } catch {} },
    mem: {},
  };
  const TOTAL_TIME = 20 * 60;
  const state = { profile: {}, answers: {}, cur: 0, left: TOTAL_TIME, timer: null, started: 0 };
  const items = ORDER.map((i) => QUESTIONS[i]);
  let uid = 0;

  $("year").textContent = new Date().getFullYear();

  // ---------- Navigation ----------
  function show(id) {
    document.querySelectorAll(".screen").forEach((s) => s.classList.toggle("active", s.id === id));
    const inQuiz = id === "quiz";
    $("progressWrap").hidden = !inQuiz;
    $("timer").hidden = !inQuiz;
    window.scrollTo(0, 0);
  }
  document.querySelectorAll("[data-go]").forEach((el) =>
    el.addEventListener("click", (e) => { e.preventDefault(); if (!state.timer) show(el.dataset.go); })
  );
  document.querySelectorAll(".choices").forEach((group) =>
    group.querySelectorAll(".choice").forEach((btn) =>
      btn.addEventListener("click", () => {
        group.querySelectorAll(".choice").forEach((b) => b.classList.remove("sel"));
        btn.classList.add("sel");
        state.profile[group.dataset.field] = btn.textContent;
        setTimeout(() => show(group.dataset.next), 180);
      })
    )
  );

  // Lien d'invitation : petit message d'accueil
  if (new URLSearchParams(location.search).has("ref")) {
    const p = document.createElement("p");
    p.className = "muted";
    p.textContent = "Un ami vous a invité à relever le défi. Ferez-vous mieux ?";
    document.querySelector(".hero .lead").after(p);
  }

  // ---------- Dessin des figures ----------
  const LAYOUT = {
    1: [[50, 50]], 2: [[30, 50], [70, 50]], 3: [[50, 28], [28, 70], [72, 70]],
    4: [[30, 30], [70, 30], [30, 70], [70, 70]],
    5: [[27, 27], [73, 27], [50, 50], [27, 73], [73, 73]],
    6: [[22, 33], [50, 33], [78, 33], [22, 67], [50, 67], [78, 67]],
  };
  const SIZE = { 1: 26, 2: 15, 3: 14, 4: 14, 5: 11, 6: 11 };

  function shape(s, x, y, r, fill) {
    const a = `fill="${fill}" stroke="#1c1b29" stroke-width="2.5" stroke-linejoin="round"`;
    const pts = (arr) => arr.map(([px, py]) => `${x + px},${y + py}`).join(" ");
    switch (s) {
      case "circle": return `<circle cx="${x}" cy="${y}" r="${r}" ${a}/>`;
      case "square": return `<rect x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}" ${a}/>`;
      case "triangle": return `<polygon points="${pts([[0, -r], [r, r * 0.85], [-r, r * 0.85]])}" ${a}/>`;
      case "diamond": return `<polygon points="${pts([[0, -r], [r, 0], [0, r], [-r, 0]])}" ${a}/>`;
      case "arrow": return `<polygon points="${pts([[0, -r], [r * 0.7, -r * 0.1], [r * 0.28, -r * 0.1], [r * 0.28, r], [-r * 0.28, r], [-r * 0.28, -r * 0.1], [-r * 0.7, -r * 0.1]])}" ${a}/>`;
    }
  }

  function figure(c) {
    const id = "g" + uid++;
    const fill = c.f === "solid" ? "#5b3df5" : c.f === "empty" ? "#fff" : `url(#${id})`;
    const body = LAYOUT[c.n].map(([x, y]) => shape(c.s, x, y, SIZE[c.n], fill)).join("");
    return `<svg viewBox="0 0 100 100" aria-hidden="true">
      <defs><linearGradient id="${id}"><stop offset="50%" stop-color="#5b3df5"/><stop offset="50%" stop-color="#fff"/></linearGradient></defs>
      <g transform="rotate(${c.r || 0} 50 50)">${body}</g></svg>`;
  }

  // ---------- Quiz ----------
  const shuffle = (a) => a.map((v) => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map((v) => v[1]);
  // Options mélangées une seule fois par session.
  items.forEach((q) => {
    q._opts = q.cat === "matrix"
      ? shuffle([{ v: q.answer, ok: true }, ...q.wrong.map((v) => ({ v, ok: false }))])
      : shuffle(q.options.map((v) => ({ v, ok: v === q.answer })));
  });

  function render() {
    const q = items[state.cur];
    $("qnum").textContent = `Question ${state.cur + 1} sur ${items.length}`;
    $("qtext").textContent = q.text;
    $("progressBar").style.width = `${(Object.keys(state.answers).length / items.length) * 100}%`;

    if (q.cat === "matrix") {
      $("qvisual").innerHTML = `<div class="matrix">${q.grid.map((c) => `<div class="cell">${figure(c)}</div>`).join("")}<div class="cell q">?</div></div>`;
    } else if (q.cat === "series") {
      $("qvisual").innerHTML = `<div class="series">${q.display}</div>`;
    } else $("qvisual").innerHTML = "";

    const box = $("options");
    box.className = "options" + (q.cat === "matrix" ? " visual" : "");
    box.innerHTML = "";
    q._opts.forEach((o, i) => {
      const b = document.createElement("button");
      b.className = "opt" + (q.cat === "matrix" ? " vis" : "") + (state.answers[state.cur] === i ? " sel" : "");
      b.innerHTML = q.cat === "matrix" ? figure(o.v) : o.v;
      b.addEventListener("click", () => pick(i));
      box.appendChild(b);
    });

    $("prevBtn").style.visibility = state.cur ? "visible" : "hidden";
    $("dots").innerHTML = items.map((_, i) =>
      `<span data-i="${i}" class="${i in state.answers ? "done" : ""} ${i === state.cur ? "cur" : ""}"></span>`).join("");
  }

  function pick(i) {
    state.answers[state.cur] = i;
    render();
    setTimeout(next, 250);
  }

  function next() {
    if (Object.keys(state.answers).length === items.length) return finish();
    // question suivante non répondue
    for (let k = 1; k <= items.length; k++) {
      const j = (state.cur + k) % items.length;
      if (!(j in state.answers)) { state.cur = j; return render(); }
    }
  }

  $("prevBtn").addEventListener("click", () => { if (state.cur) { state.cur--; render(); } });
  $("skipBtn").addEventListener("click", () => { state.cur = (state.cur + 1) % items.length; render(); });
  $("dots").addEventListener("click", (e) => {
    if (e.target.dataset.i) { state.cur = +e.target.dataset.i; render(); }
  });

  function tick() {
    state.left--;
    const m = String(Math.floor(state.left / 60)).padStart(2, "0");
    const s = String(state.left % 60).padStart(2, "0");
    $("timer").textContent = `${m}:${s}`;
    $("timer").classList.toggle("low", state.left <= 60);
    if (state.left <= 0) finish();
  }

  $("startBtn").addEventListener("click", () => {
    Object.assign(state, { answers: {}, cur: 0, left: TOTAL_TIME, started: Date.now() });
    $("timer").textContent = "20:00";
    state.timer = setInterval(tick, 1000);
    show("quiz");
    render();
  });

  // ---------- Score ----------
  function finish() {
    clearInterval(state.timer);
    state.timer = null;
    show("calc");
    const steps = document.querySelectorAll("#calcSteps li");
    steps.forEach((li) => li.classList.remove("on"));
    steps.forEach((li, i) => setTimeout(() => li.classList.add("on"), 700 * (i + 1)));
    setTimeout(showResult, 700 * (steps.length + 1));
  }

  function erf(x) { // approximation d'Abramowitz-Stegun
    const t = 1 / (1 + 0.3275911 * Math.abs(x));
    const y = 1 - ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return x >= 0 ? y : -y;
  }

  function showResult() {
    const cats = { matrix: [0, 0], series: [0, 0], logic: [0, 0] };
    let got = 0, max = 0;
    items.forEach((q, i) => {
      const w = 1 + i / (items.length - 1); // les dernières questions comptent plus
      const ok = i in state.answers && q._opts[state.answers[i]].ok;
      max += w; if (ok) got += w;
      cats[q.cat][1]++; if (ok) cats[q.cat][0]++;
    });
    const raw = got / max;
    const used = (TOTAL_TIME - state.left) / TOTAL_TIME;
    const bonus = raw > 0.5 ? Math.round((1 - used) * 4) : 0;
    const iq = Math.max(65, Math.min(150, Math.round(100 + 15 * ((raw - 0.5) / 0.18)) + bonus));
    const pct = Math.round(50 * (1 + erf((iq - 100) / 15 / Math.SQRT2)));

    const id = crypto.randomUUID();
    // Le résultat voyage dans la référence du paiement pour pouvoir l'envoyer par e-mail après coup.
    const ref = `${id}__${iq}_${pct}_${cats.matrix.join("-")}_${cats.series.join("-")}_${cats.logic.join("-")}`;
    const res = { id, ref, iq, pct, cats, paid: false };
    store.set(STORE_KEY, res);
    showPaywall(res);
  }

  // ---------- Paiement unique (1 €) via SumUp ----------
  const STORE_KEY = "cortexa_result";
  const PAY = window.CORTEXA_PAYMENT || {};
  const SUMUP_SDK = "https://gateway.sumup.com/gateway/ecom/card/v2/sdk.js";

  function showPaywall() {
    $("payMsg").textContent = PAY.sumup ? "" : "Mode démo : paiement SumUp non activé (voir config.js), le résultat se débloque sans payer.";
    $("payForm").hidden = false;
    $("sumup-card").innerHTML = "";
    $("payBtn").disabled = false;
    show("paywall");
  }

  const api = (body) => fetch(PAY.api, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
    .then((r) => r.json());

  function loadSdk() {
    return new Promise((ok, ko) => {
      if (window.SumUpCard) return ok();
      const sc = document.createElement("script");
      sc.src = SUMUP_SDK; sc.onload = ok; sc.onerror = ko;
      document.head.appendChild(sc);
    });
  }

  $("payForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const res = store.get(STORE_KEY);
    if (!res) return show("home");
    const email = $("payEmail").value.trim();
    if (!PAY.sumup) { res.email = ""; return unlock(res); }
    $("payBtn").disabled = true;
    $("payMsg").textContent = "Préparation du paiement…";
    try {
      const { id, error } = await api({ action: "create", ref: res.ref, email });
      if (!id) throw new Error(error);
      res.checkoutId = id; // gardé pour le retour depuis l'appli Bancontact
      store.set(STORE_KEY, res);
      await loadSdk();
      $("payForm").hidden = true;
      $("payMsg").textContent = "";
      window.SumUpCard.mount({
        id: "sumup-card",
        checkoutId: id,
        locale: "fr-FR",
        currency: "EUR",
        amount: "1.00",
        onResponse: async (type) => {
          if (type === "success") return confirmPayment(res, id);
          if (type === "error" || type === "fail") $("payMsg").textContent = "Le paiement a échoué. Vérifiez votre moyen de paiement et réessayez.";
        },
      });
    } catch (err) {
      $("payBtn").disabled = false;
      $("payMsg").textContent = `Paiement indisponible pour le moment${err?.message ? ` (${err.message})` : ""}. Réessayez dans un instant.`;
    }
  });

  async function confirmPayment(res, id) {
    $("payMsg").textContent = "Vérification du paiement…";
    try {
      const data = await api({ action: "confirm", id });
      if (data.paid && data.ref === res.ref) {
        res.email = data.emailSent ? data.email : "";
        return unlock(res);
      }
    } catch { /* vérification impossible */ }
    $("payMsg").textContent = "Le paiement n'a pas pu être confirmé. Si vous avez été débité, contactez-nous.";
    return false;
  }

  function unlock(res) {
    res.paid = true;
    $("emailMsg").textContent = res.email ? `Une copie de votre résultat a été envoyée à ${res.email}.` : "";
    store.set(STORE_KEY, res);
    renderResult(res);
  }

  // Retour sur le site : résultat déjà payé, ou retour depuis Bancontact (appli bancaire).
  (async () => {
    const params = new URLSearchParams(location.search);
    const res = store.get(STORE_KEY);
    if (!res || params.has("ref")) return;
    if (res.paid) { $("emailMsg").textContent = ""; return renderResult(res); }
    if (res.checkoutId && PAY.sumup) {
      const back = params.has("paiement");
      if (back) history.replaceState(null, "", location.pathname);
      if (back) show("paywall");
      const ok = await confirmPayment(res, res.checkoutId);
      if (!ok && !back) $("payMsg").textContent = "";
    }
  })();

  function renderResult({ iq, pct, cats }) {
    $("iq").textContent = iq;
    $("verdict").textContent =
      `Vous faites mieux que ${pct} % de la population. ` +
      (iq >= 130 ? "Résultat exceptionnel !" : iq >= 115 ? "Très bon raisonnement." : iq >= 85 ? "Dans la moyenne." : "Avec un peu d'entraînement, vous progresserez vite.");

    const names = { matrix: "Matrices", series: "Suites logiques", logic: "Logique verbale" };
    $("breakdown").innerHTML = Object.entries(cats).map(([k, [ok, n]]) =>
      `<div class="brow"><b>${names[k]}</b><div class="track"><div style="width:${(ok / n) * 100}%"></div></div><span>${ok}/${n}</span></div>`).join("");

    drawGauss(iq);
    show("result");
  }

  function drawGauss(iq) {
    const W = 520, H = 150, lo = 55, hi = 145;
    const X = (v) => ((v - lo) / (hi - lo)) * W;
    const Y = (v) => H - 25 - Math.exp(-((v - 100) ** 2) / (2 * 15 ** 2)) * (H - 40);
    let d = `M0 ${H - 25}`;
    for (let v = lo; v <= hi; v++) d += ` L${X(v).toFixed(1)} ${Y(v).toFixed(1)}`;
    const area = `${d} L${W} ${H - 25} Z`;
    const mx = X(Math.min(hi, Math.max(lo, iq)));
    const labels = [70, 85, 100, 115, 130].map((v) => `<text x="${X(v)}" y="${H - 6}" text-anchor="middle" font-size="12" fill="#6b6a7d">${v}</text>`).join("");
    $("gauss").innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Position sur la courbe de Gauss">
      <defs><clipPath id="clipL"><rect width="${mx}" height="${H}"/></clipPath></defs>
      <path d="${area}" fill="#e4e2ef"/><path d="${area}" fill="#c9bcff" clip-path="url(#clipL)"/>
      <path d="${d}" fill="none" stroke="#5b3df5" stroke-width="2"/>
      <line x1="${mx}" x2="${mx}" y1="8" y2="${H - 25}" stroke="#5b3df5" stroke-width="2" stroke-dasharray="4 3"/>
      <text x="${mx}" y="12" text-anchor="middle" font-size="12" font-weight="700" fill="#5b3df5">Vous</text>${labels}</svg>`;
  }

  // ---------- Partage ----------
  $("shareBtn").addEventListener("click", async () => {
    const url = new URL(location.href);
    url.search = "?ref=invite";
    url.hash = "";
    const text = `J'ai obtenu ${$("iq").textContent} au test de QI Cortexa. Et toi ?`;
    try { await navigator.share({ title: "Cortexa", text, url: url.href }); return; } catch (e) { if (e.name === "AbortError") return; }
    try { await navigator.clipboard.writeText(`${text} ${url.href}`); $("shareMsg").textContent = "Lien copié !"; }
    catch { $("shareMsg").textContent = `${text} ${url.href}`; }
  });
  $("retryBtn").addEventListener("click", () => { store.del(STORE_KEY); show("ready"); });
})();
