/* ============================================================
   Gallery lightbox for gallery.html.
   Opens images at full size with keyboard and touch navigation.
   ============================================================ */

(function () {
  "use strict";

  var items = Array.prototype.slice.call(document.querySelectorAll(".gallery-item"));
  if (!items.length) return;

  var lightbox = null;
  var lightboxImage = null;
  var lightboxCaption = null;
  var currentIndex = 0;
  var focusBeforeOpen = null;

  function render() {
    var link = items[currentIndex];
    var image = link.querySelector("img");
    var caption = link.querySelector(".gallery-item__caption");
    lightboxImage.src = image ? image.src : link.href;
    lightboxImage.alt = image ? image.alt : "";
    lightboxCaption.textContent = caption ? caption.textContent : "";
  }

  function open(index) {
    if (!lightbox) {
      var wrapper = document.createElement("div");
      wrapper.innerHTML =
        '<div class="gallery-lightbox" id="galleryLightbox" role="dialog" aria-modal="true" aria-label="Image viewer" hidden>' +
        '  <button class="gallery-lightbox__close" type="button" aria-label="Close image viewer">&times;</button>' +
        '  <button class="gallery-lightbox__nav gallery-lightbox__nav--prev" type="button" aria-label="Previous image">&#8249;</button>' +
        '  <figure class="gallery-lightbox__figure">' +
        '    <img class="gallery-lightbox__image" src="" alt="">' +
        '    <figcaption class="gallery-lightbox__caption"></figcaption>' +
        '  </figure>' +
        '  <button class="gallery-lightbox__nav gallery-lightbox__nav--next" type="button" aria-label="Next image">&#8250;</button>' +
        '</div>';
      lightbox = wrapper.firstChild;
      document.body.appendChild(lightbox);
      lightboxImage = lightbox.querySelector(".gallery-lightbox__image");
      lightboxCaption = lightbox.querySelector(".gallery-lightbox__caption");

      lightbox.querySelector(".gallery-lightbox__close").addEventListener("click", close);
      lightbox.querySelector(".gallery-lightbox__nav--prev").addEventListener("click", function () { step(-1); });
      lightbox.querySelector(".gallery-lightbox__nav--next").addEventListener("click", function () { step(1); });
      lightbox.addEventListener("click", function (event) {
        if (event.target === lightbox || event.target.classList.contains("gallery-lightbox__figure")) close();
      });
      document.addEventListener("keydown", function (event) {
        if (!lightbox || lightbox.hidden) return;
        if (event.key === "Escape") close();
        if (event.key === "ArrowLeft") step(-1);
        if (event.key === "ArrowRight") step(1);
      });
    }

    focusBeforeOpen = document.activeElement;
    currentIndex = index;
    render();
    lightbox.hidden = false;
    document.body.classList.add("gallery-open");
    lightbox.querySelector(".gallery-lightbox__close").focus();
  }

  function close() {
    if (!lightbox || lightbox.hidden) return;
    lightbox.hidden = true;
    document.body.classList.remove("gallery-open");
    lightboxImage.removeAttribute("src");
    if (focusBeforeOpen && focusBeforeOpen.focus) focusBeforeOpen.focus();
  }

  function step(direction) {
    currentIndex = (currentIndex + direction + items.length) % items.length;
    render();
  }

  items.forEach(function (item, index) {
    item.addEventListener("click", function (event) {
      event.preventDefault();
      open(index);
    });
  });
})();
