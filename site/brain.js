// Test d'âge cérébral : 4 épreuves (réflexes, mémoire, attention, rapidité), paiement unique de 0,99 €.
(() => {
  const $ = (id) => document.getElementById(id);
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch { return store.mem[k] ?? null; } },
    set(k, v) { store.mem[k] = v; try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
    del(k) { delete store.mem[k]; try { localStorage.removeItem(k); } catch {} },
    mem: {},
  };
  const STORE_KEY = "monqi_brain";
  const LANG_KEY = "monqi_lang";
  const SITE = "https://www.monqitest.com";
  const SLUG = { fr: "age-cerebral", nl: "hersenleeftijd", en: "brain-age" };
  const PATH_RE = /^\/(fr|nl|en)\/(age-cerebral|hersenleeftijd|brain-age)\/?$/;
  const onSitePath = PATH_RE.test(location.pathname);
  const pagePath = (l) => `/${l}/${SLUG[l]}/`;
  const state = { screen: "home", age: 0, step: 0, scores: {}, payMsg: "", result: null, showEmail: false, run: 0 };

  // ---------- Langue ----------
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
  const t = (key, vars = {}) => (T[lang][key] ?? T.fr[key] ?? key).replace(/\{(\w+)\}/g, (_, v) => vars[v] ?? "");
  const fmtNum = (n, d = 0) => new Intl.NumberFormat(NUM_LOCALE[lang], { maximumFractionDigits: d, minimumFractionDigits: d }).format(n);

  function applyLang() {
    document.documentElement.lang = lang;
    document.title = t("b.title");
    document.querySelector('meta[name="description"]').content = t("b.desc");
    document.querySelector('meta[property="og:title"]').content = t("b.title");
    document.querySelector('meta[property="og:description"]').content = t("b.desc");
    $("canonical").href = SITE + pagePath(lang);
    const home = onSitePath ? `/${lang}/` : `index.html?lang=${lang}`;
    for (const id of ["brand", "brand2", "iqLink", "iqLink2"]) $(id).href = home;
    document.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
    document.querySelectorAll("[data-i18n-html]").forEach((el) => { el.innerHTML = t(el.dataset.i18nHtml); }); // textes internes uniquement
    document.querySelectorAll("[data-i18n-ph]").forEach((el) => { el.placeholder = t(el.dataset.i18nPh); });
    document.querySelectorAll("#langs button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
    $("payMsg").textContent = state.payMsg ? t(state.payMsg) : "";
    if (state.screen === "brief") renderBrief();
    if (state.screen === "game") startGame(); // une épreuve en cours reprend au début, dans la nouvelle langue
    if (state.screen === "result" && state.result) renderResult(state.result);
  }

  $("langs").addEventListener("click", (e) => {
    const l = e.target.closest("button")?.dataset.lang;
    if (!l || l === lang) return;
    lang = l;
    store.set(LANG_KEY, lang);
    if (onSitePath) history.replaceState(null, "", pagePath(lang) + location.search + location.hash);
    applyLang();
  });
  $("year").textContent = new Date().getFullYear();

  // ---------- Navigation ----------
  function show(id) {
    state.screen = id;
    document.body.dataset.screen = id;
    document.querySelectorAll(".screen").forEach((s) => s.classList.toggle("active", s.id === id));
    $("progressWrap").hidden = !["brief", "game"].includes(id);
    window.scrollTo(0, 0);
  }
  document.querySelectorAll("[data-go]").forEach((el) => el.addEventListener("click", (e) => { e.preventDefault(); show(el.dataset.go); }));
  if (new URLSearchParams(location.search).has("ref")) $("invited").hidden = false;

  $("ageForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const a = Math.round(Number($("ageInput").value));
    if (!(a >= 10 && a <= 99)) { $("ageErr").textContent = t("b.age.err"); return; }
    $("ageErr").textContent = "";
    state.age = a;
    state.step = 0;
    state.scores = {};
    renderBrief();
    show("brief");
  });

  // ---------- Épreuves ----------
  const GAMES = ["rt", "mem", "st", "se"];
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const rand = (n) => Math.floor(Math.random() * n);

  function renderBrief() {
    const n = state.step + 1;
    $("briefStep").textContent = t("b.step", { n });
    $("briefTitle").textContent = t(`b.k${n}`);
    $("briefText").textContent = t(`b.k${n}i`);
    $("progressBar").style.width = `${(state.step / 4) * 100}%`;
  }
  $("briefGo").addEventListener("click", () => { if (state.step === 0) window.monqiStat?.("debut", true); show("game"); startGame(); });

  function startGame() {
    const run = ++state.run; // toute épreuve précédente s'arrête dès que run change
    const n = state.step + 1;
    $("gameStep").textContent = t("b.step", { n });
    $("gameInfo").textContent = "";
    $("arena").innerHTML = "";
    $("arena").className = "";
    ({ rt: gameReaction, mem: gameMemory, st: gameStroop, se: gameSearch })[GAMES[state.step]](run);
  }
  const alive = (run) => run === state.run && state.screen === "game";

  function done(key, value) {
    state.scores[key] = value;
    state.step++;
    state.run++;
    $("progressBar").style.width = `${(state.step / 4) * 100}%`;
    if (state.step < 4) { renderBrief(); show("brief"); } else finish();
  }

  // 1. Réflexes : 5 essais, on garde la moyenne sans le plus lent.
  function gameReaction(run) {
    const TOTAL = 5, times = [];
    const box = document.createElement("button");
    box.type = "button";
    box.className = "react";
    $("arena").append(box);
    let phase = "wait", t0 = 0, timer = 0, touch = false;
    const info = () => { $("gameInfo").textContent = t("b.try", { n: Math.min(times.length + 1, TOTAL), total: TOTAL }); };
    const arm = (msg) => {
      phase = "wait";
      box.className = "react wait";
      box.textContent = msg || t("b.wait");
      info();
      clearTimeout(timer);
      timer = setTimeout(() => {
        if (!alive(run)) return;
        phase = "go";
        box.className = "react go";
        box.textContent = t("b.tap");
        t0 = performance.now();
      }, 1200 + Math.random() * 2600);
    };
    const hit = () => {
      if (!alive(run)) return;
      if (phase === "wait") { arm(t("b.early")); return; }
      if (phase !== "go") return;
      // Un écran tactile ajoute environ 40 ms de délai par rapport à une souris ou un clavier.
      const ms = Math.max(100, Math.round(performance.now() - t0 - (touch ? 40 : 0)));
      times.push(ms);
      phase = "pause";
      box.className = "react pause";
      box.textContent = t("b.v.rt", { ms });
      if (times.length === TOTAL) {
        const kept = [...times].sort((a, b) => a - b).slice(0, TOTAL - 1);
        setTimeout(() => alive(run) && done("rt", Math.round(kept.reduce((a, b) => a + b, 0) / kept.length)), 900);
      } else setTimeout(() => alive(run) && arm(), 900);
    };
    box.addEventListener("pointerdown", (e) => { e.preventDefault(); touch = e.pointerType === "touch"; hit(); });
    const key = (e) => { if (!alive(run)) return document.removeEventListener("keydown", key); if (e.code === "Space") { e.preventDefault(); hit(); } };
    document.addEventListener("keydown", key);
    arm();
  }

  // 2. Mémoire des chiffres : la suite s'allonge ; deux échecs à la même longueur arrêtent l'épreuve.
  async function gameMemory(run) {
    let len = 3, fails = 0, best = 0;
    const disp = document.createElement("div");
    disp.className = "digits";
    const form = document.createElement("form");
    form.className = "digitform";
    form.innerHTML = `<input id="digitInput" inputmode="numeric" autocomplete="off" pattern="[0-9]*" maxlength="12" aria-label="${t("b.type")}"><button class="btn primary">${t("b.ok")}</button>`;
    const msg = document.createElement("p");
    msg.className = "muted center";
    $("arena").append(disp, form, msg);
    form.hidden = true;
    while (alive(run)) {
      const seq = Array.from({ length: len }, (_, i) => rand(10));
      for (let i = 1; i < len; i++) if (seq[i] === seq[i - 1]) seq[i] = (seq[i] + 1 + rand(9)) % 10;
      $("gameInfo").textContent = t("b.len", { n: len });
      form.hidden = true;
      disp.className = "digits";
      disp.textContent = "";
      msg.textContent = t("b.watch");
      await sleep(700);
      for (const d of seq) {
        if (!alive(run)) return;
        disp.textContent = d;
        disp.classList.add("on");
        await sleep(800);
        disp.classList.remove("on");
        disp.textContent = "";
        await sleep(250);
      }
      if (!alive(run)) return;
      disp.textContent = "?";
      msg.textContent = t("b.type");
      form.hidden = false;
      const input = form.querySelector("input");
      input.value = "";
      input.focus();
      const answer = await new Promise((ok) => { form.onsubmit = (e) => { e.preventDefault(); ok(input.value.replace(/\D/g, "")); }; });
      if (!alive(run)) return;
      form.hidden = true;
      if (answer === seq.join("")) {
        best = len; fails = 0; len++;
        disp.className = "digits good"; disp.textContent = "✓";
        msg.textContent = t("b.right", { n: len });
        if (len > 11) break;
      } else {
        fails++;
        disp.className = "digits bad"; disp.textContent = "✗";
        msg.textContent = t("b.wrong", { seq: seq.join(" ") });
        if (fails >= 2) break;
      }
      await sleep(1500);
    }
    if (alive(run)) { await sleep(600); if (alive(run)) done("mem", best); }
  }

  // 3. Attention (effet Stroop) : 12 essais, temps moyen + 250 ms par erreur.
  const COLORS = { red: "#e5484d", blue: "#2f6bff", green: "#16a34a", yellow: "#d4a000" };
  function gameStroop(run) {
    const TOTAL = 12, names = Object.keys(COLORS);
    let i = 0, errors = 0, sum = 0, t0 = 0, cur = null;
    $("arena").innerHTML = `<p class="center muted" id="stQ"></p><div class="stroop" id="stWord"></div>
      <div class="stbtns">${names.map((c) => `<button type="button" class="opt stbtn" data-c="${c}"><i style="background:${COLORS[c]}"></i>${t("b.c." + c)}</button>`).join("")}</div>`;
    $("stQ").textContent = t("b.ink");
    const next = () => {
      if (!alive(run)) return;
      if (i === TOTAL) return done("st", Math.round(sum / TOTAL + 250 * errors));
      const word = names[rand(4)];
      let ink = word;
      if (Math.random() < 0.75) while (ink === word) ink = names[rand(4)];
      cur = ink;
      $("gameInfo").textContent = t("b.try", { n: i + 1, total: TOTAL });
      const w = $("stWord");
      w.textContent = t("b.c." + word);
      w.style.color = COLORS[ink];
      t0 = performance.now();
    };
    $("arena").querySelectorAll(".stbtn").forEach((b) => b.addEventListener("click", () => {
      if (!alive(run) || !cur) return;
      sum += performance.now() - t0;
      if (b.dataset.c !== cur) { errors++; b.classList.add("shake"); setTimeout(() => b.classList.remove("shake"), 400); }
      cur = null;
      i++;
      $("stWord").textContent = "";
      setTimeout(next, 300);
    }));
    next();
  }

  // 4. Rapidité (recherche visuelle) : 8 grilles, temps moyen pour trouver l'intrus (+1 s par erreur).
  const PAIRS = [["b", "d"], ["p", "q"], ["6", "9"], ["O", "Q"], ["E", "F"], ["M", "N"], ["u", "n"], ["C", "G"]];
  function gameSearch(run) {
    const TOTAL = 8, pairs = [...PAIRS].sort(() => Math.random() - 0.5);
    let i = 0, sum = 0, t0 = 0;
    $("arena").innerHTML = `<p class="center muted">${t("b.find")}</p><div class="sgrid" id="sgrid"></div>`;
    const next = () => {
      if (!alive(run)) return;
      if (i === TOTAL) return done("se", Math.round(sum / TOTAL));
      const size = i < 2 ? 4 : i < 5 ? 5 : 6;
      const [a, b] = Math.random() < 0.5 ? pairs[i] : [pairs[i][1], pairs[i][0]];
      const odd = rand(size * size);
      const g = $("sgrid");
      g.style.gridTemplateColumns = `repeat(${size}, minmax(0, 1fr))`;
      g.innerHTML = Array.from({ length: size * size }, (_, k) => `<button type="button" data-k="${k}">${k === odd ? b : a}</button>`).join("");
      g.dataset.odd = odd;
      $("gameInfo").textContent = t("b.try", { n: i + 1, total: TOTAL });
      t0 = performance.now();
    };
    $("sgrid").addEventListener("click", (e) => {
      const btn = e.target.closest("button");
      if (!btn || !alive(run)) return;
      if (btn.dataset.k === $("sgrid").dataset.odd) {
        sum += performance.now() - t0;
        i++;
        btn.classList.add("found");
        setTimeout(next, 350);
      } else {
        t0 -= 1000;
        btn.classList.add("shake");
        setTimeout(() => btn.classList.remove("shake"), 400);
      }
    });
    next();
  }

  // ---------- Calcul de l'âge cérébral (barème indicatif) ----------
  const clamp = (v) => Math.max(18, Math.min(85, Math.round(v)));
  const AGE = {
    rt: (ms) => clamp(20 + (ms - 280) * 0.3),
    mem: (n) => clamp(20 + (8 - n) * 11),
    st: (ms) => clamp(20 + (ms - 800) * 0.05),
    se: (ms) => clamp(20 + (ms - 1300) * 0.022),
  };

  function finish() {
    $("progressWrap").hidden = true;
    show("calc");
    const steps = [...document.querySelectorAll("#calcSteps li")];
    steps.forEach((li) => li.classList.remove("on"));
    steps.forEach((li, i) => setTimeout(() => li.classList.add("on"), 700 * (i + 1)));
    const s = state.scores;
    const ages = GAMES.map((k) => AGE[k](s[k]));
    const brain = clamp(ages.reduce((a, b) => a + b, 0) / 4);
    const id = crypto.randomUUID();
    // Le résultat voyage dans la référence du paiement pour l'envoyer par e-mail après coup.
    for (const k of ["rt", "st", "se"]) s[k] = Math.min(99999, Math.max(1, s[k]));
    const ref = `${id}__ba_${brain}_${state.age}_${s.rt}-${ages[0]}_${s.mem}-${ages[1]}_${s.st}-${ages[2]}_${s.se}-${ages[3]}_${lang}`;
    const res = { id, ref, brain, age: state.age, scores: { ...s }, ages, paid: false };
    store.set(STORE_KEY, res);
    setTimeout(() => showPaywall(res), 2900);
  }

  // ---------- Paiement unique (0,99 €) via SumUp ----------
  const PAY = window.CORTEXA_PAYMENT || {};
  const SUMUP_SDK = "https://gateway.sumup.com/gateway/ecom/card/v2/sdk.js";
  function setPayMsg(key) { state.payMsg = key; $("payMsg").textContent = key ? t(key) : ""; }
  function showPaywall() {
    window.monqiStat?.("fin", true);
    setPayMsg(PAY.sumup ? "" : "pay.demo");
    $("payForm").hidden = false;
    $("sumup-card").innerHTML = "";
    $("payBtn").disabled = false;
    show("paywall");
  }
  const api = (body) => fetch(PAY.api, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) }).then((r) => r.json());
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
      res.checkoutId = id;
      store.set(STORE_KEY, res);
      await loadSdk();
      $("payForm").hidden = true;
      setPayMsg("");
      window.SumUpCard.mount({
        id: "sumup-card", checkoutId: id, locale: SUMUP_LOCALE[lang], currency: "EUR", amount: "0.99",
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
      if (data.paid && data.ref === res.ref) { res.email = data.emailSent ? data.email : ""; return unlock(res); }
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

  // ---------- Résultat ----------
  function renderResult(res) {
    state.result = res;
    const { brain, age, scores, ages } = res;
    const diff = brain - age;
    $("bage").textContent = brain;
    $("verdict").textContent = Math.abs(diff) < 3 ? t("b.same", { age })
      : diff < 0 ? t("b.younger", { n: -diff, age }) : t("b.older", { n: diff, age });
    $("emailMsg").textContent = state.showEmail && res.email ? t("res.sent", { email: res.email }) : "";
    // Frise des âges : âge réel et âge cérébral.
    const X = (v) => ((Math.max(15, Math.min(90, v)) - 15) / 75) * 100;
    $("agebar").innerHTML = `<div class="ab-track"><span class="ab-real" style="left:${X(age)}%"><b>${age}</b><small>${t("b.real")}</small></span>
      <span class="ab-brain" style="left:${X(brain)}%"><b>${brain}</b><small>${t("b.brain")}</small></span></div>
      <div class="ab-scale"><span>15</span><span>30</span><span>45</span><span>60</span><span>75</span><span>90</span></div>`;
    const weakest = GAMES[ages.indexOf(Math.max(...ages))];
    $("tip").textContent = t("b.tip." + weakest);
    const val = {
      rt: t("b.v.rt", { ms: scores.rt }), mem: t("b.v.mem", { n: scores.mem }),
      st: t("b.v.st", { ms: scores.st }), se: t("b.v.se", { s: fmtNum(scores.se / 1000, 1) }),
    };
    $("breakdown").innerHTML = GAMES.map((k, i) =>
      `<div class="brow"><b>${t(`b.k${i + 1}`)}</b><div class="track"><div style="width:${Math.max(6, ((85 - ages[i]) / 67) * 100)}%"></div></div><span class="bval">${val[k]}<small>${t("b.approx", { age: ages[i] })}</small></span></div>`).join("");
    if (state.screen !== "result") show("result");
  }

  // ---------- Partage ----------
  $("shareBtn").addEventListener("click", async () => {
    const url = onSitePath ? new URL(pagePath(lang), location.origin) : new URL(location.href);
    url.search = onSitePath ? "?ref=invite" : `?ref=invite&lang=${lang}`;
    url.hash = "";
    const text = t("b.share.text", { age: $("bage").textContent });
    try { await navigator.share({ title: "MonQI", text, url: url.href }); return; } catch (e) { if (e.name === "AbortError") return; }
    try { await navigator.clipboard.writeText(`${text} ${url.href}`); $("shareMsg").textContent = t("share.copied"); }
    catch { $("shareMsg").textContent = `${text} ${url.href}`; }
  });
  $("retryBtn").addEventListener("click", () => { store.del(STORE_KEY); state.result = null; state.showEmail = false; show("age"); });

  applyLang();

  // Retour sur la page : résultat déjà payé, ou retour depuis Bancontact (appli bancaire).
  (async () => {
    const params = new URLSearchParams(location.search);
    const res = store.get(STORE_KEY);
    if (!res || params.has("ref")) return;
    if (res.paid) return renderResult(res);
    if (res.checkoutId && PAY.sumup) {
      const back = params.has("paiement");
      if (back) { history.replaceState(null, "", location.pathname); show("paywall"); }
      const ok = await confirmPayment(res, res.checkoutId);
      if (!ok && !back) setPayMsg("");
    }
  })();
})();
