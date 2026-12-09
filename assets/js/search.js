// Full-screen search overlay with live filtering. Opens with the header icon or "/".
(function () {
  var root = document.body.getAttribute("data-root") || "";
  var box = document.getElementById("search");
  var input = document.getElementById("search-input");
  var list = document.getElementById("search-results");
  var opener = document.querySelector(".search-open");
  var data = window.SEARCH_INDEX || [];
  var sel = -1;

  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function reEsc(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

  function snippet(text, terms) {
    var lower = text.toLowerCase(), at = -1;
    for (var i = 0; i < terms.length && at < 0; i++) at = lower.indexOf(terms[i]);
    var start = Math.max(0, at - 60), end = Math.min(text.length, (at < 0 ? 0 : at) + 140);
    var s = (start > 0 ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
    return highlight(s, terms);
  }
  function highlight(s, terms) {
    var out = esc(s);
    if (!terms.length) return out;
    var re = new RegExp("(" + terms.map(function (t) { return reEsc(esc(t)); }).join("|") + ")", "gi");
    return out.replace(re, "<mark>$1</mark>");
  }

  function render() {
    var q = input.value.trim().toLowerCase();
    sel = -1;
    if (!q) { list.innerHTML = ""; return; }
    var terms = q.split(/\s+/).filter(Boolean);
    var hits = data.map(function (d) {
      var hay = (d.t + " " + d.x).toLowerCase(), score = 0;
      for (var i = 0; i < terms.length; i++) {
        if (hay.indexOf(terms[i]) < 0) return null;
        if (d.t.toLowerCase().indexOf(terms[i]) >= 0) score += 3; else score += 1;
      }
      return { d: d, score: score };
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score; });

    if (!hits.length) { list.innerHTML = '<li class="sr-empty">No matches for “' + esc(q) + '”. Try a technology or a project name.</li>'; return; }
    list.innerHTML = hits.map(function (h) {
      var d = h.d;
      return '<li><a href="' + root + d.u + '"><span class="sr-title">' + highlight(d.t, terms) + "</span>" +
        (d.d ? '<span class="sr-date">' + esc(d.d) + "</span>" : "") +
        '<span class="sr-snip">' + snippet(d.x, terms) + "</span></a></li>";
    }).join("");
  }

  function open() { box.hidden = false; document.body.style.overflow = "hidden"; input.value = ""; list.innerHTML = ""; input.focus(); }
  function close() { box.hidden = true; document.body.style.overflow = ""; opener.focus(); }
  function move(dir) {
    var links = list.querySelectorAll("a"); if (!links.length) return;
    if (sel >= 0) links[sel].classList.remove("sel");
    sel = (sel + dir + links.length) % links.length;
    links[sel].classList.add("sel"); links[sel].scrollIntoView({ block: "nearest" });
  }

  opener.addEventListener("click", open);
  box.querySelector(".search-close").addEventListener("click", close);
  box.addEventListener("click", function (e) { if (e.target === box) close(); });
  list.addEventListener("click", function (e) { if (e.target.closest("a")) { box.hidden = true; document.body.style.overflow = ""; } });
  input.addEventListener("input", render);
  document.addEventListener("keydown", function (e) {
    var typing = /INPUT|TEXTAREA/.test(document.activeElement.tagName);
    if (e.key === "/" && box.hidden && !typing) { e.preventDefault(); open(); }
    else if (!box.hidden) {
      if (e.key === "Escape") close();
      else if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
      else if (e.key === "Enter" && sel >= 0) { e.preventDefault(); list.querySelectorAll("a")[sel].click(); }
    }
  });
})();
