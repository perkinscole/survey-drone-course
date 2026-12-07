(function () {
  "use strict";
  var KEY = "survey-drone-course-v1";
  var state = { done: {}, checks: {}, last: "" };
  try { state = Object.assign(state, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }

  var pages = {}, nav = null, order = [];
  var main = document.getElementById("main"), side = document.getElementById("side"), menu = document.getElementById("menu");

  function el(tag, attrs, html) {
    var n = document.createElement(tag);
    for (var k in attrs || {}) n.setAttribute(k, attrs[k]);
    if (html != null) n.innerHTML = html;
    return n;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function modDone(m) { return m.sessions.filter(function (id) { return state.done[id]; }).length; }
  function nextUp() {
    for (var i = 0; i < order.length; i++) if (!state.done[order[i]]) return order[i];
    return null;
  }

  function renderSide(current) {
    var h = '<a class="plain" href="#home">Course home</a><h2>Modules</h2>';
    nav.modules.forEach(function (m, i) {
      var d = modDone(m), all = d === m.sessions.length;
      var open = m.overview === current || m.sessions.indexOf(current) >= 0 || m.extras.indexOf(current) >= 0;
      h += "<details" + (open ? " open" : "") + '><summary class="' + (all ? "all-done" : "") + '"><span class="num">' + i +
        "</span><span>" + esc(m.name) + '</span><span class="frac">' + d + "/" + m.sessions.length + "</span></summary><ul>";
      h += '<li><a class="plain' + (m.overview === current ? " current" : "") + '" href="#' + m.overview + '">Overview</a></li>';
      m.sessions.forEach(function (id) {
        h += '<li><a class="' + (state.done[id] ? "done " : "") + (id === current ? "current" : "") + '" href="#' + id +
          '"><span class="dot"></span><span>' + esc(pages[id].short) + "</span></a></li>";
      });
      if (m.extras.length) {
        var eopen = m.extras.indexOf(current) >= 0;
        h += '<li><details class="more"' + (eopen ? " open" : "") + "><summary>Tutor prompts, templates and notes</summary><ul>";
        m.extras.forEach(function (id) {
          h += '<li><a class="plain' + (id === current ? " current" : "") + '" href="#' + id + '">' + esc(pages[id].short) + "</a></li>";
        });
        h += "</ul></details></li>";
      }
      h += "</ul></details>";
    });
    h += "<h2>Reference</h2><ul>";
    nav.reference.forEach(function (id) {
      h += '<li><a class="plain' + (id === current ? " current" : "") + '" href="#' + id + '">' + esc(pages[id].short) + "</a></li>";
    });
    side.innerHTML = h + "</ul>";
    var total = order.length, d = order.filter(function (id) { return state.done[id]; }).length;
    document.getElementById("top-bar").style.width = (total ? (100 * d / total) : 0) + "%";
    document.getElementById("top-count").textContent = d + " of " + total + " sessions done";
  }

  function renderHome() {
    var total = order.length, d = order.filter(function (id) { return state.done[id]; }).length, nx = nextUp();
    var h = '<div class="hero"><div class="eyebrow">A 12 week build</div><h1>Build a survey drone. Map invasive plants on the Charles.</h1>' +
      "<p>You build a small quadcopter to aerospace practice, pass the FAA remote pilot exam, and fly a survey of invasive reed on a river marsh. Each session ends with something you can measure.</p>" +
      '<div class="row">';
    if (nx) h += '<a class="btn go" href="#' + nx + '">' + (d ? "Continue" : "Start") + ": " + esc(pages[nx].short) + "</a>";
    else h += "<strong>Every session is done.</strong>";
    h += '<span class="note">' + d + " of " + total + " sessions done</span></div></div>";
    h += '<div class="chips">';
    [["p-mission", "The mission"], ["p-aircraft", "The aircraft"], ["p-safety", "Safety"], ["p-parts", "Parts list"], ["p-verify-first", "What was checked"]]
      .forEach(function (c) { if (pages[c[0]]) h += '<a class="chip" href="#' + c[0] + '">' + c[1] + "</a>"; });
    h += '</div><div class="cards">';
    nav.modules.forEach(function (m) {
      var md = modDone(m), n = m.sessions.length;
      h += '<a class="card" href="#' + m.overview + '"><span class="label">' + esc(m.label) + '</span><span class="name">' + esc(m.name) +
        '</span><span class="meter"><div style="width:' + (n ? 100 * md / n : 0) + '%"></div></span><span class="frac">' + md + " of " + n + " sessions</span></a>";
    });
    main.innerHTML = h + '</div><p class="note">Your progress is saved in this browser only. It does not follow you to another device.</p>';
  }

  function renderPage(id, anchor) {
    var p = pages[id];
    var h = '<div class="eyebrow">' + esc(p.group) + "</div><h1>" + esc(p.title) + "</h1>" + p.html;
    main.innerHTML = h;
    var boxes = main.querySelectorAll("input[type=checkbox]");
    var saved = state.checks[id] || {};
    boxes.forEach(function (b, i) {
      b.disabled = false; b.id = "chk-" + i; b.checked = !!saved[i];
      var li = b.closest("li"); if (li && b.checked) li.classList.add("checked");
      b.addEventListener("change", function () {
        state.checks[id] = state.checks[id] || {}; state.checks[id][i] = b.checked;
        if (li) li.classList.toggle("checked", b.checked); save();
      });
    });
    if (p.tutor) {
      var t = el("section", { "class": "tutor" });
      t.innerHTML = "<h2>Check your work with the tutor</h2><p class=\"note\">Copy this prompt into an AI assistant, then report what you built and measured. It asks three questions about your result.</p>" +
        '<div class="row"><button class="btn ghost" id="copy-tutor" type="button">Copy the tutor prompt</button><span class="note" id="copy-msg" role="status"></span></div>' +
        "<details><summary>Read the prompt</summary><pre></pre></details>";
      t.querySelector("pre").textContent = p.tutor;
      main.appendChild(t);
      t.querySelector("#copy-tutor").addEventListener("click", function () {
        var msg = t.querySelector("#copy-msg");
        navigator.clipboard.writeText(p.tutor).then(function () { msg.textContent = "Copied."; },
          function () { t.querySelector("details").open = true; msg.textContent = "Copy was blocked. Select the text below."; });
      });
    }
    var i = order.indexOf(id), f = el("div", { "class": "footer-nav" });
    if (i >= 0) {
      if (i > 0) f.appendChild(el("a", { "class": "btn ghost", href: "#" + order[i - 1] }, "Back"));
      f.appendChild(el("span", { "class": "spacer" }));
      var b = el("button", { "class": "btn " + (state.done[id] ? "ghost" : "go"), type: "button" },
        state.done[id] ? "Done. Mark as not done" : (i < order.length - 1 ? "Mark done and continue" : "Mark done"));
      b.addEventListener("click", function () {
        if (state.done[id]) { delete state.done[id]; save(); route(); return; }
        state.done[id] = 1; save();
        if (i < order.length - 1) location.hash = order[i + 1]; else location.hash = "home";
      });
      f.appendChild(b);
    } else {
      f.appendChild(el("a", { "class": "btn ghost", href: "#home" }, "Course home"));
      if (p.kind === "overview") {
        var m = nav.modules.filter(function (x) { return x.overview === id; })[0];
        if (m && m.sessions.length) { f.appendChild(el("span", { "class": "spacer" })); f.appendChild(el("a", { "class": "btn go", href: "#" + m.sessions[0] }, "Start this module")); }
      }
    }
    main.appendChild(f);
    if (anchor) { var a = document.getElementById(anchor); if (a) { a.scrollIntoView(); return; } }
    main.scrollTop = 0; window.scrollTo(0, 0);
  }

  var pendingAnchor = null;
  function route() {
    var id = (location.hash || "#home").slice(1);
    if (!pages[id] && id !== "home") id = "home";
    side.classList.remove("open"); menu.setAttribute("aria-expanded", "false");
    renderSide(id);
    if (id === "home") { renderHome(); main.scrollTop = 0; } else { renderPage(id, pendingAnchor); state.last = id; save(); }
    pendingAnchor = null;
    var cur = side.querySelector("a.current"); if (cur && cur.scrollIntoView) cur.scrollIntoView({ block: "nearest" });
  }

  main.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-anchor]"); if (!a) return;
    var target = a.getAttribute("href").slice(1), anchor = a.getAttribute("data-anchor");
    if (target === anchor) { e.preventDefault(); var n = document.getElementById(anchor); if (n) n.scrollIntoView({ behavior: "smooth" }); }
    else pendingAnchor = anchor;
  });
  menu.addEventListener("click", function () {
    var open = side.classList.toggle("open"); menu.setAttribute("aria-expanded", open ? "true" : "false");
  });
  window.addEventListener("hashchange", route);

  Promise.all([fetch("pages.json").then(function (r) { return r.json(); }), fetch("nav.json").then(function (r) { return r.json(); })])
    .then(function (res) {
      res[0].forEach(function (p) { pages[p.id] = p; });
      nav = res[1];
      nav.modules.forEach(function (m) { order = order.concat(m.sessions); });
      route();
    })
    .catch(function () { main.innerHTML = "<h1>The course did not load</h1><p>The page could not read its lesson files. Reload the page. If you opened this file from your disk, open the hosted link instead.</p>"; });
})();
