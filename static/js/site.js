(function () {
  var root = document.documentElement;

  // Theme toggle (dark-first with persistent preference)
  document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("theme", next);
      } catch (e) {}
    });
  });

  // Mobile navigation toggle
  var menuBtn = document.querySelector("[data-menu]");
  var nav = document.querySelector("[data-nav]");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        nav.classList.remove("open");
        menuBtn.setAttribute("aria-expanded", "false");
      });
    });
  }

  // Graceful image fallback (never show broken image icons)
  document.querySelectorAll("img[data-img-fallback]").forEach(function (img) {
    img.addEventListener("error", function () {
      img.hidden = true;
      var fallback = img.nextElementSibling;
      if (fallback) fallback.hidden = false;
    });
  });

  // Instant project category filtering with URL sync
  var filterBar = document.querySelector("[data-project-filters]");
  var grid = document.querySelector("[data-project-grid]");
  if (filterBar && grid) {
    var buttons = filterBar.querySelectorAll("[data-filter]");
    var cards = grid.querySelectorAll("[data-categories]");
    var countEl = filterBar.querySelector("[data-filter-count]");
    var emptyEl = document.querySelector("[data-filter-empty]");

    function applyFilter(filter, updateUrl) {
      var visible = 0;
      cards.forEach(function (card) {
        var cats = (card.getAttribute("data-categories") || "").split(/\s+/);
        var match = filter === "all" || cats.indexOf(filter) !== -1;
        card.hidden = !match;
        if (match) visible += 1;
      });

      buttons.forEach(function (btn) {
        var active = btn.getAttribute("data-filter") === filter;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-pressed", active ? "true" : "false");
      });

      if (countEl) {
        countEl.textContent = visible + (visible === 1 ? " project" : " projects");
      }
      if (emptyEl) {
        emptyEl.hidden = visible !== 0;
      }
      if (updateUrl && window.history && window.history.replaceState) {
        var url = new URL(window.location.href);
        if (filter === "all") {
          url.searchParams.delete("category");
        } else {
          url.searchParams.set("category", filter);
        }
        window.history.replaceState({}, "", url.toString());
      }
    }

    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        applyFilter(btn.getAttribute("data-filter"), true);
      });
    });

    var initial = filterBar.getAttribute("data-initial-filter") || "all";
    if (initial && initial !== "all") {
      applyFilter(initial, false);
    }
  }
})();
