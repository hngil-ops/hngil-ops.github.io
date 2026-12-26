/* 민키 허브 — 공통 스크립트 (테마 전환, 연도, 외부 링크 표시) */
(function () {
  "use strict";

  var root = document.documentElement;
  var KEY = "minki-theme";

  function currentTheme() {
    return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  }

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    try { localStorage.setItem(KEY, theme); } catch (e) {}
    var btn = document.querySelector(".theme-toggle");
    if (btn) {
      var next = theme === "dark" ? "라이트 모드로 보기" : "다크 모드로 보기";
      btn.setAttribute("aria-label", next);
      btn.setAttribute("title", next);
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    }
  }

  function init() {
    var btn = document.querySelector(".theme-toggle");
    if (btn) {
      applyTheme(currentTheme());
      btn.addEventListener("click", function () {
        applyTheme(currentTheme() === "dark" ? "light" : "dark");
      });
    }

    // 연도
    var y = document.getElementById("year");
    if (y) y.textContent = String(new Date().getFullYear());

    // 모바일에서 현재 탭이 보이도록 가로 내비게이션을 살짝 스크롤
    var nav = document.querySelector(".main-nav");
    var active = nav && nav.querySelector('a[aria-current="page"]');
    if (nav && active && nav.scrollWidth > nav.clientWidth + 4) {
      nav.scrollLeft = Math.max(0, active.offsetLeft - nav.clientWidth / 2 + active.offsetWidth / 2);
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
