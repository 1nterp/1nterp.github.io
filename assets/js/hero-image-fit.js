(function () {
  var image = document.getElementById(document.currentScript.getAttribute("data-image-id"));
  if (!image) return;
  var frame = image.parentElement;
  function update() {
    if (image.naturalWidth && image.naturalHeight) {
      frame.classList.toggle("hero-fit-portrait", image.naturalWidth < image.naturalHeight);
    }
  }
  image.addEventListener("load", update);
  update();
  function syncVisibility() {
    frame.classList.toggle("hero-fit-disable-images", image.style.display === "none");
  }
  new MutationObserver(syncVisibility).observe(image, { attributes: true, attributeFilter: ["style"] });
  syncVisibility();
  try {
    if (JSON.parse(localStorage.getItem("a11ySettings") || "{}").disableBlur) {
      frame.classList.add("hero-fit-disable-blur");
    }
  } catch (_) {}
})();
