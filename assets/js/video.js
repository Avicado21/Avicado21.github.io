// Click-to-play: loads the YouTube player only when asked (faster page, no tracking until then).
(function () {
  document.querySelectorAll(".video-frame").forEach(function (box) {
    var a = box.querySelector(".video-play");
    a.addEventListener("click", function (e) {
      e.preventDefault();
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + box.getAttribute("data-video") + "?autoplay=1&rel=0";
      f.title = "Pitt Digital video about Canvas OLC Insights";
      f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
      f.allowFullscreen = true;
      box.innerHTML = ""; box.appendChild(f); f.focus();
    });
  });
})();
