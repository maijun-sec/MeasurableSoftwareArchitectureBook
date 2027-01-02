/* ===== 《可度量的软件架构》站点交互脚本 ===== */
(function () {
  "use strict";
  var root = document.documentElement;

  /* ---------- 主题 ---------- */
  var saved = null;
  try { saved = localStorage.getItem("msa-theme"); } catch (e) {}
  if (!saved) {
    saved = (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) ? "dark" : "light";
  }
  root.setAttribute("data-theme", saved);
  var themeBtn = document.getElementById("themeBtn");
  if (themeBtn) {
    themeBtn.textContent = saved === "dark" ? "☀" : "☾";
    themeBtn.title = "切换深色 / 浅色主题";
    themeBtn.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("msa-theme", next); } catch (e) {}
      themeBtn.textContent = next === "dark" ? "☀" : "☾";
    });
  }

  /* ---------- 移动端侧栏 ---------- */
  var menuBtn = document.getElementById("menuBtn");
  if (menuBtn) {
    menuBtn.addEventListener("click", function () {
      document.body.classList.toggle("nav-open");
    });
  }

  /* ---------- 代码复制按钮 ---------- */
  var blocks = document.querySelectorAll(".content pre");
  Array.prototype.forEach.call(blocks, function (pre) {
    var code = pre.querySelector("code");
    if (!code) return;
    var btn = document.createElement("button");
    btn.className = "copy-btn";
    btn.textContent = "复制";
    btn.addEventListener("click", function () {
      var text = code.innerText;
      var done = function () { btn.textContent = "已复制"; setTimeout(function () { btn.textContent = "复制"; }, 1400); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, done);
      } else {
        var ta = document.createElement("textarea");
        ta.value = text; document.body.appendChild(ta); ta.select();
        try { document.execCommand("copy"); } catch (e) {}
        document.body.removeChild(ta); done();
      }
    });
    pre.appendChild(btn);
  });

  /* ---------- 本页目录高亮 ---------- */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc-right a"));
  if (tocLinks.length) {
    var heads = tocLinks.map(function (a) {
      return document.getElementById(a.getAttribute("href").slice(1));
    });
    var onScroll = function () {
      var y = window.scrollY + 140, cur = 0;
      heads.forEach(function (h, i) { if (h && h.offsetTop <= y) cur = i; });
      tocLinks.forEach(function (a, i) { a.classList.toggle("active", i === cur); });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- 搜索 ---------- */
  var input = document.getElementById("searchInput");
  var panel = document.getElementById("searchPanel");
  var idx = null;
  var INDEX_URL = window.__SEARCH_INDEX__ || "search-index.json";
  var BASE = window.__SEARCH_BASE__ || "";

  function loadIndex(cb) {
    if (idx) return cb(idx);
    fetch(INDEX_URL)
      .then(function (r) { return r.json(); })
      .then(function (d) { idx = d; cb(idx); })
      .catch(function () { idx = []; cb(idx); });
  }

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function render(q) {
    if (!panel) return;
    if (!q) { panel.classList.remove("open"); panel.innerHTML = ""; return; }
    loadIndex(function (data) {
      var ql = q.toLowerCase();
      var hits = [];
      data.forEach(function (doc) {
        var inTitle = doc.title.toLowerCase().indexOf(ql) >= 0;
        var inText = doc.text.toLowerCase().indexOf(ql) >= 0;
        if (inTitle || inText) hits.push({ doc: doc, strong: inTitle });
      });
      if (!hits.length) {
        panel.innerHTML = "<div class=\"s-title\">没有匹配结果</div>";
      } else {
        panel.innerHTML = "<div class=\"s-title\">找到 " + hits.length + " 条结果</div>" +
          hits.map(function (h) {
            var d = h.doc;
            var snippet = d.text.length > 100 ? d.text.slice(0, 100) + "…" : d.text;
            return "<div class=\"s-hit\" data-url=\"" + esc(d.url) + "\"><b>" +
              esc(d.title) + (h.strong ? "" : " · 正文命中") + "</b><span>" +
              esc(d.part) + " · " + esc(snippet) + "</span></div>";
          }).join("");
        panel.querySelectorAll(".s-hit").forEach(function (el) {
          el.addEventListener("click", function () { location.href = BASE + el.getAttribute("data-url"); });
        });
      }
      panel.classList.add("open");
    });
  }

  if (input) {
    input.addEventListener("focus", function () { render(input.value.trim()); });
    input.addEventListener("input", function () { render(input.value.trim()); });
    document.addEventListener("click", function (e) {
      if (panel && !panel.contains(e.target) && e.target !== input) panel.classList.remove("open");
    });
  }
  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key && e.key.toLowerCase() === "k") {
      e.preventDefault();
      if (input) { input.focus(); input.select(); }
    }
    if (e.key === "Escape" && panel) panel.classList.remove("open");
  });
})();
