/* FeelHarmonic — puslapio logika
   ------------------------------------------------------------------
   VIENINTELĖ VIETA, KURIĄ REIKIA REDAGUOTI: CONFIG blokas žemiau.
   ------------------------------------------------------------------ */

var CONFIG = {
  // El. pašto adresas, kuriuo su tavimi susisieks užsakovai.
  email: "info@feelharmonic.lt",

  // Formspree adresas. Registruokis formspree.io, sukurk formą ir
  // įklijuok gautą nuorodą (atrodo taip: https://formspree.io/f/abcdwxyz).
  // Kol čia lieka "PAKEISTI", forma atidarys el. pašto programą su
  // paruoštu laišku — puslapis veikia, tik be automatinio siuntimo.
  formEndpoint: "PAKEISTI"
};

(function () {
  "use strict";

  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Jost šrifto „ū/Ū“ brūkšnelis pasislinkęs — kaip vizitinėse:
     paliekama paprasta Jost „u“, o brūkšnelis nupiešiamas virš jos (.u-mac). */
  (function fixMacron() {
    var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        if (!/[\u016A\u016B]/.test(n.nodeValue)) return NodeFilter.FILTER_REJECT;
        var p = n.parentElement;
        if (!p || /^(SCRIPT|STYLE|TEXTAREA|TITLE)$/.test(p.tagName)) return NodeFilter.FILTER_REJECT;
        return /^"?Jost/.test(getComputedStyle(p).fontFamily) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
      }
    });
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (n) {
      var upper = getComputedStyle(n.parentElement).textTransform === "uppercase";
      // viena apgaubianti <span>: flex mygtukuose (tarpas tarp elementų) žodis nesuskyla
      var frag = document.createElement("span");
      n.nodeValue.split(/([\u016A\u016B])/).forEach(function (part) {
        if (part === "\u016A" || part === "\u016B") {
          var big = part === "\u016A" || upper;
          var span = document.createElement("span");
          span.className = "u-mac" + (big ? " up" : "");
          span.textContent = part === "\u016A" ? "U" : "u";
          frag.appendChild(span);
        } else if (part) {
          frag.appendChild(document.createTextNode(part));
        }
      });
      n.parentNode.replaceChild(frag, n);
    });
  })();

  /* ---------- metai poraštėje ---------- */
  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------- el. pašto adresas iš CONFIG ---------- */
  Array.prototype.forEach.call(document.querySelectorAll("[data-email]"), function (el) {
    el.textContent = CONFIG.email;
    if (el.tagName === "A") el.setAttribute("href", "mailto:" + CONFIG.email);
  });

  /* ---------- mobilusis meniu ---------- */
  var burger = document.getElementById("burger");
  var mobileNav = document.getElementById("mobile-nav");

  if (burger && mobileNav) {
    var closeMenu = function () {
      mobileNav.classList.remove("is-open");
      burger.setAttribute("aria-expanded", "false");
      document.body.classList.remove("no-scroll");
    };

    burger.addEventListener("click", function () {
      var open = mobileNav.classList.toggle("is-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.classList.toggle("no-scroll", open);
    });

    // meniu nuoroda: uždaryti meniu ir tik tada nuslinkti (kol meniu atidarytas,
    // puslapis užrakintas, todėl naršyklė pati ne visada nuslenka)
    Array.prototype.forEach.call(mobileNav.querySelectorAll("a"), function (a) {
      a.addEventListener("click", function (e) {
        var href = a.getAttribute("href") || "";
        var target = href.charAt(0) === "#" && document.getElementById(href.slice(1));
        closeMenu();
        if (target) {
          e.preventDefault();
          setTimeout(function () {
            target.scrollIntoView({ block: "start" });
            if (history.replaceState) history.replaceState(null, "", href);
          }, 30);
        }
      });
    });
    var menuClose = mobileNav.querySelector(".menu-close");
    if (menuClose) menuClose.addEventListener("click", function () { closeMenu(); burger.focus(); });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeMenu();
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth >= 980) closeMenu();
    });
  }

  /* ---------- kalbų sąrašas antraštėje: užsidaro spustelėjus šalia ar Escape ---------- */
  var langMenu = document.querySelector(".lang-menu");
  if (langMenu) {
    document.addEventListener("click", function (e) {
      if (langMenu.open && !langMenu.contains(e.target)) langMenu.open = false;
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && langMenu.open) {
        langMenu.open = false;
        langMenu.querySelector("summary").focus();
      }
    });
  }

  /* ---------- vaizdo įrašo aprašymas: išblunkantis, „Skaityti daugiau“ ---------- */
  Array.prototype.forEach.call(document.querySelectorAll(".clip-toggle"), function (btn) {
    var text = btn.previousElementSibling;
    if (!text || !(text.classList.contains("clip-text") || text.classList.contains("fold"))) return;
    text.classList.add("is-collapsed");
    btn.hidden = false;
    btn.addEventListener("click", function () {
      var open = text.classList.toggle("is-collapsed") === false;
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? btn.getAttribute("data-less") : btn.getAttribute("data-more");
      var box = btn.closest(".clip") || text;
      if (!open) box.scrollIntoView({ block: "nearest" });
    });
    // paspaudus ant teksto — išskleidžiama arba suskleidžiama (bet ne žymint
    // tekstą kopijavimui ir ne paspaudus nuorodą)
    text.addEventListener("click", function (e) {
      if (e.target.closest("a")) return;
      var sel = window.getSelection && String(window.getSelection());
      if (sel && !text.classList.contains("is-collapsed")) return;
      btn.click();
    });
  });

  /* ---------- „Užsakyti renginį“: kontaktų formoje parenka temą ir žinutę ---------- */
  Array.prototype.forEach.call(document.querySelectorAll("[data-book-option]"), function (a) {
    a.addEventListener("click", function () {
      var sel = document.getElementById("k");
      var msg = document.getElementById("z");
      var opt = a.getAttribute("data-book-option");
      if (sel) Array.prototype.forEach.call(sel.options, function (o) {
        if (o.text === opt) sel.value = o.value;
      });
      if (msg && !msg.value.trim()) msg.value = a.getAttribute("data-book-message") + "\n";
    });
  });

  /* ---------- ilgi sąrašai (data-show="N"): rodomi pirmi N, kiti — paspaudus ---------- */
  Array.prototype.forEach.call(document.querySelectorAll(".more-toggle"), function (btn) {
    var box = btn.previousElementSibling;
    if (!box || !box.hasAttribute("data-show")) return;
    // telefone (iki 620 px) galima rodyti mažiau: data-show-mobile
    var mq = window.matchMedia("(max-width: 620px)");
    var mark = function () {
      var n = parseInt(box.getAttribute(mq.matches && box.hasAttribute("data-show-mobile")
        ? "data-show-mobile" : "data-show"), 10) || 0;
      // data-peek: kitas po matomų elementas tik prasideda ir išblunka
      var pk = box.getAttribute("data-peek");
      var peek = pk === "all" || (pk === "mobile" && mq.matches);
      Array.prototype.forEach.call(box.children, function (el, i) {
        el.classList.toggle("is-peek", peek && i === n);
        el.classList.toggle("is-extra", i >= n + (peek ? 1 : 0));
      });
      btn.hidden = box.children.length <= n;
    };
    // paspaudus ant išblukusio elemento — išskleidžiama
    box.addEventListener("click", function (e) {
      var el = e.target.closest(".is-peek");
      if (el && box.classList.contains("is-collapsed") && el.parentNode === box) {
        e.preventDefault(); e.stopPropagation(); btn.click();
      }
    }, true);
    mark();
    if (mq.addEventListener) mq.addEventListener("change", mark);
    box.classList.add("is-collapsed");
    btn.addEventListener("click", function () {
      var open = box.classList.toggle("is-collapsed") === false;
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? btn.getAttribute("data-less") : btn.getAttribute("data-more");
      if (!open) box.scrollIntoView({ block: "start" });
    });
  });

  /* ---------- galerija: rodomos kelios nuotraukos, kitos — paspaudus ---------- */
  Array.prototype.forEach.call(document.querySelectorAll(".gal-toggle"), function (btn) {
    var gal = btn.previousElementSibling;
    if (!gal || !gal.classList.contains("gallery")) return;
    gal.classList.add("is-collapsed");
    btn.hidden = false;
    btn.addEventListener("click", function () {
      var open = gal.classList.toggle("is-collapsed") === false;
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? btn.getAttribute("data-less") : btn.getAttribute("data-more");
      if (!open) gal.scrollIntoView({ block: "start" });
    });
  });

  /* ---------- nuotraukos: paspaudus atsidaro per visą ekraną su informacija ----------
     Visos nuotraukos su data-lb. Galerijos nuotraukos vartomos rodyklėmis,
     kitos (pirmas ekranas, kortelės, „Apie“, juosta) rodomos po vieną. */
  var lbLabels = document.querySelector("[data-lb-close]");
  var L = {
    close: lbLabels ? lbLabels.dataset.lbClose : "×",
    prev: lbLabels ? lbLabels.dataset.lbPrev : "‹",
    next: lbLabels ? lbLabels.dataset.lbNext : "›"
  };
  var figOf = function (im) { return im.closest("figure, .portrait, .about-photo") || im.parentNode; };
  var all = Array.prototype.filter.call(document.querySelectorAll("img[data-lb]"), function (im) {
    // galerijos nuotraukos įtraukiamos ir tada, kai galerija suskleista
    return figOf(im).offsetParent !== null || im.closest(".gallery") || im.closest("#archyvas");
  });
  if (all.length) {
    var lb = null, set = [], cur = 0, lastFocus = null;
    var titleOf = function (im) {
      if (!im.isConnected) return im.alt; // renginio papildoma nuotrauka
      var cap = figOf(im).querySelector("figcaption");
      if (cap && figOf(im).classList.contains("shot")) return cap.textContent.trim();
      if (cap && figOf(im).classList.contains("svc-banner")) return cap.textContent.trim();
      return im.alt;
    };
    var render = function () {
      var im = set[cur], big = lb.querySelector("img");
      big.src = im.currentSrc || im.src;
      big.alt = im.alt;
      var meta = im.getAttribute("data-lb-meta") || "";
      var count = set.length > 1 ? (cur + 1) + " / " + set.length : "";
      var cap = lb.querySelector("figcaption");
      cap.textContent = titleOf(im);
      if (meta) { var m = document.createElement("span"); m.className = "lb-meta"; m.textContent = meta; cap.appendChild(m); }
      if (count) { var s = document.createElement("small"); s.textContent = count; cap.appendChild(s); }
      lb.classList.toggle("is-single", set.length < 2);
      fit();
    };
    // nuotrauka mažinama tiek, kad visas aprašymas tilptų ekrane
    var fit = function () {
      if (!lb) return;
      var big = lb.querySelector("img"), cap = lb.querySelector("figcaption");
      var pad = window.innerWidth <= 620 ? 160 : 120;
      big.style.maxHeight = Math.max(160, window.innerHeight - cap.offsetHeight - pad) + "px";
    };
    window.addEventListener("resize", fit);
    var close = function () {
      if (!lb) return;
      lb.classList.remove("is-open");
      document.body.classList.remove("no-scroll");
      var el = lb; lb = null;
      setTimeout(function () { el.remove(); }, 250);
      if (lastFocus) lastFocus.focus();
    };
    var go = function (d) { if (set.length < 2) return; cur = (cur + d + set.length) % set.length; render(); };
    var open = function (im) {
      var g = im.closest(".gallery");
      if (im.dataset.lbSet && !g) {
        // renginys su daugiau nuotrauku: kraunamos tik atsidarius perziura
        var metas = (im.dataset.lbSetMeta || "").split("|");
        var start = +im.dataset.lbStart || 0;
        set = im.dataset.lbSet.split("|").map(function (u, k) {
          // paspaustos nuotraukos aprašas tinka tik jai; kitoms rodoma tik jų informacija
          var x = new Image(); x.src = u; x.alt = k === start ? im.alt : "";
          x.setAttribute("data-lb-meta", metas[k] || im.getAttribute("data-lb-meta") || "");
          x.addEventListener("load", function () { if (lb && set[cur] === x) render(); });
          return x;
        });
        cur = +im.dataset.lbStart || 0; lastFocus = document.activeElement;
      } else {
        set = g ? all.filter(function (x) {
          return x.closest(".gallery") === g && x.complete && x.naturalWidth > 0 && x.isConnected;
        }) : [im];
        cur = set.indexOf(im); lastFocus = document.activeElement;
      }
      lb = document.createElement("div");
      lb.className = "lightbox";
      lb.setAttribute("role", "dialog");
      lb.setAttribute("aria-modal", "true");
      lb.innerHTML = '<figure><img alt=""><figcaption></figcaption></figure>' +
        '<button class="lb-close" type="button" aria-label="' + L.close + '">&times;</button>' +
        '<button class="lb-prev" type="button" aria-label="' + L.prev + '">&#8249;</button>' +
        '<button class="lb-next" type="button" aria-label="' + L.next + '">&#8250;</button>';
      document.body.appendChild(lb);
      document.body.classList.add("no-scroll");
      render();
      requestAnimationFrame(function () { lb.classList.add("is-open"); });
      lb.querySelector(".lb-close").focus();
      lb.addEventListener("click", function (e) {
        if (e.target.closest(".lb-close")) close();
        else if (e.target.closest(".lb-prev")) go(-1);
        else if (e.target.closest(".lb-next")) go(1);
        else if (!e.target.closest("img")) close();
      });
    };
    all.forEach(function (im) {
      var f = figOf(im);
      // tik įsikėlusios nuotraukos (be nuotraukos lieka ženklas — jo nedidiname)
      var ready = function () { return im.complete && im.naturalWidth > 0 && im.isConnected; };
      var mark = function () { if (ready()) f.classList.add("lb-zoom"); };
      mark(); im.addEventListener("load", mark);
      f.setAttribute("tabindex", "0");
      f.setAttribute("aria-label", im.alt);
      f.addEventListener("click", function () { if (ready()) open(im); });
      f.addEventListener("keydown", function (e) {
        if ((e.key === "Enter" || e.key === " ") && ready()) { e.preventDefault(); open(im); }
      });
    });
    // renginio kortelės mygtukas „Daugiau nuotraukų“ atveria tą pačią peržiūrą
    Array.prototype.forEach.call(document.querySelectorAll("[data-lb-open]"), function (b) {
      b.addEventListener("click", function () {
        var im = b.closest(".card").querySelector("img[data-lb-set]");
        if (im) open(im);
      });
    });
    document.addEventListener("keydown", function (e) {
      if (!lb) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowLeft") go(-1);
      else if (e.key === "ArrowRight") go(1);
    });
    // braukimas telefone
    var sx = null;
    document.addEventListener("touchstart", function (e) { if (lb) sx = e.touches[0].clientX; }, { passive: true });
    document.addEventListener("touchend", function (e) {
      if (!lb || sx === null) return;
      var dx = e.changedTouches[0].clientX - sx; sx = null;
      if (Math.abs(dx) > 50) go(dx < 0 ? 1 : -1);
    });
  }

  /* ---------- navigacijos būsena slenkant ---------- */
  var nav = document.getElementById("nav");
  if (nav) {
    var onScroll = function () {
      nav.classList.toggle("is-stuck", window.scrollY > 12);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- aktyvi nuoroda meniu ---------- */
  var navLinks = Array.prototype.slice.call(document.querySelectorAll("nav.main a[href^='#']"));
  if (navLinks.length && "IntersectionObserver" in window) {
    var sections = navLinks
      .map(function (a) { return document.querySelector(a.getAttribute("href")); })
      .filter(Boolean);

    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        navLinks.forEach(function (a) {
          a.classList.toggle("is-active", a.getAttribute("href") === "#" + entry.target.id);
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });

    sections.forEach(function (s) { spy.observe(s); });
  }

  /* ---------- turinio pasirodymas slenkant ---------- */
  var revealables = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) {
    Array.prototype.forEach.call(revealables, function (el) { el.classList.add("is-in"); });
  } else {
    var io = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-in");
        obs.unobserve(entry.target);
      });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.06 });

    Array.prototype.forEach.call(revealables, function (el) { io.observe(el); });
  }

  /* ---------- trūkstamos nuotraukos ----------
     Nesant failo, vietoj tuščio rėmelio rodoma tamsi plokštuma su
     bangos ženklu. Jei nėra nė vienos galerijos nuotraukos, visa
     galerijos skiltis paslepiama — taip puslapis atrodo baigtas. */

  function tidyPhotos() {
    var gallery = document.querySelector(".gallery");
    if (gallery && !gallery.querySelector("img")) {
      var section = document.getElementById("galerija");
      if (section) section.hidden = true;
      Array.prototype.forEach.call(
        document.querySelectorAll("a[href='#galerija']"),
        function (a) { a.hidden = true; }
      );
    }

    /* Ieškoma tik „Apie“ bloko viduje: .about-photo klasę naudoja ir studijos
       skiltis, o ji puslapyje yra anksčiau, tad document.querySelector rastų ją. */
    var about = document.querySelector(".about");
    var aboutPhoto = about && about.querySelector(".about-photo");
    if (about && aboutPhoto && !aboutPhoto.querySelector("img")) {
      about.classList.add("no-photo");
    }
  }

  var pending = document.querySelectorAll("img[data-optional]").length;

  Array.prototype.forEach.call(document.querySelectorAll("img[data-optional]"), function (img) {
    var settle = function (failed) {
      if (failed) {
        var holder = img.closest("[data-photo]");
        if (holder) holder.classList.add("is-empty");
        img.remove();
      }
      pending -= 1;
      if (pending <= 0) tidyPhotos();
    };

    if (img.complete) {
      settle(img.naturalWidth === 0);
      return;
    }
    img.addEventListener("error", function () { settle(true); });
    img.addEventListener("load", function () { settle(false); });
  });

  // atsarginis variantas, jei kuri nors nuotrauka niekada neatsako
  setTimeout(tidyPhotos, 2500);

  /* ---------- užklausos forma ---------- */
  var form = document.getElementById("uzklausa");
  if (!form) return;

  var msg = document.getElementById("form-msg");
  var btn = form.querySelector("button[type=submit]");

  /* Formos tekstai ateina iš paties puslapio (data-* atributai), todėl
     lietuviškas, angliškas ir itališkas puslapiai naudoja tą patį failą.
     Tekstus keisti turinys/<kalba>.json bloke "js", po to paleisti build.py. */
  function t(key) {
    return form.getAttribute("data-" + key) || "";
  }

  function say(text, state) {
    if (!msg) return;
    msg.textContent = text;
    msg.setAttribute("data-state", state || "");
  }

  function mailtoFallback(data) {
    var body = [
      t("mail-name") + ": " + (data.get("vardas") || ""),
      t("mail-org") + ": " + (data.get("istaiga") || ""),
      t("mail-email") + ": " + (data.get("pastas") || ""),
      t("mail-phone") + ": " + (data.get("telefonas") || ""),
      t("mail-type") + ": " + (data.get("tipas") || ""),
      t("mail-date") + ": " + (data.get("data") || ""),
      "",
      data.get("zinute") || ""
    ].join("\n");

    var subject = t("mail-subject") + " " + (data.get("tipas") || t("mail-fallback"));

    window.location.href =
      "mailto:" + CONFIG.email +
      "?subject=" + encodeURIComponent(subject) +
      "&body=" + encodeURIComponent(body);

    say(t("msg-mailto") + " " + CONFIG.email, "");
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();

    var honeypot = form.querySelector("[name=_gotcha]");
    if (honeypot && honeypot.value) return;

    if (!form.checkValidity()) {
      say(t("msg-invalid"), "err");
      form.reportValidity();
      return;
    }

    var data = new FormData(form);

    if (CONFIG.formEndpoint.indexOf("formspree.io") === -1) {
      mailtoFallback(data);
      return;
    }

    btn.disabled = true;
    say(t("msg-sending"), "");

    fetch(CONFIG.formEndpoint, {
      method: "POST",
      body: data,
      headers: { Accept: "application/json" }
    })
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        form.reset();
        say(t("msg-ok"), "ok");
      })
      .catch(function () {
        say(t("msg-fail") + " " + CONFIG.email, "err");
      })
      .then(function () {
        btn.disabled = false;
      });
  });
})();


/* ---------- Slapukų sutikimas ir Meta Pixel ----------
   Veikia tik jei build.py įrašė window.FH_PIXEL (META_PIXEL ne tuščias).
   Pixel kraunamas TIK paspaudus „Sutinku“; pasirinkimas saugomas naršyklėje. */
(function () {
  "use strict";
  var id = window.FH_PIXEL, box = document.getElementById("consent");
  if (!id || !box) return;
  var KEY = "fh-consent";
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  var loaded = false;
  function loadPixel() {
    if (loaded) return; loaded = true;
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
    n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
    document,"script","https://connect.facebook.net/en_US/fbevents.js");
    window.fbq("init", id);
    window.fbq("track", "PageView");
  }
  if (get() === "yes") loadPixel();
  else if (get() !== "no") box.hidden = false;
  Array.prototype.forEach.call(box.querySelectorAll("[data-consent]"), function (b) {
    b.addEventListener("click", function () {
      var v = b.getAttribute("data-consent");
      set(v); box.hidden = true;
      if (v === "yes") loadPixel();
      else if (loaded) location.reload(); // atšaukus sutikimą — perkrauti be Pixel
    });
  });
  var open = document.querySelector("[data-consent-open]");
  if (open) open.addEventListener("click", function () { box.hidden = false; });
  // „Įsigyti bilietą“ paspaudimas → InitiateCheckout
  Array.prototype.forEach.call(document.querySelectorAll(".ev-buy"), function (a) {
    a.addEventListener("click", function () {
      if (loaded && window.fbq) window.fbq("track", "InitiateCheckout", {content_name: a.closest("article") ? (a.closest("article").querySelector("h3") || {}).textContent : ""});
    });
  });
})();
