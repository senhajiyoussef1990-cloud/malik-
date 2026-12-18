(() => {
  const $ = (id) => document.getElementById(id);
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch { return store.mem[k] ?? null; } },
    set(k, v) { store.mem[k] = v; try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
    del(k) { delete store.mem[k]; try { localStorage.removeItem(k); } catch {} },
    mem: {},
  };
  const TOTAL_TIME = 20 * 60;
  const state = { profile: {}, answers: {}, cur: 0, left: TOTAL_TIME, timer: null, started: 0, screen: "home", payMsg: "", result: null, showEmail: false };
  let items = drawTest();
  let uid = 0;

  // ---------- Langue ----------
  const LANG_KEY = "monqi_lang";
  // Adresses par langue sur le vrai site : /, /fr/, /nl/, /en/ (ailleurs, ex. aperçu, on ne touche pas à l'adresse).
  const PATH_RE = /^\/(fr|nl|en)?\/?$/;
  const onSitePath = PATH_RE.test(location.pathname);
  const SITE = "https://www.monqitest.com";
  const BRAIN_SLUG = { fr: "age-cerebral", nl: "hersenleeftijd", en: "brain-age" };
  function pickLang() {
    const fromPath = location.pathname.match(PATH_RE)?.[1];
    if (fromPath) return fromPath;
    const q = new URLSearchParams(location.search).get("lang");
    if (LANGS.includes(q)) return q;
    const saved = store.get(LANG_KEY);
    if (LANGS.includes(saved)) return saved;
    for (const l of navigator.languages || [navigator.language || ""]) {
      const code = (l || "").slice(0, 2).toLowerCase();
      if (LANGS.includes(code)) return code;
    }
    return "fr";
  }
  let lang = pickLang();

  // t("clé", {variable: valeur}) : texte traduit ; repli sur le français.
  const t = (key, vars = {}) =>
    (T[lang][key] ?? T.fr[key] ?? key).replace(/\{(\w+)\}/g, (_, v) => vars[v] ?? "");
  const fmtNum = (n) => new Intl.NumberFormat(NUM_LOCALE[lang]).format(n);

  function applyLang() {
    document.documentElement.lang = lang;
    document.title = t("title");
    document.querySelector('meta[name="description"]').content = t("desc");
    $("canonical").href = location.pathname === "/" ? `${SITE}/` : `${SITE}/${lang}/`;
    document.querySelector('meta[property="og:title"]').content = t("title");
    document.querySelector('meta[property="og:description"]').content = t("desc");
    $("brainLink").href = onSitePath ? `/${lang}/${BRAIN_SLUG[lang]}/` : `brain.html?lang=${lang}`;
    document.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
    document.querySelectorAll("[data-i18n-html]").forEach((el) => { el.innerHTML = t(el.dataset.i18nHtml); }); // textes internes uniquement
    document.querySelectorAll("[data-i18n-ph]").forEach((el) => { el.placeholder = t(el.dataset.i18nPh); });
    document.querySelectorAll("#langs button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
    $("payMsg").textContent = state.payMsg ? t(state.payMsg) : "";
    if (state.screen === "quiz") render();
    if (state.screen === "result" && state.result) renderResult(state.result);
  }

  $("langs").addEventListener("click", (e) => {
    const l = e.target.closest("button")?.dataset.lang;
    if (!l || l === lang) return;
    lang = l;
    store.set(LANG_KEY, lang);
    if (onSitePath) history.replaceState(null, "", `/${lang}/${location.search}${location.hash}`);
    applyLang();
  });

  $("year").textContent = new Date().getFullYear();

  // ---------- Navigation ----------
  function show(id) {
    state.screen = id;
    document.body.dataset.screen = id;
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
        state.profile[group.dataset.field] = btn.dataset.v;
        setTimeout(() => show(group.dataset.next), 180);
      })
    )
  );

  // Lien d'invitation : petit message d'accueil
  if (new URLSearchParams(location.search).has("ref")) $("invited").hidden = false;

  // ---------- Dessin des figures ----------
  const LAYOUT = {
    1: [[50, 50]], 2: [[30, 50], [70, 50]], 3: [[50, 28], [28, 70], [72, 70]],
    4: [[30, 30], [70, 30], [30, 70], [70, 70]],
    5: [[27, 27], [73, 27], [50, 50], [27, 73], [73, 73]],
    6: [[22, 33], [50, 33], [78, 33], [22, 67], [50, 67], [78, 67]],
  };
  const SIZE = { 1: 26, 2: 15, 3: 14, 4: 14, 5: 11, 6: 11 };

  function shape(s, x, y, r, fill) {
    const a = `fill="${fill}" stroke="#1b2540" stroke-width="2.5" stroke-linejoin="round"`;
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
    const fill = c.f === "solid" ? "#2f6bff" : c.f === "empty" ? "#fff" : `url(#${id})`;
    const body = LAYOUT[c.n].map(([x, y]) => shape(c.s, x, y, SIZE[c.n], fill)).join("");
    return `<svg viewBox="0 0 100 100" aria-hidden="true">
      <defs><linearGradient id="${id}"><stop offset="50%" stop-color="#2f6bff"/><stop offset="50%" stop-color="#fff"/></linearGradient></defs>
      <g transform="rotate(${c.r || 0} 50 50)">${body}</g></svg>`;
  }

  // ---------- Quiz ----------
  const shuffle = (a) => a.map((v) => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map((v) => v[1]);
  // Options mélangées une seule fois par session ; le texte est choisi au moment de l'affichage (langue courante).
  function prepare() {
    items = drawTest(); // nouveau tirage de questions à chaque partie
    items.forEach((q) => {
      q._opts = q.cat === "matrix"
        ? shuffle([{ v: q.answer, ok: true }, ...q.wrong.map((v) => ({ v, ok: false }))])
        : shuffle((q.options || q.t.fr.o).map((_, i) => ({ i, ok: i === q.a })));
    });
  }
  prepare();

  const qText = (q) => (q.t ? (q.t[lang] || q.t.fr).q : t(q.tk));
  const optLabel = (q, o) => (q.cat === "series" ? fmtNum(q.options[o.i]) : (q.t[lang] || q.t.fr).o[o.i]);

  function render() {
    const q = items[state.cur];
    $("qnum").textContent = t("quiz.num", { n: state.cur + 1, total: items.length });
    $("qtext").textContent = qText(q);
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
      if (q.cat === "matrix") b.innerHTML = figure(o.v);
      else b.textContent = optLabel(q, o);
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
    window.monqiStat?.("debut", true);
    prepare();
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
    $("calcTitle").textContent = t("calc.h");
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
    // Le résultat (et la langue) voyagent dans la référence du paiement pour l'envoyer par e-mail après coup.
    const ref = `${id}__${iq}_${pct}_${cats.matrix.join("-")}_${cats.series.join("-")}_${cats.logic.join("-")}_${lang}`;
    const res = { id, ref, iq, pct, cats, paid: false };
    store.set(STORE_KEY, res);
    showPaywall(res);
  }

  // ---------- Paiement unique (0,99 €) via SumUp ----------
  const STORE_KEY = "cortexa_result"; // nom gardé pour retrouver les résultats déjà enregistrés
  const PAY = window.CORTEXA_PAYMENT || {};
  const SUMUP_SDK = "https://gateway.sumup.com/gateway/ecom/card/v2/sdk.js";

  function setPayMsg(key) {
    state.payMsg = key;
    $("payMsg").textContent = key ? t(key) : "";
  }

  function showPaywall() {
    window.monqiStat?.("fin", true);
    setPayMsg(PAY.sumup ? "" : "pay.demo");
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
    setPayMsg("pay.preparing");
    try {
      const { id, error } = await api({ action: "create", ref: res.ref, email });
      if (!id) throw new Error(error);
      res.checkoutId = id; // gardé pour le retour depuis l'appli Bancontact
      store.set(STORE_KEY, res);
      await loadSdk();
      $("payForm").hidden = true;
      setPayMsg("");
      window.SumUpCard.mount({
        id: "sumup-card",
        checkoutId: id,
        locale: SUMUP_LOCALE[lang],
        currency: "EUR",
        amount: "0.99",
        onResponse: async (type) => {
          if (type === "success") return confirmPayment(res, id);
          if (type === "error" || type === "fail") setPayMsg("pay.failed");
        },
      });
    } catch {
      $("payBtn").disabled = false;
      setPayMsg("pay.unavailable");
    }
  });

  async function confirmPayment(res, id) {
    setPayMsg("calc.verify");
    try {
      const data = await api({ action: "confirm", id });
      if (data.paid && data.ref === res.ref) {
        res.email = data.emailSent ? data.email : "";
        return unlock(res);
      }
    } catch { /* vérification impossible */ }
    setPayMsg("pay.unconfirmed");
    return false;
  }

  function unlock(res) {
    res.paid = true;
    store.set(STORE_KEY, res);
    setPayMsg("");
    state.showEmail = true;
    renderResult(res);
  }

  function renderResult(res) {
    const { iq, pct, cats } = res;
    state.result = res;
    $("iq").textContent = iq;
    $("verdict").textContent = `${t("res.better", { pct })} ` +
      t(iq >= 130 ? "res.v130" : iq >= 115 ? "res.v115" : iq >= 85 ? "res.v85" : "res.vlow");
    $("emailMsg").textContent = state.showEmail && res.email ? t("res.sent", { email: res.email }) : "";

    $("breakdown").innerHTML = Object.entries(cats).map(([k, [ok, n]]) =>
      `<div class="brow"><b>${t("cat." + k)}</b><div class="track"><div style="width:${(ok / n) * 100}%"></div></div><span>${ok}/${n}</span></div>`).join("");

    drawGauss(iq);
    if (state.screen !== "result") show("result");
  }

  function drawGauss(iq) {
    const W = 520, H = 150, lo = 55, hi = 145;
    const X = (v) => ((v - lo) / (hi - lo)) * W;
    const Y = (v) => H - 25 - Math.exp(-((v - 100) ** 2) / (2 * 15 ** 2)) * (H - 40);
    let d = `M0 ${H - 25}`;
    for (let v = lo; v <= hi; v++) d += ` L${X(v).toFixed(1)} ${Y(v).toFixed(1)}`;
    const area = `${d} L${W} ${H - 25} Z`;
    const mx = X(Math.min(hi, Math.max(lo, iq)));
    const labels = [70, 85, 100, 115, 130].map((v) => `<text x="${X(v)}" y="${H - 6}" text-anchor="middle" font-size="12" fill="#5d6b88">${v}</text>`).join("");
    $("gauss").innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${t("res.gauss")}">
      <defs><clipPath id="clipL"><rect width="${mx}" height="${H}"/></clipPath></defs>
      <path d="${area}" fill="#e3ebf7"/><path d="${area}" fill="#b9cfff" clip-path="url(#clipL)"/>
      <path d="${d}" fill="none" stroke="#2f6bff" stroke-width="2"/>
      <line x1="${mx}" x2="${mx}" y1="8" y2="${H - 25}" stroke="#2f6bff" stroke-width="2" stroke-dasharray="4 3"/>
      <text x="${mx}" y="12" text-anchor="middle" font-size="12" font-weight="700" fill="#2f6bff">${t("res.you")}</text>${labels}</svg>`;
  }

  // ---------- Partage ----------
  $("shareBtn").addEventListener("click", async () => {
    const url = onSitePath ? new URL(`/${lang}/`, location.origin) : new URL(location.href);
    url.search = onSitePath ? "?ref=invite" : `?ref=invite&lang=${lang}`;
    url.hash = "";
    const text = t("share.text", { iq: $("iq").textContent });
    try { await navigator.share({ title: "MonQI", text, url: url.href }); return; } catch (e) { if (e.name === "AbortError") return; }
    try { await navigator.clipboard.writeText(`${text} ${url.href}`); $("shareMsg").textContent = t("share.copied"); }
    catch { $("shareMsg").textContent = `${text} ${url.href}`; }
  });
  $("retryBtn").addEventListener("click", () => { store.del(STORE_KEY); state.result = null; show("ready"); });

  applyLang();

  // Retour sur le site : résultat déjà payé, ou retour depuis Bancontact (appli bancaire).
  (async () => {
    const params = new URLSearchParams(location.search);
    const res = store.get(STORE_KEY);
    if (!res || params.has("ref")) return;
    if (res.paid) return renderResult(res);
    if (res.checkoutId && PAY.sumup) {
      const back = params.has("paiement");
      if (back) history.replaceState(null, "", location.pathname);
      if (back) show("paywall");
      const ok = await confirmPayment(res, res.checkoutId);
      if (!ok && !back) setPayMsg("");
    }
  })();
})();
