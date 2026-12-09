(() => {
  const link = document.getElementById("official-link");
  const article = document.getElementById("furo-main-content");
  if (!link || !article) return;

  // Furo swaps the sidebar for a sticky header on narrow screens.
  const mobileLink = link.cloneNode(true);
  mobileLink.removeAttribute("id");
  mobileLink.className = "mobile-official";
  document.querySelector(".mobile-header .header-right").prepend(mobileLink);
  const links = [link, mobileLink];
  const officialPage = new URL(link.href);
  const fragments = JSON.parse(document.getElementById("official-fragments").textContent);
  const selector = 'section[id], li[id^="orca-ref-"]';
  const landmarks = [...article.querySelectorAll(selector)];
  const header = document.querySelector(".mobile-header");

  // Follow an explicit permalink even near the end of a short page, where
  // the browser cannot scroll the target all the way to the reading line.
  let permalink = null;
  let scrollStart = null;
  function followPermalink() {
    let id;
    try {
      id = decodeURIComponent(location.hash.slice(1));
    } catch {
      id = "";
    }
    permalink = document.getElementById(id)?.closest(selector);
    scrollStart = null;
    updateLink();
  }

  function readingPosition() {
    // On a short final section its heading may never reach the top of the window.
    const page = document.scrollingElement;
    if (page.scrollTop > 0 && page.scrollHeight - page.scrollTop - page.clientHeight <= 2) {
      return landmarks.at(-1);
    }
    const top = Math.max(0, header?.getBoundingClientRect().bottom || 0) + 20;
    let start = 0;
    let end = landmarks.length;
    while (start < end) {
      const middle = Math.floor((start + end) / 2);
      if (landmarks[middle].getBoundingClientRect().top <= top) start = middle + 1;
      else end = middle;
    }
    return landmarks[start - 1];
  }

  function updateLink() {
    if (scrollStart !== null && Math.abs(window.scrollY - scrollStart) > 2) permalink = null;
    let position = permalink || readingPosition();
    while (position && !Object.hasOwn(fragments, position.id)) {
      position = position.parentElement?.closest(selector);
    }
    officialPage.hash = position ? fragments[position.id] : "";
    for (const control of links) {
      if (control.href !== officialPage.href) control.href = officialPage.href;
    }
  }

  let scheduled = false;
  function scheduleUpdate() {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(() => {
      scheduled = false;
      updateLink();
    });
  }

  // Image and font loading can shift the viewport during a fragment jump.
  // Keep the explicit target until the reader initiates a scroll.
  function trackReadingScroll() {
    if (permalink && scrollStart === null) scrollStart = window.scrollY;
  }
  for (const event of ["wheel", "touchstart", "pointerdown", "keydown"]) {
    window.addEventListener(event, trackReadingScroll, {capture: true, passive: true});
  }
  window.addEventListener("scroll", scheduleUpdate, {passive: true});
  window.addEventListener("resize", scheduleUpdate);
  window.addEventListener("hashchange", followPermalink);
  // A slow image can finish loading after the reader has already scrolled.
  // Only restore the hash here when returning from the back/forward cache.
  window.addEventListener("pageshow", event => {
    if (event.persisted) followPermalink();
  });
  for (const control of links) {
    control.addEventListener("focus", updateLink);
    control.addEventListener("click", updateLink);
  }
  followPermalink();
})();
