(function () {
  "use strict";
  var KEY = "survey-drone-course-v1";
  var state = { done: {}, checks: {}, last: "", quiz: null };
  try { state = Object.assign(state, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) {}
  var syncRef = null, syncOn = false, pushTimer = null, pushing = false, pushAgain = false;
  function saveLocal() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function save() { state.updated = Date.now(); saveLocal(); schedulePush(); }
  function schedulePush() {
    if (!syncRef) return;
    clearTimeout(pushTimer);
    pushTimer = setTimeout(push, 1200);
  }
  function push() {
    if (!syncRef) return;
    if (pushing) { pushAgain = true; return; }
    pushing = true;
    syncRef.set({ updated: state.updated || 0, json: JSON.stringify(state) }).then(function () { setSync(true); }, function () { setSync(false); })
      .then(function () { pushing = false; if (pushAgain) { pushAgain = false; push(); } });
  }
  function setSync(on) {
    syncOn = on;
    var n = document.getElementById("sync-note");
    if (n) n.textContent = syncNote();
  }
  function syncNote() {
    return syncOn ? "Your progress and quiz results are saved to your Claude account and follow you to any device where you open this page signed in."
      : "Your progress is saved in this browser only. Open the course from your Claude link to save it across devices.";
  }
  function startSync() {
    if (!window.claude || typeof window.claude.use !== "function") return;
    Promise.all([window.claude.use("db"), window.claude.use("user")]).then(function (r) {
      if (!r[0] || !r[1]) return null;
      return r[1].id().then(function (id) {
        if (!id) return;
        syncRef = r[0].doc("data/users/" + id + "/progress");
        var first = true;
        syncRef.onSnapshot(function (snap) {
          var d = snap.exists ? snap.data() : null, remote = null;
          if (d && typeof d.json === "string") { try { remote = JSON.parse(d.json); } catch (e) {} }
          if (remote && (remote.updated || 0) > (state.updated || 0)) {
            state = Object.assign({ done: {}, checks: {}, last: "", quiz: null }, remote);
            saveLocal();
            var midQuiz = document.getElementById("quiz-form") && !state.quiz && (location.hash || "").slice(1) === QUIZ_PAGE;
            if (nav && !midQuiz) route();
          } else if (first && (state.updated || 0) > ((remote && remote.updated) || 0)) push();
          first = false; setSync(true);
        }, function () { syncRef = null; setSync(false); });
      });
    }).catch(function () {});
  }

  var pages = {}, nav = null, order = [], quiz = null;
  var QUIZ_PAGE = "p-m0-diagnostic";
  var MARKS = {
    skip: { label: "Skip the concept", cls: "m-skip", text: "You know this. The Concept part is folded away. Do the Bench demo, the Build task and Predict and explain as written." },
    shorten: { label: "Shorten", cls: "m-shorten", text: "You mostly know this. Read the Concept part in 5 minutes instead of 12 and give the saved time to the Build task." },
    keep: { label: "Full lesson", cls: "m-keep", text: "Run this lesson as written." },
    extend: { label: "Add a bridge", cls: "m-extend", text: "The quiz showed a missing idea this lesson builds on. Do the 20 minute bridge first, then run the lesson as written." }
  };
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

  function sideTag(id) {
    var a = areaFor(id); if (!a) return "";
    var mk = state.quiz.results[a.id].mark; if (mk === "keep") return "";
    return ' <span class="pill small ' + MARKS[mk].cls + '">' + MARKS[mk].label + "</span>";
  }
  function renderSide(current) {
    var h = '<a class="plain" href="#home">Course home</a>', lastTrack = "";
    nav.modules.forEach(function (m, i) {
      if (m.track !== lastTrack) { h += "<h2>" + esc(m.track) + "</h2>"; lastTrack = m.track; }
      var d = modDone(m), all = d === m.sessions.length;
      var open = m.overview === current || m.sessions.indexOf(current) >= 0 || m.extras.indexOf(current) >= 0;
      h += "<details" + (open ? " open" : "") + '><summary class="' + (all ? "all-done" : "") + '"><span class="num">' + esc(m.badge) +
        "</span><span>" + esc(m.name) + '</span><span class="frac">' + d + "/" + m.sessions.length + "</span></summary><ul>";
      h += '<li><a class="plain' + (m.overview === current ? " current" : "") + '" href="#' + m.overview + '">Overview</a></li>';
      m.sessions.forEach(function (id) {
        h += '<li><a class="' + (state.done[id] ? "done " : "") + (id === current ? "current" : "") + '" href="#' + id +
          '"><span class="dot"></span><span>' + esc(id === QUIZ_PAGE ? "Placement quiz" : pages[id].short) + sideTag(id) + "</span></a></li>";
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
    var h = '<div class="hero"><div class="eyebrow">Toward rockets and satellites</div><h1>Learn the physics. Fly a rocket. Hear a satellite. Drive a rover.</h1>' +
      "<p>Four modules take you from the basic equations of motion to orbits, from a store-bought rocket kit to one you designed, from a two radio link to data from a real satellite, and to a rover you command across a delay. No calculus needed. Each session ends with something you can measure.</p>" +
      '<div class="row">';
    if (nx) h += '<a class="btn go" href="#' + nx + '">' + (d ? "Continue" : "Start") + ": " + esc(nx === QUIZ_PAGE ? "Placement quiz" : pages[nx].short) + "</a>";
    else h += "<strong>Every session is done.</strong>";
    h += '<span class="note">' + d + " of " + total + " sessions done</span></div></div>";
    h += '<div class="chips">';
    [["p-space", "Start here"], ["p-safety", "Safety"], ["p-verify-first", "What was checked"], ["p-mission", "Aircraft mission"], ["p-parts", "Aircraft parts"]]
      .forEach(function (c) { if (pages[c[0]]) h += '<a class="chip" href="#' + c[0] + '">' + c[1] + "</a>"; });
    h += "</div>";
    if (quiz && state.quiz) h += '<section class="plan"><h2>Your plan from the placement quiz</h2>' + planTable() + "</section>";
    else if (quiz) h += '<a class="card quiz-card" href="#' + QUIZ_PAGE + '"><span class="label">Start here</span><span class="name">Take the placement quiz</span><span class="frac">' + qCount() + ' questions, about ' + Math.round(qCount() / 2) + ' minutes. Your score decides which lessons are shortened and which get extra groundwork.</span></a>';
    var lastT = "";
    nav.modules.forEach(function (m) {
      if (m.track !== lastT) { h += (lastT ? "</div>" : "") + '<h2 class="track">' + esc(m.track) + '</h2><p class="note">' + (m.track.indexOf("Space") === 0 ? "The main course. Physics, rockets, radio and satellites, and a rover." : "The earlier course, kept in full: build and fly a survey quadcopter, then design, mesh, forest autonomy and applications.") + '</p><div class="cards">'; lastT = m.track; }
      var md = modDone(m), n = m.sessions.length;
      h += '<a class="card" href="#' + m.overview + '"><span class="label">' + esc(m.label) + '</span><span class="name">' + esc(m.name) +
        '</span><span class="meter"><div style="width:' + (n ? 100 * md / n : 0) + '%"></div></span><span class="frac">' + md + " of " + n + " sessions</span></a>";
    });
    main.innerHTML = h + '</div><p class="note" id="sync-note"></p>' +
      '<section class="savefile"><h2>Save file</h2><p>Download your progress, checklists and quiz results as one file. Upload it here, on any device or browser, to restore them.</p>' +
      '<div class="row"><button class="btn ghost" type="button" id="export-btn">Download save file</button>' +
      '<label class="btn ghost" for="import-file">Restore from a save file</label><input type="file" id="import-file" accept=".json,application/json" class="visually-hidden">' +
      '<button class="btn ghost" type="button" id="copy-save">Copy save data instead</button></div>' +
      '<p class="note" id="save-msg" role="status"></p><div id="import-confirm"></div></section>';
    document.getElementById("sync-note").textContent = syncNote();
    wireSaveFile();
  }

  function renderPage(id, anchor) {
    var p = pages[id];
    var h = '<div class="eyebrow">' + esc(p.group) + "</div><h1>" + esc(p.title) + "</h1>" + p.html;
    if (id === QUIZ_PAGE && quiz) {
      main.innerHTML = '<div class="eyebrow">' + esc(p.group) + '</div><h1>Placement quiz</h1><div id="quiz-host"></div>' +
        '<details class="folded"><summary>The hands-on version of this diagnostic</summary>' + p.html + "</details>";
      renderQuiz(main.querySelector("#quiz-host"));
    } else main.innerHTML = h;
    adapt(id);
    addVideos(p);
    var boxes = main.querySelectorAll("li input[type=checkbox]");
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


  // ---------- placement quiz ----------
  function qCount() { return quiz.areas.reduce(function (n, a) { return n + a.questions.length; }, 0); }
  function isRight(q, v) {
    if (v == null || v === "") return false;
    if (q.type === "number") { var x = parseFloat(String(v).replace(",", ".")); return !isNaN(x) && Math.abs(x - q.answer) <= q.tol + 1e-9; }
    return Number(v) === q.answer;
  }
  function gradeArea(a, ans) {
    var wrong = 0, keyWrong = false, right = 0, scored = 0;
    a.questions.forEach(function (q, i) {
      var v = ans[a.id + "-" + i];
      if (a.id === "rules" && (i === 0 || i === 5)) return;
      scored++;
      if (isRight(q, v)) right++; else { wrong++; if (q.key) keyWrong = true; }
    });
    var mark;
    if (a.id === "rules") {
      if (Number(ans["rules-0"]) === 0) mark = "skip";
      else if (Number(ans["rules-5"]) === 1) mark = "extend";
      else mark = wrong === 0 ? "shorten" : "keep";
    } else mark = keyWrong ? "extend" : wrong === 0 ? "skip" : wrong === 1 ? "shorten" : "keep";
    return { mark: mark, right: right, scored: scored };
  }
  function areaFor(id) {
    if (!quiz || !state.quiz) return null;
    for (var i = 0; i < quiz.areas.length; i++) if (quiz.areas[i].lessons.indexOf(id) >= 0) return state.quiz.results[quiz.areas[i].id] ? quiz.areas[i] : null;
    return null;
  }
  function pill(mark) { return '<span class="pill ' + MARKS[mark].cls + '">' + MARKS[mark].label + "</span>"; }
  function planTable() {
    var h = '<div class="tablewrap"><table><thead><tr><th>Area</th><th>Score</th><th>Result</th><th>What changes</th></tr></thead><tbody>';
    quiz.areas.forEach(function (a) {
      var r = state.quiz.results[a.id], what;
      if (!r) { h += "<tr><td><strong>" + esc(a.name) + '</strong><br><span class="note">' + esc(a.module) + '</span></td><td colspan="3">New since you took the quiz. Retake it to place this area.</td></tr>'; return; }
      var links = a.lessons.map(function (id) { return '<a href="#' + id + '">' + esc(pages[id] ? pages[id].short.split(":")[0] : id) + "</a>"; }).join(", ");
      if (a.id === "rules") what = r.mark === "skip" ? "Skip the study plan. Still read the rules for this mission." : r.mark === "shorten" ? "Do the study plan, moving faster through Weeks 1 and 2." : r.mark === "extend" ? esc(a.bridge) : "Do the study plan as written, starting this week.";
      else what = r.mark === "skip" ? "Concept folded away in " + links + "." : r.mark === "shorten" ? "Concept in 5 minutes in " + links + "." : r.mark === "extend" ? "Bridge first: " + esc(a.bridge) : "No change. " + links + " as written.";
      h += "<tr><td><strong>" + esc(a.name) + "</strong><br><span class=\"note\">" + esc(a.module) + "</span></td><td>" + r.right + " of " + r.scored + "</td><td>" + pill(r.mark) + "</td><td>" + what + "</td></tr>";
    });
    return h + "</tbody></table></div>";
  }
  function planText() {
    var t = "| Gap | Score | Diagnostic result | Change to the course |\n| --- | --- | --- | --- |\n";
    var word = { skip: "not a gap", shorten: "partly true", keep: "confirmed", extend: "confirmed" };
    quiz.areas.forEach(function (a) {
      var r = state.quiz.results[a.id]; if (!r) return;
      t += "| " + a.name + " | " + r.right + "/" + r.scored + " | " + word[r.mark] + " | " + MARKS[r.mark].label + (r.mark === "extend" ? ": " + a.bridge : "") + " |\n";
    });
    return t;
  }
  function renderQuiz(host) {
    var done = !!state.quiz, ans = done ? state.quiz.answers : {};
    var h = "";
    if (done) {
      h += '<section class="plan"><h2>Your plan</h2><p>Each lesson named below now opens with your result and is adjusted to match. No build task is ever skipped.</p>' + planTable() +
        '<div class="row"><button class="btn ghost" type="button" id="copy-plan">Copy results for PROGRESS.md</button><button class="btn ghost" type="button" id="retake">Retake the quiz</button><span class="note" id="plan-msg" role="status"></span></div></section>';
    } else {
      h += '<p><strong>' + qCount() + ' questions, about ' + Math.round(qCount() / 2) + ' minutes.</strong> Answer from what you know now. Do not look anything up: a looked-up answer hides the gap and you get a worse plan. If you do not know, pick the answer marked I don\'t know. Do not guess: a lucky guess hides a gap, and an honest answer gets you the groundwork for it.</p>' +
        "<p>Your score in each area decides how the lessons for that area are shown: concept folded away, concept shortened, full lesson, or a 20 minute bridge added first.</p>";
    }
    h += '<form id="quiz-form" novalidate>';
    quiz.areas.forEach(function (a, ai) {
      h += '<fieldset class="q-area"><legend>' + (ai + 1) + ". " + esc(a.name) + (done && state.quiz.results[a.id] ? " " + pill(state.quiz.results[a.id].mark) : "") + "</legend>";
      a.questions.forEach(function (q, i) {
        var id = a.id + "-" + i, v = ans[id], ok = done && isRight(q, v);
        var unscored = a.id === "rules" && (i === 0 || i === 5);
        h += '<div class="q' + (done && !unscored ? (ok ? " right" : " wrong") : "") + '"><p class="q-text" id="lbl-' + id + '">' + esc(q.q) + "</p>";
        if (q.type === "choice") {
          q.options.forEach(function (o, oi) {
            h += '<label class="opt"><input type="radio" name="' + id + '" id="' + id + "-" + oi + '" value="' + oi + '"' + (String(v) === String(oi) ? " checked" : "") + (done ? " disabled" : "") + "> " + esc(o) +
              (done && !unscored && oi === q.answer ? ' <span class="tag">correct answer</span>' : "") + "</label>";
          });
          if (!unscored) h += '<label class="opt idk"><input type="radio" name="' + id + '" id="' + id + '-idk" value="idk"' + (v === "idk" ? " checked" : "") + (done ? " disabled" : "") + "> I don't know</label>";
        } else {
          h += '<label class="num"><input type="text" inputmode="decimal" name="' + id + '" id="' + id + '" aria-labelledby="lbl-' + id + '" value="' + esc(v == null || v === "idk" ? "" : v) + '"' + (done || v === "idk" ? " disabled" : "") + "> " + esc(q.unit) + "</label>" +
            '<label class="opt idk"><input type="checkbox" class="idk-box" data-for="' + id + '" id="' + id + '-idk"' + (v === "idk" ? " checked" : "") + (done ? " disabled" : "") + "> I don't know</label>";
          if (done) h += '<p class="note">Answer: ' + q.answer + " " + esc(q.unit) + "</p>";
        }
        if (done) h += '<p class="why">' + (unscored ? "" : ok ? "<strong>Right.</strong> " : v === "idk" ? "<strong>You said you did not know.</strong> " : "<strong>Not yet.</strong> ") + esc(q.why) + "</p>";
        h += "</div>";
      });
      h += "</fieldset>";
    });
    if (!done) h += '<div class="row"><button class="btn go" type="submit">Score my quiz and build my plan</button></div>';
    h += "</form>";
    host.innerHTML = h;
    var form = host.querySelector("#quiz-form");
    form.querySelectorAll(".idk-box").forEach(function (k) {
      k.addEventListener("change", function () {
        var inp = form.querySelector('input[name="' + k.getAttribute("data-for") + '"]');
        inp.disabled = k.checked; if (k.checked) inp.value = "";
      });
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var answers = {}, results = {};
      quiz.areas.forEach(function (a) {
        a.questions.forEach(function (q, i) {
          var id = a.id + "-" + i;
          if (q.type === "choice") { var c = form.querySelector('input[name="' + id + '"]:checked'); if (c) answers[id] = c.value; }
          else {
            var t = form.querySelector('input[name="' + id + '"]').value.trim(), k = form.querySelector("#" + id + "-idk");
            if (k && k.checked) answers[id] = "idk"; else if (t) answers[id] = t;
          }
        });
        results[a.id] = gradeArea(a, answers);
      });
      state.quiz = { answers: answers, results: results };
      state.done[QUIZ_PAGE] = 1; save(); route();
    });
    if (done) {
      host.querySelector("#retake").addEventListener("click", function () { state.quiz = null; delete state.done[QUIZ_PAGE]; save(); route(); });
      host.querySelector("#copy-plan").addEventListener("click", function () {
        var msg = host.querySelector("#plan-msg");
        navigator.clipboard.writeText(planText()).then(function () { msg.textContent = "Copied."; }, function () { msg.textContent = "Copy was blocked."; });
      });
    }
  }
  function adapt(id) {
    var a = areaFor(id); if (!a) return;
    var mark = state.quiz.results[a.id].mark, m = MARKS[mark];
    var b = el("aside", { "class": "adapt " + m.cls });
    var h = '<div class="adapt-head">' + pill(mark) + "<strong>Your quiz result: " + esc(a.name) + "</strong></div><p>" + (a.id === "rules"
      ? (mark === "skip" ? "You hold a certificate. Skip this study plan. Still read the rules for this mission." : mark === "shorten" ? "You know the basics. Move faster through Weeks 1 and 2." : mark === "extend" ? "Your site showed controlled airspace." : "Do this plan as written, starting this week.")
      : m.text) + "</p>";
    if (mark === "extend") h += '<label class="bridge"><input type="checkbox" id="bridge-' + a.id + '"' + (state.checks["bridge-" + a.id] ? " checked" : "") + "> <span><strong>Bridge:</strong> " + esc(a.bridge) + "</span></label>";
    h += '<p class="note">' + esc(a.always) + ' <a href="#' + QUIZ_PAGE + '">See your whole plan</a></p>';
    b.innerHTML = h;
    var first = main.querySelector("h1");
    first.parentNode.insertBefore(b, first.nextSibling);
    var cb = b.querySelector("input[type=checkbox]");
    if (cb) cb.addEventListener("change", function () { state.checks["bridge-" + a.id] = cb.checked; save(); });
    if (a.id === "rules") return;
    var hs = main.querySelectorAll("h2"), concept = null;
    for (var i = 0; i < hs.length; i++) if (/^\s*\d+\.\s*Concept/.test(hs[i].textContent)) { concept = hs[i]; break; }
    if (!concept) return;
    if (mark === "shorten") {
      concept.insertAdjacentHTML("afterend", '<p class="adapt-inline m-shorten">Your plan: read this part in 5 minutes.</p>');
    } else if (mark === "skip") {
      var d = el("details", { "class": "folded" });
      d.appendChild(el("summary", {}, "Concept is folded away because you scored full marks on this area. Open it if you want it."));
      var n = concept.nextSibling;
      while (n && !(n.nodeType === 1 && n.tagName === "H2")) { var nx = n.nextSibling; d.appendChild(n); n = nx; }
      concept.parentNode.insertBefore(d, concept.nextSibling);
    }
  }


  // ---------- save file ----------
  function saveFileText() {
    return JSON.stringify({ app: "survey-drone-course", version: 1, exported: new Date().toISOString(), state: state }, null, 1);
  }
  function wireSaveFile() {
    var msg = document.getElementById("save-msg"), box = document.getElementById("import-confirm");
    function say(t) { msg.textContent = t; }
    document.getElementById("export-btn").addEventListener("click", function () {
      var text = saveFileText(), name = "survey-drone-course-save-" + new Date().toISOString().slice(0, 10) + ".json";
      function plain() {
        try {
          var a = document.createElement("a");
          a.href = URL.createObjectURL(new Blob([text], { type: "application/json" })); a.download = name;
          document.body.appendChild(a); a.click(); a.remove();
          say("Save file downloaded as " + name + ". If nothing downloaded, use Copy save data instead.");
        } catch (e) { say("The download was blocked. Use Copy save data instead and paste it into a text file."); }
      }
      if (window.claude && typeof window.claude.use === "function") {
        window.claude.use("downloads").then(function (d) {
          if (!d) return plain();
          return d.save({ filename: name, data: text }).then(function () { say("Save file downloaded as " + name + "."); },
            function () { say("The download did not go through. Use Copy save data instead and paste it into a text file."); });
        }, plain);
      } else plain();
    });
    document.getElementById("copy-save").addEventListener("click", function () {
      navigator.clipboard.writeText(saveFileText()).then(function () { say("Copied. Paste it into a file ending in .json to keep it."); },
        function () { say("Copy was blocked by the browser."); });
    });
    document.getElementById("import-file").addEventListener("change", function (e) {
      var f = e.target.files && e.target.files[0]; box.innerHTML = ""; if (!f) return;
      var r = new FileReader();
      r.onerror = function () { say("That file could not be read."); };
      r.onload = function () {
        var data = null;
        try { data = JSON.parse(String(r.result)); } catch (err) {}
        var st = data && data.app === "survey-drone-course" && data.state;
        if (!st || typeof st !== "object" || typeof st.done !== "object" || st.done === null) {
          say("That is not a save file from this course. Nothing was changed."); e.target.value = ""; return;
        }
        var n = order.filter(function (id) { return st.done[id]; }).length;
        var cur = order.filter(function (id) { return state.done[id]; }).length;
        say("");
        var p = el("p"); p.textContent = "This save file is from " + String(data.exported || "an unknown date").slice(0, 10) + " with " + n + " of " + order.length +
          " sessions done" + (st.quiz ? " and quiz results" : " and no quiz results") + ". You now have " + cur + " done. Restoring replaces what is here.";
        var yes = el("button", { "class": "btn go", type: "button" }, "Restore this save"), no = el("button", { "class": "btn ghost", type: "button" }, "Cancel");
        var row = el("div", { "class": "row" }); row.appendChild(yes); row.appendChild(no);
        box.appendChild(p); box.appendChild(row);
        no.addEventListener("click", function () { box.innerHTML = ""; e.target.value = ""; });
        yes.addEventListener("click", function () {
          state = { done: st.done || {}, checks: (st.checks && typeof st.checks === "object") ? st.checks : {}, last: typeof st.last === "string" ? st.last : "",
            quiz: (st.quiz && st.quiz.answers && st.quiz.results) ? st.quiz : null };
          save(); route();
          var m = document.getElementById("save-msg"); if (m) m.textContent = "Restored. " + n + " of " + order.length + " sessions done.";
        });
      };
      r.readAsText(f);
    });
  }


  // ---------- videos ----------
  function videoId(url) { var m = /(?:v=|youtu\.be\/)([A-Za-z0-9_-]{11})/.exec(url || ""); return m ? m[1] : null; }
  function addVideos(p) {
    if (!p.videos || !p.videos.length) return;
    var canEmbed = !window.claude && !/claude/i.test(location.hostname);
    var sec = el("section", { "class": "videos" });
    sec.appendChild(el("h2", {}, p.videos.length > 1 ? "Watch: " + p.videos.length + " videos for this lesson" : "Watch: a video for this lesson"));
    var note = el("p", { "class": "note" });
    note.textContent = "Picked to build intuition for this lesson. They are other people's videos and were chosen from search results, not reviewed minute by minute. Where a video and the lesson disagree on a number, use the lesson.";
    sec.appendChild(note);
    p.videos.forEach(function (v) {
      var id = videoId(v.url); if (!id) return;
      var card = el("div", { "class": "video" });
      var frame = el("div", { "class": "video-frame" });
      if (canEmbed) {
        var btn = el("button", { type: "button", "class": "video-play", "aria-label": "Play video here" });
        var img = el("img", { src: "https://i.ytimg.com/vi/" + id + "/hqdefault.jpg", alt: "", loading: "lazy" });
        btn.appendChild(img); btn.appendChild(el("span", { "class": "play-badge" }, "Play"));
        btn.addEventListener("click", function () {
          frame.innerHTML = "";
          frame.appendChild(el("iframe", { src: "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1", title: "Video player",
            allow: "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture", allowfullscreen: "" }));
        });
        frame.appendChild(btn);
        card.appendChild(frame);
      }
      var meta = el("div", { "class": "video-meta" });
      var t = el("a", { href: "https://www.youtube.com/watch?v=" + id, target: "_blank", rel: "noopener", "class": "video-title" }); t.textContent = v.title || "Video";
      meta.appendChild(t);
      if (v.channel) { var c = el("span", { "class": "note" }); c.textContent = v.channel; meta.appendChild(c); }
      if (v.why) { var w = el("p"); w.textContent = v.why; meta.appendChild(w); }
      var o = el("a", { href: "https://www.youtube.com/watch?v=" + id, target: "_blank", rel: "noopener", "class": "chip" }); o.textContent = "Open on YouTube";
      meta.appendChild(o);
      card.appendChild(meta); sec.appendChild(card);
    });
    var hs = main.querySelectorAll("h2"), before = null;
    for (var i = 0; i < hs.length; i++) if (/^\s*\d+\.\s/.test(hs[i].textContent)) { before = hs[i]; break; }
    if (before) before.parentNode.insertBefore(sec, before); else main.appendChild(sec);
  }

  var pendingAnchor = null;
  function route() {
    var id = (location.hash || "#home").slice(1);
    if (!pages[id] && id !== "home") id = "home";
    side.classList.remove("open"); menu.setAttribute("aria-expanded", "false");
    renderSide(id);
    if (id === "home") { renderHome(); main.scrollTop = 0; } else { renderPage(id, pendingAnchor); state.last = id; saveLocal(); }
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

  Promise.all([fetch("pages.json").then(function (r) { return r.json(); }), fetch("nav.json").then(function (r) { return r.json(); }),
    fetch("quiz.json").then(function (r) { return r.json(); }).catch(function () { return null; })])
    .then(function (res) {
      res[0].forEach(function (p) { pages[p.id] = p; });
      nav = res[1]; quiz = res[2]; startSync();
      nav.modules.forEach(function (m) { order = order.concat(m.sessions); });
      route();
    })
    .catch(function () { main.innerHTML = "<h1>The course did not load</h1><p>The page could not read its lesson files. Reload the page. If you opened this file from your disk, open the hosted link instead.</p>"; });
})();
