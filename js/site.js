/* Georgian Bay Hockey Lab - site script
   CONFIG: forms are delivered straight to the GBHL inbox through FormSubmit (formsubmit.co), no email app needed.
   If GBHL.endpoint is emptied, forms fall back to opening a pre-addressed email. */
var GBHL = { email: "gbayhockeylab@gmail.com", endpoint: "https://formsubmit.co/ajax/gbayhockeylab@gmail.com", opening: new Date(2026, 11, 1) };

(function () {
  // mobile nav
  var btn = document.querySelector(".menu-btn"), nav = document.getElementById("nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // footer year
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // countdown to opening month
  var now = new Date();
  var days = Math.max(0, Math.ceil((GBHL.opening - now) / 86400000));
  var months = Math.max(0, (GBHL.opening.getFullYear() - now.getFullYear()) * 12 + GBHL.opening.getMonth() - now.getMonth());
  document.querySelectorAll("[data-days]").forEach(function (el) { el.textContent = days; });
  document.querySelectorAll("[data-months]").forEach(function (el) { el.textContent = months; });

  // reveal on scroll
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: 0.12 }) : null;
  document.querySelectorAll(".reveal").forEach(function (el) { io ? io.observe(el) : el.classList.add("in"); });

  // contact tabs
  var tabs = document.querySelectorAll(".tabs button");
  function show(id) {
    tabs.forEach(function (t) {
      var on = t.dataset.tab === id;
      t.setAttribute("aria-selected", on ? "true" : "false");
      var p = document.getElementById(t.dataset.tab);
      if (p) p.hidden = !on;
    });
  }
  tabs.forEach(function (t) { t.addEventListener("click", function () { show(t.dataset.tab); }); });
  var h = (location.hash || "").replace("#", "");
  if (h && document.getElementById(h) && document.querySelector('[data-tab="' + h + '"]')) show(h);

  // forms
  document.querySelectorAll("form.f").forEach(function (form) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      if (!form.reportValidity()) return;
      var fd = new FormData(form), lines = [], subject = form.dataset.subject || "Website enquiry";
      var seen = {};
      fd.forEach(function (v, k) {
        if (!String(v).trim()) return;
        seen[k] = seen[k] ? seen[k] + ", " + v : v;
      });
      Object.keys(seen).forEach(function (k) { lines.push(k + ": " + seen[k]); });
      var text = subject + "\n\n" + lines.join("\n");
      var done = form.querySelector(".done");
      var pre = done.querySelector("pre");
      pre.textContent = text;

      if (GBHL.endpoint) {
        fd.append("_subject", subject);
        fd.append("_template", "table");
        if (fd.get("Email")) fd.append("_replyto", fd.get("Email"));
        done.querySelector("p").textContent = "Sending...";
        fetch(GBHL.endpoint, { method: "POST", body: fd, headers: { Accept: "application/json" } })
          .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return r.ok && String(j.success) !== "false"; }); })
          .then(function (ok) { done.querySelector("p").textContent = ok ? "Thanks! Your message reached the GBHL team. We'll be in touch." : "Something went wrong. Please copy your message below and email it to " + GBHL.email + "."; })
          .catch(function () { done.querySelector("p").textContent = "We couldn't send that. Please copy your message below and DM us on Instagram."; });
      } else if (GBHL.email) {
        location.href = "mailto:" + GBHL.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(text);
        done.querySelector("p").textContent = "Your email app should open with this message ready to send. If it didn't, copy it below and send it to " + GBHL.email + ".";
      }
      done.classList.add("show");
      done.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });

  document.querySelectorAll("[data-copy]").forEach(function (b) {
    b.addEventListener("click", function () {
      var pre = b.closest(".done").querySelector("pre");
      if (navigator.clipboard) navigator.clipboard.writeText(pre.textContent).then(function () { b.textContent = "Copied"; }, function () { b.textContent = "Select and copy above"; });
    });
  });
})();
