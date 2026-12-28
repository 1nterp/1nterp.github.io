(function () {
  var script = document.currentScript;
  var target = document.getElementById(script.getAttribute("data-hero-id"));
  if (!target) return;
  var distance = parseInt(script.getAttribute("data-fade-distance"), 10) || 500;
  var blurImage = document.getElementById(script.getAttribute("data-blur-image-id"));
  try {
    if (JSON.parse(localStorage.getItem("a11ySettings") || "{}").disableBlur) blurImage = null;
  } catch (_) {}
  var ticking = false;
  function update() {
    ticking = false;
    var progress = Math.min(1, Math.max(0, window.scrollY / distance));
    var opacity = 1 - progress;
    target.style.opacity = opacity;
    target.style.visibility = opacity === 0 ? "hidden" : "visible";
    if (blurImage) {
      var blurStart = Math.min(150, distance / 2);
      var blurProgress = Math.min(1, Math.max(0, (window.scrollY - blurStart) / (distance - blurStart)));
      blurImage.style.filter = "blur(" + blurProgress * 8 + "px)";
    }
  }
  window.addEventListener(
    "scroll",
    function () {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(update);
      }
    },
    { passive: true }
  );
  update();
})();
