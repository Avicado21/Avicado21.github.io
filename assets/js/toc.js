// Highlights the "On this page" link for the section currently in view.
(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll(".toc a"));
  if (!links.length || !("IntersectionObserver" in window)) return;
  var byId = {}; links.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
  var visible = {};
  function update() {
    var ids = Object.keys(byId), current = ids[0];
    for (var i = 0; i < ids.length; i++) if (visible[ids[i]]) { current = ids[i]; break; }
    links.forEach(function (a) { a.classList.toggle("active", a === byId[current]); });
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { visible[en.target.id] = en.isIntersecting; });
    update();
  }, { rootMargin: "-80px 0px -55% 0px" });
  Object.keys(byId).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  update();
})();
