// Mesure d'audience sans cookie : la page vue, le site d'où vient le visiteur, et les étapes du test.
(function () {
  var actif = !navigator.webdriver && location.hostname !== "localhost" && navigator.sendBeacon;
  var dejaVu = {};
  window.monqiStat = function (e, unique) {
    if (!actif || (unique && dejaVu[e])) return;
    dejaVu[e] = true;
    var src = "";
    if (e === "vue") { try { var h = new URL(document.referrer).hostname; if (h !== location.hostname) src = h; } catch (x) {} }
    try { navigator.sendBeacon("/api/stat", JSON.stringify({ e: e, p: location.pathname, s: src })); } catch (x) {}
  };
  window.monqiStat("vue");
})();
