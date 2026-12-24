// Shows one language at a time. The choice is kept in this browser only.
(function () {
  var root = document.documentElement;
  function stored() { try { return localStorage.getItem("lang"); } catch (e) { return null; } }
  function set(l) {
    root.lang = l;
    root.dataset.lang = l;
    document.querySelectorAll("[data-set]").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.dataset.set === l));
    });
  }
  var first = stored() || (/^tr/i.test(navigator.language || "") ? "tr" : "en");
  first = first === "tr" ? "tr" : "en";
  set(first);
  document.addEventListener("DOMContentLoaded", function () {
    set(first);
    document.querySelectorAll("[data-set]").forEach(function (b) {
      b.addEventListener("click", function () {
        set(b.dataset.set);
        try { localStorage.setItem("lang", b.dataset.set); } catch (e) { /* private mode */ }
      });
    });
  });
})();
