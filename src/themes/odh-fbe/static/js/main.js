// SPDX-FileCopyrightText: NOI Techpark <digital@noi.bz.it>
//
// SPDX-License-Identifier: AGPL-3.0-or-later

function ready(fn) {
  if (document.readyState !== "loading") {
    fn();
    return;
  }
  document.addEventListener("DOMContentLoaded", fn);
}

ready(() => {
  spinnerFadeOut();
  setupGototop();
  setupNextEvents();
  setupFilterLists();
  setupCarousels();
  setupProgramFilters();
  setupCountdowns();
  setupCopyLinks();
  setupSubnavs();
  setupFooterToggles();
  setupVideoModals();
  setupMenuLinks();
});

/* ---------- Dates ---------- */

// Local date as YYYY-MM-DD, comparable as a string with the dates coming from the data files.
function today() {
  const now = new Date();
  const pad = (value) => String(value).padStart(2, "0");
  return `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
}

/* ---------- Page chrome ---------- */

function spinnerFadeOut() {
  const animationTime = 800;
  const spinner = document.getElementById("custom-spinner");
  if (!spinner) return;
  spinner.style.animation = `fade-out ${animationTime}ms forwards`;
  setTimeout(() => spinner.remove(), animationTime);
}

function setupGototop() {
  const button = document.getElementById("gototop");
  if (!button) return;
  document.addEventListener("scroll", () => {
    button.classList.toggle("active", window.scrollY > 200);
  });
}

/* ---------- Next event ----------
   Shows the first event that is upcoming or happening today.
   The whole block stays hidden when no event is active. */

function setupNextEvents() {
  const date = today();
  document.querySelectorAll("[data-next-event]").forEach((container) => {
    const active = Array.from(container.children).find(
      (event) => event.dataset.eventEnd >= date
    );
    if (!active) return;
    const isLive = active.dataset.eventStart <= date;
    active.querySelectorAll("[data-event-status]").forEach((status) => {
      status.textContent = isLive ? status.dataset.labelLive : status.dataset.labelUpcoming;
      status.classList.toggle("odh-tag--live", isLive);
    });
    active.hidden = false;
    container.hidden = false;
  });
}

/* ---------- Filterable, paginated lists ----------
   [data-filter-list data-page-size] wraps [data-filter-item data-tags data-date] elements,
   [data-filter-tag] buttons, an optional [data-filter-past] toggle and the pagination. */

function setupFilterLists() {
  document.querySelectorAll("[data-filter-list]").forEach((list) => {
    const items = Array.from(list.querySelectorAll("[data-filter-item]"));
    const tagButtons = Array.from(list.querySelectorAll("[data-filter-tag]"));
    const pastButton = list.querySelector("[data-filter-past]");
    // The count sits in the filter bar or, when the section header asks for it, in the header.
    const count = (list.closest("section") || list).querySelector("[data-filter-count]");
    const pagination = list.querySelector("[data-filter-pagination]");
    const pageSize = Number(list.dataset.pageSize) || items.length;
    const date = today();
    // Past items are shown from the start; the toggle hides them.
    const state = { tag: "", page: 1, showPast: true };

    const isPast = (item) => Boolean(item.dataset.date) && item.dataset.date < date;

    if (pastButton) {
      // Upcoming events first (soonest on top), then past events (latest on top).
      const upcoming = items.filter((item) => !isPast(item)).reverse();
      const past = items.filter(isPast);
      items.splice(0, items.length, ...upcoming, ...past);
      items.forEach((item) => {
        item.classList.toggle("is-past", isPast(item));
        item.parentNode.appendChild(item);
      });
    }

    function render() {
      const matching = items.filter((item) => {
        const tags = (item.dataset.tags || "").split(" ");
        const matchesTag = !state.tag || tags.includes(state.tag);
        return matchesTag && (state.showPast || !isPast(item));
      });
      const pages = Math.max(1, Math.ceil(matching.length / pageSize));
      state.page = Math.min(state.page, pages);
      const start = (state.page - 1) * pageSize;
      const visible = matching.slice(start, start + pageSize);

      items.forEach((item) => (item.hidden = !visible.includes(item)));
      tagButtons.forEach((button) =>
        button.setAttribute("aria-pressed", String(button.dataset.filterTag === state.tag))
      );
      if (count) count.textContent = count.dataset.pattern.replace("%d", matching.length);
      if (pastButton) {
        pastButton.textContent = state.showPast
          ? pastButton.dataset.labelHide
          : pastButton.dataset.labelShow;
      }
      list.querySelectorAll("[data-filter-when]").forEach((element) => {
        element.hidden = element.dataset.filterWhen !== (state.showPast ? "all" : "upcoming");
      });
      if (pagination) renderPagination(matching.length, pages, start, visible.length);
    }

    function renderPagination(total, pages, start, shown) {
      pagination.hidden = pages < 2;
      const range = pagination.querySelector("[data-filter-range]");
      range.textContent = range.dataset.pattern
        .replace("{from}", start + 1)
        .replace("{to}", start + shown)
        .replace("{total}", total);
      const container = pagination.querySelector("[data-filter-pages]");
      container.replaceChildren();
      const addButton = (label, page, options = {}) => {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = label;
        button.disabled = Boolean(options.disabled);
        if (options.current) button.setAttribute("aria-current", "page");
        button.addEventListener("click", () => {
          state.page = page;
          render();
          list.scrollIntoView();
        });
        container.appendChild(button);
      };
      addButton("‹", state.page - 1, { disabled: state.page === 1 });
      for (let page = 1; page <= pages; page++) {
        addButton(String(page), page, { current: page === state.page });
      }
      addButton("›", state.page + 1, { disabled: state.page === pages });
    }

    tagButtons.forEach((button) =>
      button.addEventListener("click", () => {
        state.tag = state.tag === button.dataset.filterTag ? "" : button.dataset.filterTag;
        state.page = 1;
        render();
      })
    );
    if (pastButton) {
      pastButton.addEventListener("click", () => {
        state.showPast = !state.showPast;
        state.page = 1;
        render();
      });
    }
    render();
  });
}

/* ---------- Carousels ---------- */

function setupCarousels() {
  document.querySelectorAll("[data-carousel]").forEach((carousel) => {
    const track = carousel.querySelector("[data-carousel-track]");
    const previous = carousel.querySelector("[data-carousel-prev]");
    const next = carousel.querySelector("[data-carousel-next]");
    const move = (direction) =>
      track.scrollBy({ left: direction * track.clientWidth, behavior: "smooth" });
    const update = () => {
      const scrollable = track.scrollWidth > track.clientWidth + 1;
      previous.hidden = !scrollable;
      next.hidden = !scrollable;
    };
    previous.addEventListener("click", () => move(-1));
    next.addEventListener("click", () => move(1));
    window.addEventListener("resize", update);
    update();
  });
}

/* ---------- Event programme: search, track and room filters ---------- */

function setupProgramFilters() {
  document.querySelectorAll("[data-program]").forEach((program) => {
    const search = program.querySelector("[data-program-search]");
    const track = program.querySelector("[data-program-track]");
    const room = program.querySelector("[data-program-room]");
    const toggle = program.querySelector("[data-program-toggle]");
    const body = program.querySelector("[data-program-body]");
    if (toggle && body) {
      toggle.addEventListener("click", () => {
        body.hidden = !body.hidden;
        toggle.setAttribute("aria-expanded", String(!body.hidden));
      });
    }
    if (!search) return;

    function render() {
      const text = search.value.trim().toLowerCase();
      program.querySelectorAll("[data-program-slot]").forEach((slot) => {
        let visible = 0;
        slot.querySelectorAll("[data-program-session]").forEach((session) => {
          const matches =
            (!text || session.textContent.toLowerCase().includes(text)) &&
            (!track.value || session.dataset.track === track.value) &&
            (!room.value || session.dataset.room === room.value);
          session.hidden = !matches;
          if (matches) visible++;
        });
        slot.hidden = visible === 0;
      });
    }

    search.addEventListener("input", render);
    track.addEventListener("change", render);
    room.addEventListener("change", render);
  });
}

/* ---------- Countdowns ----------
   [data-countdown="2026-11-30T23:59:59"] with [data-countdown-days|hours|minutes] children.
   The countdown is hidden once the deadline has passed. */

function setupCountdowns() {
  document.querySelectorAll("[data-countdown]").forEach((countdown) => {
    const deadline = new Date(countdown.dataset.countdown).getTime();
    const set = (unit, value) => {
      countdown.querySelector(`[data-countdown-${unit}]`).textContent = String(value);
    };
    function render() {
      const minutes = Math.floor((deadline - Date.now()) / 60000);
      countdown.hidden = minutes < 0;
      set("days", Math.floor(minutes / 1440));
      set("hours", Math.floor((minutes % 1440) / 60));
      set("minutes", minutes % 60);
    }
    render();
    setInterval(render, 60000);
  });
}

/* ---------- Copy the page link ---------- */

function setupCopyLinks() {
  document.querySelectorAll("[data-copy-link]").forEach((button) => {
    button.addEventListener("click", () => navigator.clipboard.writeText(window.location.href));
  });
}

/* ---------- In-page navigation ----------
   Highlights the link of the section currently under the sticky bar.
   The first link stays active above the first linked section. */

function setupSubnavs() {
  document.querySelectorAll(".odh-subnav").forEach((subnav) => {
    const links = Array.from(subnav.querySelectorAll(".odh-subnav__link"));
    const targets = links.map((link) => {
      const hash = link.hash.slice(1);
      return hash ? document.getElementById(hash) : null;
    });
    if (!links.length) return;

    function update() {
      // The line just below the sticky bars: a section is current once its top has passed it.
      const line = subnav.getBoundingClientRect().bottom + 24;
      let current = 0;
      targets.forEach((target, index) => {
        if (target && target.getBoundingClientRect().top <= line) current = index;
      });
      const atBottom = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
      if (atBottom && targets[targets.length - 1]) {
        const last = targets[targets.length - 1].getBoundingClientRect();
        if (last.top < window.innerHeight) current = targets.length - 1;
      }
      links.forEach((link, index) => link.classList.toggle("is-active", index === current));
    }

    document.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    update();
  });
}

/* ---------- Footer columns ----------
   On small screens each column title folds and unfolds its links; on large screens it stays a link. */

function setupFooterToggles() {
  const small = window.matchMedia("(max-width: 767.98px)");
  document.querySelectorAll("[data-footer-toggle]").forEach((title) => {
    title.addEventListener("click", (event) => {
      if (!small.matches) return;
      event.preventDefault();
      const open = title.parentNode.classList.toggle("is-open");
      title.setAttribute("aria-expanded", String(open));
    });
  });
}

/* ---------- Side menu ----------
   A link of the [data-menu] panel that points to a section of the current page does not reload
   the page, so the panel is closed by hand. */

function setupMenuLinks() {
  const path = (value) => value.replace(/\/+$/, "");
  document.querySelectorAll("[data-menu]").forEach((menu) => {
    menu.addEventListener("click", (event) => {
      const link = event.target.closest("a[href]");
      if (!link || link.dataset.bsToggle) return;
      const samePage =
        link.origin === window.location.origin &&
        path(link.pathname) === path(window.location.pathname);
      if (!samePage || !link.hash) return;
      const panel = bootstrap.Offcanvas.getInstance(menu);
      if (panel) panel.hide();
    });
  });
}

/* ---------- Video modals ----------
   A [data-video-modal] talks to its player through the message API of Vimeo:
   closing the modal pauses the video and rewinds it, so it starts from the beginning when the
   modal is opened again; the [data-video-progress] slider follows the playback and moves it.
   The slider stays disabled until the player has told the length of the video.
   A YouTube video is paused and rewound only when its address has `enablejsapi=1`.
   The iframe must stay in place: the cookie consent script keeps a reference to it and
   only unlocks the iframes that were on the page when it loaded. */

function setupVideoModals() {
  const send = (iframe, message) => {
    if (iframe.contentWindow) iframe.contentWindow.postMessage(JSON.stringify(message), "*");
  };
  const follow = (iframe) => {
    send(iframe, { method: "addEventListener", value: "timeupdate" });
    send(iframe, { method: "getDuration" });
  };
  const players = [];

  document.querySelectorAll("[data-video-modal]").forEach((modal) => {
    const iframe = modal.querySelector("iframe");
    const slider = modal.querySelector("[data-video-progress]");
    if (!iframe) return;
    const player = { iframe, slider, duration: 0, dragging: false };
    players.push(player);

    // Position between 0 and 1.
    player.show = (position) => {
      if (!slider) return;
      slider.value = position;
      slider.style.setProperty("--odh-progress", `${position * 100}%`);
    };
    player.setDuration = (seconds) => {
      player.duration = Number(seconds) || 0;
      if (slider) slider.disabled = !player.duration;
    };

    if (slider) {
      slider.addEventListener("pointerdown", () => (player.dragging = true));
      slider.addEventListener("input", () => {
        player.show(Number(slider.value));
        send(iframe, { method: "setCurrentTime", value: Number(slider.value) * player.duration });
      });
      slider.addEventListener("change", () => (player.dragging = false));
    }

    // The player announces itself with a "ready" message; these cover the case it was missed.
    iframe.addEventListener("load", () => follow(iframe));
    modal.addEventListener("shown.bs.modal", () => follow(iframe));
    modal.addEventListener("hide.bs.modal", () => {
      send(iframe, { method: "pause" });
      send(iframe, { method: "setCurrentTime", value: 0 });
      send(iframe, { event: "command", func: "pauseVideo", args: [] });
      send(iframe, { event: "command", func: "seekTo", args: [0, true] });
      player.dragging = false;
      player.show(0);
    });
  });

  window.addEventListener("message", (event) => {
    const player = players.find(({ iframe }) => iframe.contentWindow === event.source);
    if (!player) return;
    let data = event.data;
    if (typeof data === "string") {
      try {
        data = JSON.parse(data);
      } catch (error) {
        return;
      }
    }
    if (!data) return;
    if (data.event === "ready") follow(player.iframe);
    if (data.method === "getDuration") player.setDuration(data.value);
    if (data.event === "timeupdate" && data.data) {
      if (data.data.duration) player.setDuration(data.data.duration);
      if (!player.dragging) player.show(Number(data.data.percent) || 0);
    }
  });
}

// Enable smooth scrolling on full page load
document.addEventListener("readystatechange", (event) => {
  if (event.target.readyState === "complete") {
    document.querySelector("html").style.setProperty("scroll-behavior", "smooth", "important");
  }
});
