/* Gesher LLC: the interactive parts of the original site, rewritten without a framework.
   Markup and classes match what the original React app produced. */
(function () {
  "use strict";
  var BASE = window.GESHER_BASE || "";
  var EMAIL = "info@gesher-llc.com";

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function svg(cls, paths) {
    return '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="' + cls + '">' + paths + "</svg>";
  }
  var ICON_MENU = svg("lucide lucide-menu w-6 h-6", '<line x1="4" x2="20" y1="12" y2="12"></line><line x1="4" x2="20" y1="6" y2="6"></line><line x1="4" x2="20" y1="18" y2="18"></line>');
  var ICON_X = svg("lucide lucide-x w-6 h-6", '<path d="M18 6 6 18"></path><path d="m6 6 12 12"></path>');
  var CHEVRON = '<path d="m6 9 6 6 6-6"></path>';

  var PRODUCTS = [
    { name: "Sawn Timber", href: "/SawnTimber", subItems: [["Hard Wood", "/Hardwood"], ["Soft Wood", "/Softwood"]] },
    { name: "MDF", href: "/MDF", subItems: [["Plain", "/PlainMDF"], ["MR", "/MRMDF"], ["FR", "/FRMDF"], ["Melamine", "/MelamineMDF"], ["Jumbo", "/JumboMDF"]] },
    { name: "Ply", href: "/Plywood", subItems: [["Commercial", "/CommercialPly"], ["Filmfaced", "/FilmfacedPly"], ["Birch", "/BirchPly"], ["Falcata", "/FalcataPly"], ["Bendy", "/BendyPly"]] },
    { name: "Chipboard", href: "/Chipboard", subItems: [["Solid", "/SolidChipboard"], ["Hollow", "/HollowChipboard"]] },
    { name: "Logs", href: "/Logs", subItems: [["Hardwood", "/HardwoodLogs"], ["Softwood", "/SoftwoodLogs"]] },
    { name: "OSB", href: "/OSB" },
    { name: "Cement Board", href: "/CementBoard" },
    { name: "Flooring", href: "/Flooring" }
  ];

  /* ---------- Header: Products dropdown (desktop) ---------- */
  function initDropdown() {
    var btn = Array.prototype.filter.call(document.querySelectorAll("header nav button"), function (b) {
      return b.textContent.trim() === "Products";
    })[0];
    if (!btn) return;
    var wrap = btn.parentNode;
    var menu = null, openItem = null;
    function close() { if (menu) { menu.remove(); menu = null; } openItem = null; }
    function build() {
      menu = document.createElement("div");
      menu.className = "absolute top-full left-0 w-56 bg-white shadow-lg rounded-md py-2 border border-gray-100";
      PRODUCTS.forEach(function (d) {
        var item = document.createElement("div");
        item.className = "relative";
        item.innerHTML = '<a class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-50 hover:text-[#B87333]" href="' + BASE + d.href + '">' + esc(d.name) + "</a>";
        var sub = null;
        item.addEventListener("mouseenter", function () {
          if (!d.subItems || sub) return;
          sub = document.createElement("div");
          sub.className = "absolute left-full top-0 w-48 bg-white shadow-lg rounded-md py-2 border border-gray-100";
          sub.innerHTML = d.subItems.map(function (p) {
            return '<a class="block px-4 py-2 text-sm text-gray-600 hover:bg-gray-50 hover:text-[#B87333]" href="' + BASE + p[1] + '">' + esc(p[0]) + "</a>";
          }).join("");
          item.appendChild(sub);
        });
        item.addEventListener("mouseleave", function () { if (sub) { sub.remove(); sub = null; } });
        menu.appendChild(item);
      });
      wrap.appendChild(menu);
    }
    wrap.addEventListener("mouseenter", function () { if (!menu) build(); });
    wrap.addEventListener("mouseleave", close);
    // Keyboard and touch: toggle on click as well
    btn.setAttribute("aria-haspopup", "true");
    btn.addEventListener("click", function (e) { e.preventDefault(); if (menu) close(); else build(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
  }

  /* ---------- Header: mobile menu ---------- */
  function initMobileMenu() {
    var header = document.querySelector("header");
    var btn = header && header.querySelector("button.md\\:hidden");
    if (!btn) return;
    btn.setAttribute("aria-label", "Menu");
    var panel = null;
    function link(href, text, cls) {
      return '<a class="' + cls + '" href="' + BASE + href + '">' + text + "</a>";
    }
    btn.addEventListener("click", function () {
      if (panel) { panel.remove(); panel = null; btn.innerHTML = ICON_MENU; return; }
      panel = document.createElement("div");
      panel.className = "md:hidden bg-white border-t";
      var top = "block py-2 text-gray-700 hover:text-[#B87333]";
      panel.innerHTML = '<div class="px-4 py-4 space-y-3">' +
        link("/Home", "Home", top) + link("/AboutUs", "About Us", top) +
        '<div class="py-2"><span class="text-gray-700 font-medium">Products</span><div class="ml-4 mt-2 space-y-2">' +
        PRODUCTS.map(function (d) {
          return "<div>" + link(d.href, esc(d.name), "block py-1 text-sm text-gray-600 hover:text-[#B87333]") +
            (d.subItems ? '<div class="ml-4 space-y-1 mt-1">' + d.subItems.map(function (p) {
              return link(p[1], "• " + esc(p[0]), "block py-0.5 text-xs text-gray-500 hover:text-[#B87333]");
            }).join("") + "</div>" : "") + "</div>";
        }).join("") + "</div></div>" +
        link("/Gallery", "Gallery", top) + link("/ContactUs", "Contact Us", top) + "</div>";
      header.appendChild(panel);
      btn.innerHTML = ICON_X;
    });
  }

  /* ---------- Gallery accordion ---------- */
  function initGallery() {
    if (!/\/Gallery(\.html)?$/.test(location.pathname)) return;
    var list = document.querySelector("section .max-w-5xl.space-y-3");
    if (!list) return;
    fetch(BASE + "/assets/gallery.json").then(function (r) { return r.json(); }).then(function (data) {
      var open = "Sawn Timber";
      var selected = {};
      Object.keys(data).forEach(function (k) { selected[k] = data[k].subcategories[0]; });
      function render() {
        list.innerHTML = Object.keys(data).map(function (p) {
          var isOpen = open === p;
          var html = '<div class="border border-gray-200 rounded-lg overflow-hidden">' +
            '<button class="w-full px-6 py-4 flex items-center justify-between bg-white hover:bg-gray-50 transition-colors" data-cat="' + esc(p) + '" aria-expanded="' + isOpen + '">' +
            '<span class="text-lg font-medium text-gray-900">' + esc(p) + "</span>" +
            svg("lucide lucide-chevron-down w-5 h-5 text-gray-600 transition-transform duration-300 " + (isOpen ? "rotate-180" : ""), CHEVRON) +
            "</button>";
          if (isOpen) {
            var imgs = data[p].images[selected[p]] || [];
            html += '<div class="overflow-hidden"><div class="p-6 bg-gray-50 border-t border-gray-200"><div class="flex flex-wrap gap-3 mb-6">' +
              data[p].subcategories.map(function (g) {
                var on = selected[p] === g;
                return '<button class="px-4 py-2 rounded-md text-sm font-medium transition-colors ' +
                  (on ? "bg-[#C4915C] text-white" : "bg-white text-gray-700 hover:bg-gray-100 border border-gray-200") +
                  '" data-sub="' + esc(g) + '" data-of="' + esc(p) + '">' + esc(g) + "</button>";
              }).join("") +
              '</div><div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">' +
              imgs.map(function (src, y) {
                return '<a href="' + BASE + "/ImageViewer?url=" + encodeURIComponent(src) + '">' +
                  '<div data-anim="zoom" style="--gd:.3s;--gdl:' + (y * 0.05) + 's" class="aspect-[3/2] rounded-lg overflow-hidden shadow-md hover:shadow-lg transition-shadow cursor-pointer">' +
                  '<img src="' + esc(src) + '" alt="' + esc(p + " - " + selected[p] + " " + (y + 1)) + '" loading="lazy" class="w-full h-full object-cover hover:scale-105 transition-transform duration-300"></div></a>';
              }).join("") + "</div></div></div>";
          }
          return html + "</div>";
        }).join("");
      }
      function grow() {
        // The original opens a section by animating its height from 0 and fading it in (0.3s).
        var panel = list.querySelector(".overflow-hidden > .p-6");
        panel = panel && panel.parentElement;
        if (!panel || !panel.animate || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
        panel.animate([{ height: "0px", opacity: 0 }, { height: panel.scrollHeight + "px", opacity: 1 }],
          { duration: 300, easing: "cubic-bezier(.42,0,.58,1)" });
      }
      list.addEventListener("click", function (e) {
        var b = e.target.closest("button");
        if (!b) return;
        if (b.dataset.cat) { open = open === b.dataset.cat ? null : b.dataset.cat; render(); grow(); }
        else if (b.dataset.sub) { selected[b.dataset.of] = b.dataset.sub; render(); }
      });
      render();
      grow();
    }).catch(function () { /* keep the server-rendered first category */ });
  }

  /* ---------- Image viewer ---------- */
  function initImageViewer() {
    if (!/\/ImageViewer(\.html)?$/.test(location.pathname)) return;
    var url = new URLSearchParams(location.search).get("url");
    if (!url || !/^(https?:\/\/|\/)/i.test(url)) return; // keeps the original "Image Not Found" view
    var section = document.querySelector("section.pt-36");
    if (!section) return;
    section.innerHTML = '<div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">' +
      '<a class="inline-flex items-center gap-2 text-[#C4915C] hover:text-[#B87333] mb-8" href="' + BASE + '/Gallery">' +
      svg("lucide lucide-arrow-left w-4 h-4", '<path d="m12 19-7-7 7-7"></path><path d="M19 12H5"></path>') +
      'Back to Gallery</a><div class="flex justify-center"><img src="' + esc(url) + '" alt="Gallery Image" class="max-w-full h-auto rounded-lg shadow-lg"></div></div>';
  }

  /* ---------- Forms ----------
     The original contact form sent nothing (it waited one second and showed a thank-you line),
     and the newsletter used the old builder's email service. Here both open the visitor's email
     app addressed to the company, so every message really reaches info@gesher-llc.com. */
  function mailto(subject, body) {
    location.href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  }
  function initForms() {
    var contact = document.querySelector("section form");
    if (contact && document.getElementById("message")) {
      contact.addEventListener("submit", function (e) {
        e.preventDefault();
        var name = document.getElementById("name").value;
        var email = document.getElementById("email").value;
        var msg = document.getElementById("message").value;
        var btn = contact.querySelector('button[type="submit"]');
        btn.disabled = true; btn.textContent = "Sending...";
        mailto("Website enquiry from " + name, msg + "\n\n" + name + "\n" + email);
        setTimeout(function () {
          btn.disabled = false; btn.textContent = "Send";
          contact.reset();
          var ok = document.createElement("p");
          ok.className = "text-green-600 text-center";
          ok.setAttribute("data-anim", "fade");
          ok.textContent = "Thank you for your message! We'll get back to you soon.";
          contact.appendChild(ok);
          setTimeout(function () { ok.remove(); }, 3000);
        }, 1000);
      });
    }
    var news = document.querySelector("footer form");
    if (news) {
      var input = news.querySelector('input[type="email"]');
      var sbtn = news.querySelector('button[type="submit"]');
      if (input) input.setAttribute("aria-label", "Your email");
      if (sbtn) sbtn.setAttribute("aria-label", "Subscribe");
      news.addEventListener("submit", function (e) {
        e.preventDefault();
        if (!input.value) return;
        mailto("Newsletter subscription", "Please add " + input.value + " to the Gesher L.L.C-FZ newsletter.");
        input.value = "";
        if (!news.querySelector(".text-green-600")) {
          var ok = document.createElement("p");
          ok.className = "text-sm text-green-600";
          ok.textContent = "Thank you for subscribing!";
          news.appendChild(ok);
        }
      });
    }
  }

  function init() { initDropdown(); initMobileMenu(); initGallery(); initImageViewer(); initForms(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
