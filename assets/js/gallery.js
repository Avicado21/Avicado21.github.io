// Lightbox for the gallery: click a photo, use arrows or Esc.
(function () {
  var shots = Array.prototype.slice.call(document.querySelectorAll(".shot"));
  var lb = document.getElementById("lightbox");
  if (!shots.length || !lb || !lb.showModal) return;
  var img = document.getElementById("lb-img"), cap = document.getElementById("lb-cap"), cur = 0, opener = null;
  function show(i) {
    cur = (i + shots.length) % shots.length;
    var s = shots[cur].querySelector("img");
    img.src = s.src; img.alt = s.alt;
    cap.innerHTML = shots[cur].querySelector("figcaption").innerHTML;
  }
  shots.forEach(function (fig, i) {
    fig.querySelector(".shot-open").addEventListener("click", function () { opener = this; show(i); lb.showModal(); });
  });
  lb.querySelector(".lb-close").addEventListener("click", function () { lb.close(); });
  lb.querySelector(".lb-prev").addEventListener("click", function () { show(cur - 1); });
  lb.querySelector(".lb-next").addEventListener("click", function () { show(cur + 1); });
  lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });
  lb.addEventListener("close", function () { if (opener) opener.focus(); });
  lb.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") show(cur - 1);
    if (e.key === "ArrowRight") show(cur + 1);
  });
})();
