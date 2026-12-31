(function () {
  "use strict";

  var formLoadedAt = Date.now();
  var trackEvent = function (name, params) {
    if (typeof window !== "undefined" && typeof window.jgTrack === "function") {
      window.jgTrack(name, params);
    }
  };

  // 1. Dark / Light Reading Theme Toggle
  var themeBtn = document.getElementById("theme-toggle");
  var syncThemeAria = function () {
    if (!themeBtn) return;
    var isDark = document.documentElement.getAttribute("data-theme") === "dark";
    themeBtn.setAttribute("aria-pressed", String(isDark));
  };
  if (themeBtn) {
    syncThemeAria();
    themeBtn.addEventListener("click", function () {
      var root = document.documentElement;
      var current = root.getAttribute("data-theme");
      var next = current === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      syncThemeAria();
      try {
        localStorage.setItem("jg-theme", next);
      } catch (e) { }
    });
  }

  // 2. Accessible Mobile Navigation Drawer
  var navToggle = document.getElementById("site-nav-toggle");
  var siteNav = document.getElementById("site-nav");
  if (navToggle && siteNav) {
    navToggle.addEventListener("click", function () {
      var expanded = navToggle.getAttribute("aria-expanded") === "true";
      navToggle.setAttribute("aria-expanded", String(!expanded));
      siteNav.classList.toggle("is-open", !expanded);
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && siteNav.classList.contains("is-open")) {
        navToggle.setAttribute("aria-expanded", "false");
        siteNav.classList.remove("is-open");
        navToggle.focus();
      }
    });
  }

  // Shared Lightbox (used by post prose images, slide decks & testimonial proof snapshots)
  var lightboxDialog = null;
  var lightboxImg = null;
  var lightboxCap = null;
  var lightboxHint = null;
  var lightboxPrev = null;
  var lightboxNext = null;
  var lightboxDeckState = null;

  var syncLightboxDeck = function () {
    if (!lightboxDeckState) {
      if (lightboxPrev) lightboxPrev.hidden = true;
      if (lightboxNext) lightboxNext.hidden = true;
      if (lightboxHint) lightboxHint.textContent = "Click outside or press Esc to close";
      return;
    }
    var st = lightboxDeckState;
    var item = st.items[st.index];
    lightboxImg.src = item.src;
    lightboxImg.alt = item.alt;
    lightboxCap.textContent = item.alt;
    lightboxHint.textContent = (st.index + 1) + " / " + st.items.length + " · Use ←/→ keys or Esc";
    lightboxPrev.hidden = false;
    lightboxNext.hidden = false;
    lightboxPrev.disabled = st.index <= 0;
    lightboxNext.disabled = st.index >= st.items.length - 1;
    if (typeof st.onStep === "function") {
      st.onStep(st.index);
    }
  };

  var ensureLightbox = function () {
    if (lightboxDialog) return lightboxDialog;
    lightboxDialog = document.createElement("dialog");
    lightboxDialog.className = "img-lightbox";
    lightboxDialog.setAttribute("aria-label", "Expanded image view");
    lightboxDialog.innerHTML =
      '<div class="img-lightbox__bar">' +
      '<span class="img-lightbox__hint">Click outside or press Esc to close</span>' +
      '<div class="img-lightbox__actions">' +
      '<button type="button" class="img-lightbox__nav" data-lb-prev hidden>← Prev</button>' +
      '<button type="button" class="img-lightbox__nav" data-lb-next hidden>Next →</button>' +
      '<button type="button" class="img-lightbox__close">Close ×</button>' +
      '</div></div>' +
      '<div class="img-lightbox__stage"><img alt="" /><p class="img-lightbox__cap"></p></div>';
    document.body.appendChild(lightboxDialog);
    lightboxImg = lightboxDialog.querySelector(".img-lightbox__stage img");
    lightboxCap = lightboxDialog.querySelector(".img-lightbox__cap");
    lightboxHint = lightboxDialog.querySelector(".img-lightbox__hint");
    lightboxPrev = lightboxDialog.querySelector("[data-lb-prev]");
    lightboxNext = lightboxDialog.querySelector("[data-lb-next]");
    lightboxDialog.querySelector(".img-lightbox__close").addEventListener("click", function () {
      lightboxDialog.close();
    });
    lightboxPrev.addEventListener("click", function () {
      if (lightboxDeckState && lightboxDeckState.index > 0) {
        lightboxDeckState.index -= 1;
        syncLightboxDeck();
      }
    });
    lightboxNext.addEventListener("click", function () {
      if (lightboxDeckState && lightboxDeckState.index < lightboxDeckState.items.length - 1) {
        lightboxDeckState.index += 1;
        syncLightboxDeck();
      }
    });
    lightboxDialog.addEventListener("keydown", function (ev) {
      if (!lightboxDeckState) return;
      if (ev.key === "ArrowLeft" && lightboxDeckState.index > 0) {
        ev.preventDefault();
        lightboxDeckState.index -= 1;
        syncLightboxDeck();
      } else if (ev.key === "ArrowRight" && lightboxDeckState.index < lightboxDeckState.items.length - 1) {
        ev.preventDefault();
        lightboxDeckState.index += 1;
        syncLightboxDeck();
      }
    });
    lightboxDialog.addEventListener("click", function (ev) {
      if (ev.target === lightboxDialog) lightboxDialog.close();
    });
    lightboxDialog.addEventListener("close", function () {
      lightboxDeckState = null;
    });
    return lightboxDialog;
  };

  // Interactive Proof Snapshot Lightbox on testimonial grids
  var proofBtns = document.querySelectorAll("[data-proof-snapshot]");
  if (proofBtns.length && typeof HTMLDialogElement !== "undefined") {
    proofBtns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var grid = btn.closest(".testimonial-grid");
        var siblings = grid
          ? Array.prototype.slice.call(grid.querySelectorAll("[data-proof-snapshot]"))
          : [btn];
        var startIdx = Math.max(0, siblings.indexOf(btn));
        var dlg = ensureLightbox();
        lightboxDeckState = {
          items: siblings.map(function (b) {
            return {
              src: b.getAttribute("data-proof-snapshot") || "",
              alt: b.getAttribute("data-proof-caption") || "Verified LinkedIn post screenshot"
            };
          }),
          index: startIdx,
          onStep: null
        };
        syncLightboxDeck();
        if (typeof dlg.showModal === "function") {
          dlg.showModal();
        }
      });
    });
  }

  // 3. Automatic Table of Contents & Code Block Copy Buttons on Technical Posts
  var prose = document.getElementById("post-prose");
  var tocAside = document.getElementById("post-toc-aside");
  var tocList = document.getElementById("post-toc-list");

  if (prose) {

    // 3a. Progressive-enhancement B1 Interactive Slide Deck Viewer (.ed-deck)
    var decks = prose.querySelectorAll(".ed-deck");
    decks.forEach(function (deck) {
      var rawImgs = Array.prototype.slice.call(deck.querySelectorAll("img"));
      if (rawImgs.length < 2) return;
      var items = rawImgs.map(function (im, i) {
        return {
          src: im.getAttribute("src") || "",
          alt: (im.getAttribute("alt") || ("Slide " + (i + 1))).trim()
        };
      });
      var deckTitle = deck.getAttribute("data-deck-title") || "Slide Deck";
      var currentIdx = 0;

      deck.innerHTML = "";
      deck.setAttribute("tabindex", "0");
      deck.setAttribute("aria-label", deckTitle + " interactive slide viewer. Use Left and Right arrow keys to navigate slides.");

      var head = document.createElement("div");
      head.className = "ed-deck__head";
      var titleEl = document.createElement("div");
      titleEl.className = "ed-deck__title";
      titleEl.textContent = deckTitle;
      var metaEl = document.createElement("div");
      metaEl.className = "ed-deck__meta";
      var counterEl = document.createElement("span");
      counterEl.className = "ed-deck__counter";
      var gridBtn = document.createElement("button");
      gridBtn.type = "button";
      gridBtn.className = "ed-deck__btn";
      gridBtn.setAttribute("aria-expanded", "false");
      gridBtn.textContent = "All slides (" + items.length + ")";
      metaEl.appendChild(counterEl);
      metaEl.appendChild(gridBtn);
      head.appendChild(titleEl);
      head.appendChild(metaEl);

      var stage = document.createElement("div");
      stage.className = "ed-deck__stage";
      var stageImg = document.createElement("img");
      stageImg.setAttribute("data-deck-managed", "true");
      stageImg.setAttribute("role", "button");
      stageImg.setAttribute("aria-haspopup", "dialog");
      stageImg.setAttribute("tabindex", "0");
      stage.appendChild(stageImg);

      var bar = document.createElement("div");
      bar.className = "ed-deck__bar";
      var prevBtn = document.createElement("button");
      prevBtn.type = "button";
      prevBtn.className = "ed-deck__btn";
      prevBtn.textContent = "← Prev";
      var capEl = document.createElement("p");
      capEl.className = "ed-deck__cap";
      var nextBtn = document.createElement("button");
      nextBtn.type = "button";
      nextBtn.className = "ed-deck__btn";
      nextBtn.textContent = "Next →";
      bar.appendChild(prevBtn);
      bar.appendChild(capEl);
      bar.appendChild(nextBtn);

      var grid = document.createElement("div");
      grid.className = "ed-deck__grid";
      grid.hidden = true;
      var thumbBtns = [];
      items.forEach(function (it, idx) {
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "ed-deck__thumb";
        btn.setAttribute("aria-label", "Jump to " + it.alt);
        var thImg = document.createElement("img");
        thImg.src = it.src;
        thImg.alt = it.alt;
        thImg.loading = "lazy";
        thImg.setAttribute("data-deck-managed", "true");
        var thMeta = document.createElement("span");
        thMeta.className = "ed-deck__thumb-meta";
        var numSpan = document.createElement("span");
        numSpan.className = "ed-deck__thumb-num";
        numSpan.textContent = (idx < 9 ? "0" : "") + (idx + 1);
        var lblSpan = document.createElement("span");
        lblSpan.textContent = it.alt.replace(/^Slide\s+\d+\s*:\s*/i, "");
        thMeta.appendChild(numSpan);
        thMeta.appendChild(lblSpan);
        btn.appendChild(thImg);
        btn.appendChild(thMeta);
        btn.addEventListener("click", function () {
          renderSlide(idx);
          deck.scrollIntoView({ behavior: "smooth", block: "nearest" });
        });
        grid.appendChild(btn);
        thumbBtns.push(btn);
      });

      var renderSlide = function (idx) {
        currentIdx = Math.max(0, Math.min(items.length - 1, idx));
        var it = items[currentIdx];
        stageImg.src = it.src;
        stageImg.alt = it.alt;
        stageImg.setAttribute("aria-label", it.alt + " (click to open full-screen slide viewer)");
        counterEl.textContent = "Slide " + (currentIdx + 1) + " / " + items.length;
        capEl.textContent = it.alt;
        prevBtn.disabled = currentIdx === 0;
        nextBtn.disabled = currentIdx === items.length - 1;
        thumbBtns.forEach(function (b, bIdx) {
          b.classList.toggle("is-current", bIdx === currentIdx);
          if (bIdx === currentIdx) {
            b.setAttribute("aria-current", "true");
          } else {
            b.removeAttribute("aria-current");
          }
        });
      };

      var openDeckLightbox = function () {
        if (typeof HTMLDialogElement === "undefined") return;
        var dlg = ensureLightbox();
        lightboxDeckState = {
          items: items,
          index: currentIdx,
          onStep: function (newIdx) {
            renderSlide(newIdx);
          }
        };
        syncLightboxDeck();
        if (typeof dlg.showModal === "function") {
          dlg.showModal();
        }
      };

      prevBtn.addEventListener("click", function () { renderSlide(currentIdx - 1); });
      nextBtn.addEventListener("click", function () { renderSlide(currentIdx + 1); });
      gridBtn.addEventListener("click", function () {
        var opening = grid.hidden;
        grid.hidden = !opening;
        gridBtn.classList.toggle("is-active", opening);
        gridBtn.setAttribute("aria-expanded", opening ? "true" : "false");
        gridBtn.textContent = opening ? "Hide all slides" : "All slides (" + items.length + ")";
      });
      stageImg.addEventListener("click", openDeckLightbox);
      stageImg.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          openDeckLightbox();
        }
      });
      deck.addEventListener("keydown", function (ev) {
        if (ev.key === "ArrowLeft") {
          ev.preventDefault();
          renderSlide(currentIdx - 1);
        } else if (ev.key === "ArrowRight") {
          ev.preventDefault();
          renderSlide(currentIdx + 1);
        }
      });

      deck.appendChild(head);
      deck.appendChild(stage);
      deck.appendChild(bar);
      deck.appendChild(grid);
      renderSlide(0);
    });

    // Ensure prose images have non-empty alt attributes; keep hero cover eager for fast LCP
    // and enable lightweight click-to-zoom lightbox on technical screenshots & diagrams
    var proseImgs = prose.querySelectorAll("img");
    proseImgs.forEach(function (img, idx) {
      if (img.getAttribute("data-deck-managed") === "true") return;
      if (idx === 0) {
        if (!img.getAttribute("fetchpriority")) {
          img.setAttribute("fetchpriority", "high");
        }
      } else if (!img.getAttribute("loading")) {
        img.setAttribute("loading", "lazy");
      }
      if (!img.getAttribute("alt") || img.getAttribute("alt").trim() === "") {
        img.setAttribute("alt", "Technical illustration " + (idx + 1) + " from article by Jigyasa Grover");
      }
      if (typeof HTMLDialogElement !== "undefined" && !img.closest("a")) {
        img.setAttribute("data-zoomable", "true");
        img.setAttribute("role", "button");
        img.setAttribute("aria-haspopup", "dialog");
        img.setAttribute("tabindex", "0");
        img.setAttribute("aria-label", (img.getAttribute("alt") || "Image") + " (click or press Enter to enlarge)");
        var openZoom = function () {
          var dlg = ensureLightbox();
          var gal = img.closest(".wp-gallery-grid");
          if (gal) {
            var galImgs = Array.prototype.slice.call(gal.querySelectorAll("img"));
            var startIdx = Math.max(0, galImgs.indexOf(img));
            lightboxDeckState = {
              items: galImgs.map(function (gi, gIdx) {
                return {
                  src: gi.currentSrc || gi.src,
                  alt: (gi.alt || ("Image " + (gIdx + 1))).trim()
                };
              }),
              index: startIdx,
              onStep: null
            };
            syncLightboxDeck();
          } else {
            lightboxDeckState = null;
            syncLightboxDeck();
            lightboxImg.src = img.currentSrc || img.src;
            lightboxImg.alt = img.alt || "";
            lightboxCap.textContent = img.alt || "";
          }
          if (typeof dlg.showModal === "function") {
            dlg.showModal();
          }
        };
        img.addEventListener("click", openZoom);
        img.addEventListener("keydown", function (ev) {
          if (ev.key === "Enter" || ev.key === " ") {
            ev.preventDefault();
            openZoom();
          }
        });
      }
    });

    if (tocAside && tocList) {
      var headings = prose.querySelectorAll("h2, h3");
      var tocDetails = document.getElementById("post-toc-details");
      var tocCount = document.getElementById("post-toc-count");
      if (headings.length >= 2) {
        var tocLinksById = {};
        headings.forEach(function (h, index) {
          if (!h.id) {
            var slug = (h.textContent || "section")
              .toLowerCase()
              .replace(/[^a-z0-9]+/g, "-")
              .replace(/(^-|-$)/g, "");
            h.id = slug ? slug + "-" + index : "section-" + index;
          }
          var li = document.createElement("li");
          if (h.tagName.toLowerCase() === "h3") {
            li.className = "toc-item--h3";
          }
          var a = document.createElement("a");
          a.href = "#" + h.id;
          a.textContent = h.textContent;
          a.addEventListener("click", function () {
            if (tocDetails && window.matchMedia("(max-width: 960px)").matches) {
              tocDetails.removeAttribute("open");
            }
          });
          li.appendChild(a);
          tocList.appendChild(li);
          tocLinksById[h.id] = a;
        });

        if (tocCount) {
          tocCount.textContent = headings.length + " sections";
        }

        if (tocDetails) {
          var mqTablet = window.matchMedia("(max-width: 960px)");
          var syncTocDisclosure = function (matches) {
            if (matches) {
              tocDetails.removeAttribute("open");
            } else {
              tocDetails.setAttribute("open", "");
            }
          };
          syncTocDisclosure(mqTablet.matches);
          if (mqTablet.addEventListener) {
            mqTablet.addEventListener("change", function (e) {
              syncTocDisclosure(e.matches);
            });
          }
        }

        // Scroll-spy active heading highlight (handles both smooth reading and instant jumps)
        var headingArr = Array.prototype.slice.call(headings);
        var activeId = null;
        var setActiveToc = function (id) {
          if (id === activeId) return;
          if (activeId && tocLinksById[activeId]) {
            tocLinksById[activeId].classList.remove("is-active");
            tocLinksById[activeId].removeAttribute("aria-current");
          }
          activeId = id || null;
          if (!activeId) return;
          var link = tocLinksById[activeId];
          if (link) {
            link.classList.add("is-active");
            link.setAttribute("aria-current", "location");
            if (tocAside.scrollHeight > tocAside.clientHeight) {
              var linkTop = link.offsetTop;
              var linkBot = linkTop + link.offsetHeight;
              if (linkTop < tocAside.scrollTop + 24 || linkBot > tocAside.scrollTop + tocAside.clientHeight - 24) {
                tocAside.scrollTop = Math.max(0, linkTop - tocAside.clientHeight / 3);
              }
            }
          }
        };
        var rafPending = false;
        var syncActiveFromScroll = function () {
          rafPending = false;
          var current = null;
          for (var i = 0; i < headingArr.length; i++) {
            if (headingArr[i].getBoundingClientRect().top <= 135) {
              current = headingArr[i];
            } else {
              break;
            }
          }
          setActiveToc(current ? current.id : null);
        };
        window.addEventListener("scroll", function () {
          if (!rafPending) {
            rafPending = true;
            window.requestAnimationFrame(syncActiveFromScroll);
          }
        }, { passive: true });
        syncActiveFromScroll();

        tocAside.hidden = false;
      }
    }

    // Wrap wide prose tables with responsive horizontal scroll hint on mobile
    prose.querySelectorAll(":scope > table").forEach(function (tbl) {
      var wrap = document.createElement("div");
      wrap.className = "table-scroll-wrap";
      var scroller = document.createElement("div");
      scroller.className = "table-scroll-inner";
      tbl.parentNode.insertBefore(wrap, tbl);
      scroller.appendChild(tbl);
      wrap.appendChild(scroller);
      var updateOverflow = function () {
        var overflow = scroller.scrollWidth - scroller.clientWidth > 6;
        var atEnd = scroller.scrollLeft + scroller.clientWidth >= scroller.scrollWidth - 6;
        wrap.classList.toggle("is-scrollable", overflow);
        wrap.classList.toggle("is-scrolled-end", !overflow || atEnd);
      };
      scroller.addEventListener("scroll", updateOverflow, { passive: true });
      window.addEventListener("resize", updateOverflow, { passive: true });
      updateOverflow();
    });

    var codeBlocks = prose.querySelectorAll("pre");
    codeBlocks.forEach(function (pre) {
      if (pre.classList.contains("wp-block-preformatted")) return;
      if (pre.classList.contains("no-copy") || pre.closest(".no-copy")) return;
      var rawText = pre.innerText || pre.textContent || "";
      if (/[┌┐└┘├┤┬┴┼─│]/.test(rawText)) return;
      if (/^<{7}\s/m.test(rawText) && /^={7}$/m.test(rawText) && /^>{7}\s/m.test(rawText)) return;

      var wrapper = pre.parentElement;
      if (!wrapper) return;
      if (wrapper === prose || (!wrapper.classList.contains("highlight") && wrapper.tagName.toLowerCase() !== "figure")) {
        var customWrap = document.createElement("div");
        customWrap.className = "code-block-wrap";
        wrapper.insertBefore(customWrap, pre);
        customWrap.appendChild(pre);
        wrapper = customWrap;
      } else if (getComputedStyle(wrapper).position === "static") {
        wrapper.style.position = "relative";
      }

      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "copy-code-btn";
      btn.textContent = "Copy";
      btn.setAttribute("aria-label", "Copy code snippet to clipboard");
      btn.addEventListener("click", function () {
        var text = pre.innerText || pre.textContent || "";
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(function () {
            btn.textContent = "Copied";
            trackEvent("copy_code_snippet", { page_path: window.location.pathname });
            setTimeout(function () {
              btn.textContent = "Copy";
            }, 1800);
          });
        }
      });
      wrapper.appendChild(btn);
    });
  }

  // 4. Copy Article URL Button & Speaker Bio Copy Buttons
  var copyUrlBtn = document.getElementById("copy-article-url");
  if (copyUrlBtn) {
    copyUrlBtn.addEventListener("click", function () {
      var url = copyUrlBtn.getAttribute("data-url") || window.location.href;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(function () {
          copyUrlBtn.textContent = "Link Copied";
          setTimeout(function () {
            copyUrlBtn.textContent = "Copy Link";
          }, 1800);
        });
      }
    });
  }

  var copyTextFallback = function (text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.left = "-9999px";
        document.body.appendChild(ta);
        ta.select();
        try {
          document.execCommand("copy");
        } finally {
          document.body.removeChild(ta);
        }
      });
    }
    return new Promise(function (resolve) {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand("copy");
      } finally {
        document.body.removeChild(ta);
      }
      resolve();
    });
  };

  document.querySelectorAll("[data-copy-target]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var targetId = btn.getAttribute("data-copy-target");
      var el = document.getElementById(targetId);
      if (el) {
        var original = btn.getAttribute("data-copy-label") || btn.textContent;
        btn.setAttribute("data-copy-label", original);
        var payload = el.textContent || el.innerText || "";
        copyTextFallback(payload).then(function () {
          btn.textContent = "Copied to Clipboard";
          btn.classList.add("is-copied");
          trackEvent("copy_prompt", {
            target_id: targetId,
            source_path: window.location.pathname
          });
          setTimeout(function () {
            btn.textContent = original;
            btn.classList.remove("is-copied");
          }, 2000);
        });
      }
    });
  });

  // Unlisted prompt pack tabs, expand toggle & client-side .md download
  var zapRoot = document.querySelector("[data-zap-root]");
  if (zapRoot) {
    var zapTabs = Array.prototype.slice.call(zapRoot.querySelectorAll("[data-zap-tab]"));
    var zapPanels = Array.prototype.slice.call(zapRoot.querySelectorAll("[data-zap-panel]"));
    var zapToolbarCopy = zapRoot.querySelector("[data-zap-active-copy]");
    var zapExpandBtn = zapRoot.querySelector("[data-zap-expand]");
    var zapDownloadBtn = zapRoot.querySelector("[data-download-target]");

    zapTabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var key = tab.getAttribute("data-zap-tab");
        zapTabs.forEach(function (t) {
          var active = t.getAttribute("data-zap-tab") === key;
          t.classList.toggle("is-active", active);
          t.setAttribute("aria-selected", String(active));
        });
        zapPanels.forEach(function (p) {
          var show = p.getAttribute("data-zap-panel") === key;
          p.hidden = !show;
        });
        if (zapToolbarCopy) {
          zapToolbarCopy.setAttribute(
            "data-copy-target",
            key === "short" ? "zap-prompt-short" : "zap-prompt-full"
          );
        }
      });
    });

    if (zapExpandBtn) {
      zapExpandBtn.addEventListener("click", function () {
        var expanded = zapRoot.classList.toggle("is-expanded");
        zapExpandBtn.setAttribute("aria-expanded", String(expanded));
        zapExpandBtn.textContent = expanded ? "Collapse Box" : "Expand Full Text";
      });
    }

    if (zapDownloadBtn) {
      zapDownloadBtn.addEventListener("click", function () {
        var tid = zapDownloadBtn.getAttribute("data-download-target");
        var fname = zapDownloadBtn.getAttribute("data-download-filename") || "boarding-pass-reel-prompt.md";
        var el = document.getElementById(tid);
        if (!el) return;
        var blob = new Blob([el.textContent || ""], { type: "text/markdown;charset=utf-8" });
        var url = URL.createObjectURL(blob);
        var a = document.createElement("a");
        a.href = url;
        a.download = fname;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        setTimeout(function () {
          URL.revokeObjectURL(url);
        }, 1000);
        trackEvent("download_prompt", { filename: fname, source_path: window.location.pathname });
      });
    }
  }

  document.querySelectorAll("[data-copy-email]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var email = btn.getAttribute("data-copy-email") || "";
      if (email && navigator.clipboard && navigator.clipboard.writeText) {
        var original = btn.textContent;
        navigator.clipboard.writeText(email).then(function () {
          btn.textContent = "Copied: " + email;
          trackEvent("copy_contact_email", { source_path: window.location.pathname });
          setTimeout(function () {
            btn.textContent = original;
          }, 2200);
        });
      }
    });
  });

  document.querySelectorAll("[data-copy-url]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var targetUrl = btn.getAttribute("data-copy-url") || window.location.href;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        var original = btn.textContent;
        navigator.clipboard.writeText(targetUrl).then(function () {
          btn.textContent = "Copied URL";
          setTimeout(function () {
            btn.textContent = original;
          }, 1800);
        });
      }
    });
  });

  document.querySelectorAll("[data-print-page]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      trackEvent("print_media_kit_pdf", { source_path: window.location.pathname });
      window.print();
    });
  });

  // 5. Blog Topic Doors Filtering, Live Search & URL Sync
  var searchInput = document.getElementById("blog-search");
  var filterBtns = document.querySelectorAll("[data-blog-filter]");
  var postRows = document.querySelectorAll("[data-post-item]");
  var emptyState = document.getElementById("blog-empty-state");
  var blogStatus = document.getElementById("blog-results-status");
  var blogLeadSection = document.getElementById("blog-lead-section");
  var blogCoverSection = document.getElementById("blog-cover-wall-section");
  var blogLedgerSection = document.getElementById("blog-ledger-section");
  var blogPartnerSection = document.getElementById("blog-partner-section");
  var blogLedgerNote = document.getElementById("blog-ledger-note");
  var activeCategory = "all";

  function applyBlogFilter() {
    if (!postRows.length) return 0;
    var query = searchInput ? searchInput.value.trim().toLowerCase() : "";
    var isFiltered = activeCategory !== "all" || query !== "";
    var visibleCount = 0;
    var leadVisible = 0;
    var wallVisible = 0;
    var ledgerVisible = 0;

    postRows.forEach(function (row) {
      var topic = (row.getAttribute("data-topic") || "").toLowerCase();
      var cat = (row.getAttribute("data-category") || "").toLowerCase();
      var hay = (row.getAttribute("data-search") || "").toLowerCase();
      var isArchival = row.getAttribute("data-archival") === "true";
      var surface = row.getAttribute("data-post-surface") || "ledger";
      var catMatch;

      if (activeCategory === "all") {
        // Keep default All focused on the 36 primary essays unless the user types a search query
        catMatch = query ? true : !isArchival;
      } else {
        catMatch =
          topic === activeCategory ||
          cat === activeCategory ||
          (activeCategory.indexOf("-") === -1 && cat.indexOf(activeCategory) !== -1);
      }

      var queryMatch = !query || hay.indexOf(query) !== -1;
      var match = catMatch && queryMatch;

      row.hidden = !match;
      row.style.display = match ? "" : "none";
      if (match) {
        visibleCount++;
        if (surface === "lead") leadVisible++;
        else if (surface === "wall") wallVisible++;
        else ledgerVisible++;
      }
    });

    if (blogLeadSection) {
      blogLeadSection.hidden = leadVisible === 0;
    }
    if (blogCoverSection) {
      blogCoverSection.hidden = wallVisible === 0;
    }
    if (blogLedgerSection) {
      blogLedgerSection.hidden = ledgerVisible === 0;
    }
    if (blogPartnerSection) {
      blogPartnerSection.hidden = isFiltered;
    }
    if (blogLedgerNote) {
      if (activeCategory === "early-archive") {
        blogLedgerNote.textContent = ledgerVisible + " archived posts (2015–17)";
      } else if (isFiltered) {
        blogLedgerNote.textContent = ledgerVisible + (ledgerVisible === 1 ? " match" : " matches");
      } else {
        blogLedgerNote.textContent = "1-line index";
      }
    }
    if (emptyState) {
      emptyState.style.display = visibleCount === 0 ? "block" : "none";
    }
    if (blogStatus) {
      blogStatus.textContent = visibleCount + (visibleCount === 1 ? " article shown" : " articles shown");
    }
    return visibleCount;
  }

  function syncBlogUrl() {
    if (!postRows.length || !window.history || !window.history.replaceState) return;
    try {
      var params = new URLSearchParams(window.location.search);
      var q = searchInput ? searchInput.value.trim() : "";
      if (q) {
        params.set("q", q);
      } else {
        params.delete("q");
      }
      params.delete("category");
      params.delete("all");
      if (activeCategory && activeCategory !== "all") {
        params.set("topic", activeCategory);
      } else {
        params.delete("topic");
      }
      var qs = params.toString();
      var nextUrl = window.location.pathname + (qs ? "?" + qs : "") + window.location.hash;
      window.history.replaceState(null, "", nextUrl);
    } catch (e) { }
  }

  function setBlogCategory(catValue, skipUrlSync) {
    var normalized = (catValue || "all").toLowerCase().trim();
    activeCategory = normalized;
    filterBtns.forEach(function (b) {
      var isMatch = (b.getAttribute("data-blog-filter") || "all").toLowerCase() === normalized;
      b.classList.toggle("is-active", isMatch);
      b.setAttribute("aria-pressed", String(isMatch));
    });
    if (!skipUrlSync) syncBlogUrl();
    return applyBlogFilter();
  }

  if (filterBtns.length) {
    filterBtns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var clicked = (btn.getAttribute("data-blog-filter") || "all").toLowerCase();
        var nextCat = (clicked === activeCategory && clicked !== "all") ? "all" : clicked;
        setBlogCategory(nextCat);
      });
    });
  }

  if (searchInput || filterBtns.length) {
    try {
      var blogParams = new URLSearchParams(window.location.search);
      var initialQuery = blogParams.get("q");
      var initialTopic = blogParams.get("topic") || blogParams.get("category");
      if (initialQuery && searchInput) {
        searchInput.value = initialQuery;
      }
      if (initialTopic && filterBtns.length) {
        setBlogCategory(initialTopic, true);
      }
    } catch (e) { }
  }

  if (searchInput) {
    searchInput.addEventListener("input", function () {
      syncBlogUrl();
      applyBlogFilter();
    });
    var blogSearchForm = document.getElementById("blog-search-form");
    if (blogSearchForm) {
      blogSearchForm.addEventListener("submit", function (e) {
        e.preventDefault();
        syncBlogUrl();
        var count = applyBlogFilter();
        if (typeof e.respondWith === "function") {
          e.respondWith(Promise.resolve({ ok: true, visible_articles: count, query: searchInput.value }));
        }
      });
    }
  }
  applyBlogFilter();

  // 6. Contact Form Pre-Selection, Topic Placeholders, Validation & Anti-Spam Submission
  var contactForm = document.getElementById("contact-form");
  if (contactForm) {
    var topicSelect = document.getElementById("contact-topic");
    var messageInput = document.getElementById("contact-message");

    var placeholderByTopic = {
      "Speaking & Workshops": "Share event dates, location (SFO departure or virtual), audience profile, session format, and timeline…",
      "Advisory & Consulting": "Share your product/stage, architecture or roadmap questions, target timeline, and preferred advisory cadence…",
      "Corporate AI Training": "Share your engineering team size/roles, tech stack, workshop topic or custom goals, and target dates…",
      "Content & Brand Partnerships": "Share your product URL, target audience, preferred surface or bundle, launch window, and scope…",
      "Creator Events & Hardware PR": "Share VIP event details, sponsored conference travel dates, or hardware/gadget PR seeding specs & embargo timeline…",
      "Technical Collaborations": "Share the project, publication, or curriculum scope, timeline, and how you would like to collaborate…",
      "Media & Interviews": "Share your publication or show, story angle, deadline, and whether you need written commentary or live broadcast…",
      "default": "Share relevant dates, audience, technical goals, or how you would like to collaborate…"
    };

    var syncTopicScoping = function () {
      if (!topicSelect || !messageInput) return;
      var val = topicSelect.value || "";
      messageInput.setAttribute("placeholder", placeholderByTopic[val] || placeholderByTopic["default"]);
    };

    try {
      var params = new URLSearchParams(window.location.search);
      var requestedTopic = params.get("topic");
      if (requestedTopic && topicSelect) {
        for (var i = 0; i < topicSelect.options.length; i++) {
          if (topicSelect.options[i].value.toLowerCase().indexOf(requestedTopic.toLowerCase()) !== -1) {
            topicSelect.selectedIndex = i;
            break;
          }
        }
      }
    } catch (e) { }

    if (topicSelect) {
      topicSelect.addEventListener("change", syncTopicScoping);
      syncTopicScoping();
    }

    var setFieldError = function (inputId, errorId, msg) {
      var input = document.getElementById(inputId);
      var err = document.getElementById(errorId);
      if (input) input.setAttribute("aria-invalid", msg ? "true" : "false");
      if (err) err.textContent = msg || "";
    };

    contactForm.addEventListener("submit", function (e) {
      e.preventDefault();

      var statusEl = document.getElementById("contact-status");
      var submitBtn = document.getElementById("contact-submit");
      var gotcha = document.getElementById("contact-gotcha");

      var nameVal = (document.getElementById("contact-name").value || "").trim();
      var emailVal = (document.getElementById("contact-email").value || "").trim();
      var orgVal = (document.getElementById("contact-org").value || "").trim();
      var topicVal = (document.getElementById("contact-topic").value || "").trim();
      var msgVal = (document.getElementById("contact-message").value || "").trim();

      var hasError = false;
      setFieldError("contact-name", "error-name", "");
      setFieldError("contact-email", "error-email", "");
      setFieldError("contact-topic", "error-topic", "");
      setFieldError("contact-message", "error-message", "");

      if (nameVal.length < 2) {
        setFieldError("contact-name", "error-name", "Please enter your name.");
        hasError = true;
      }
      var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      if (!emailPattern.test(emailVal)) {
        setFieldError("contact-email", "error-email", "Please enter a valid email address.");
        hasError = true;
      }
      if (!topicVal) {
        setFieldError("contact-topic", "error-topic", "Please select an inquiry category.");
        hasError = true;
      }
      if (msgVal.length < 20) {
        setFieldError("contact-message", "error-message", "Please share at least 20 characters about your inquiry.");
        hasError = true;
      }

      if (hasError) {
        if (statusEl) {
          statusEl.className = "form-status is-visible is-error";
          statusEl.textContent = "Please review the highlighted fields above before sending.";
        }
        if (typeof e.respondWith === "function") {
          e.respondWith(Promise.resolve({ ok: false, error: "Validation failed. Please check required inquiry fields." }));
        }
        return;
      }

      // Anti-bot honeypot & sub-second automated spam check (exempting WebMCP agentInvoked & WebDriver)
      var isAgentOrAutomation = Boolean(e.agentInvoked) || (typeof navigator !== "undefined" && navigator.webdriver === true);
      if ((gotcha && gotcha.value) || (!isAgentOrAutomation && Date.now() - formLoadedAt < 800)) {
        if (statusEl) {
          statusEl.className = "form-status is-visible is-success";
          statusEl.textContent = "Thank you. Your inquiry has been recorded.";
        }
        contactForm.reset();
        if (typeof e.respondWith === "function") {
          e.respondWith(Promise.resolve({ ok: false, error: "Submission blocked by anti-spam check." }));
        }
        return;
      }

      var formspreeUrl = (contactForm.getAttribute("data-formspree") || "").trim();
      var web3Key = (contactForm.getAttribute("data-web3forms") || "").trim();
      var fallbackEmail = (contactForm.getAttribute("data-fallback-email") || "").trim();

      if (formspreeUrl || web3Key) {
        submitBtn.disabled = true;
        submitBtn.textContent = "Sending…";

        var endpoint = formspreeUrl || "https://api.web3forms.com/submit";
        var payload = {
          name: nameVal,
          email: emailVal,
          organization: orgVal || "Not specified",
          inquiry_type: topicVal,
          message: msgVal,
          subject: "[" + topicVal + "] Website Inquiry from " + nameVal
        };
        if (!formspreeUrl && web3Key) {
          payload.access_key = web3Key;
          payload.from_name = "jigyasa-grover.github.io";
          payload.replyto = emailVal;
        }

        var deliveryPromise = fetch(endpoint, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "Accept": "application/json"
          },
          body: JSON.stringify(payload)
        })
          .then(function (res) {
            return res.json().catch(function () { return null; }).then(function (data) {
              if (!res.ok || (data && data.success === false)) {
                throw new Error((data && data.message) || "Submission failed");
              }
              return data;
            });
          })
          .then(function () {
            var confirmText = "Thank you, " + nameVal + ". Your inquiry regarding " + topicVal + " has been received.";
            statusEl.className = "form-status is-visible is-success";
            statusEl.textContent = confirmText;
            trackEvent("generate_lead", { inquiry_category: topicVal, delivery_mode: "api", source_path: window.location.pathname });
            contactForm.reset();
            return { ok: true, message: confirmText };
          })
          .catch(function () {
            var errText = "Network delivery encountered an issue. Please email " + (fallbackEmail || "Jigyasa directly") + " or use Intro/Passionfroot/Naano above.";
            statusEl.className = "form-status is-visible is-error";
            if (fallbackEmail) {
              var fbSubj = encodeURIComponent("[" + topicVal + "] Inquiry from " + nameVal + (orgVal ? " (" + orgVal + ")" : ""));
              var fbBody = encodeURIComponent("Name: " + nameVal + "\nEmail: " + emailVal + "\nOrganization: " + (orgVal || "—") + "\nCategory: " + topicVal + "\n\n" + msgVal);
              var fbGmail = "https://mail.google.com/mail/?view=cm&fs=1&to=" + encodeURIComponent(fallbackEmail) + "&su=" + fbSubj + "&body=" + fbBody;
              statusEl.innerHTML =
                "Network delivery encountered an issue. <span class=\"btn-group mt-xs\">" +
                "<a href=\"" + fbGmail + "\" target=\"_blank\" rel=\"noopener\" class=\"btn btn--secondary btn--compact\">Send via Gmail Web ↗</a> " +
                "<a href=\"mailto:" + fallbackEmail + "?subject=" + fbSubj + "&body=" + fbBody + "\" class=\"btn btn--secondary btn--compact\">Open Mail App</a>" +
                "</span>";
            } else {
              statusEl.textContent = errText;
            }
            return { ok: false, error: errText };
          })
          .finally(function () {
            submitBtn.disabled = false;
            submitBtn.textContent = "Send Inquiry →";
          });

        if (typeof e.respondWith === "function") {
          e.respondWith(deliveryPromise);
        }
      } else if (fallbackEmail) {
        var plainDraft =
          "To: " + fallbackEmail + "\n" +
          "Subject: [" + topicVal + "] Inquiry from " + nameVal + (orgVal ? " (" + orgVal + ")" : "") + "\n\n" +
          "Name: " + nameVal + "\n" +
          "Email: " + emailVal + "\n" +
          "Organization: " + (orgVal || "—") + "\n" +
          "Category: " + topicVal + "\n\n" +
          msgVal;
        var subject = encodeURIComponent("[" + topicVal + "] Inquiry from " + nameVal + (orgVal ? " (" + orgVal + ")" : ""));
        var body = encodeURIComponent(
          "Name: " + nameVal + "\n" +
          "Email: " + emailVal + "\n" +
          "Organization: " + (orgVal || "—") + "\n" +
          "Category: " + topicVal + "\n\n" +
          msgVal
        );
        var mailtoHref = "mailto:" + fallbackEmail + "?subject=" + subject + "&body=" + body;
        var gmailHref =
          "https://mail.google.com/mail/?view=cm&fs=1&to=" +
          encodeURIComponent(fallbackEmail) +
          "&su=" +
          subject +
          "&body=" +
          body;
        statusEl.className = "form-status is-visible is-success";
        statusEl.innerHTML =
          "<strong>Inquiry ready to send.</strong> Choose how you prefer to send it to Jigyasa (" +
          fallbackEmail +
          "): <span class=\"btn-group mt-xs\">" +
          "<a href=\"" + gmailHref + "\" target=\"_blank\" rel=\"noopener\" class=\"btn btn--primary btn--compact\">Open in Gmail Web ↗</a> " +
          "<a href=\"" + mailtoHref + "\" class=\"btn btn--secondary btn--compact\">Open Mail App</a> " +
          "<button type=\"button\" id=\"copy-formatted-inquiry\" class=\"btn btn--secondary btn--compact\">Copy Message &amp; Email</button>" +
          "</span>";
        var copyDraftBtn = document.getElementById("copy-formatted-inquiry");
        if (copyDraftBtn && navigator.clipboard && navigator.clipboard.writeText) {
          copyDraftBtn.addEventListener("click", function () {
            navigator.clipboard.writeText(plainDraft).then(function () {
              copyDraftBtn.textContent = "Copied Message + " + fallbackEmail;
            });
          });
        }
        if (typeof e.respondWith === "function") {
          e.respondWith(Promise.resolve({ ok: true, mailto: mailtoHref, gmail: gmailHref }));
        }
        trackEvent("draft_inquiry_mailto", { inquiry_category: topicVal, source_path: window.location.pathname });
      }
    });
  }

  // 7. Social Pulse Platform Filter & Optional Live Behold Instagram Hydration
  document.querySelectorAll("[data-social-feed]").forEach(function (feedRoot) {
    var btns = feedRoot.querySelectorAll("[data-social-filter]");
    var grid = feedRoot.querySelector("[data-social-grid]");
    var activePlatform = "all";

    var applySocialFilter = function () {
      if (!grid) return;
      grid.querySelectorAll("[data-social-item]").forEach(function (card) {
        var plat = (card.getAttribute("data-platform") || "").toLowerCase();
        var isSponsored = card.getAttribute("data-sponsored") === "true";
        var show =
          activePlatform === "all" ||
          (activePlatform === "sponsored" && isSponsored) ||
          plat === activePlatform;
        card.style.display = show ? "" : "none";
      });
    };

    btns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        btns.forEach(function (b) {
          b.classList.remove("is-active");
          b.setAttribute("aria-pressed", "false");
        });
        btn.classList.add("is-active");
        btn.setAttribute("aria-pressed", "true");
        activePlatform = (btn.getAttribute("data-social-filter") || "all").toLowerCase();
        applySocialFilter();
        if (window.history && window.history.replaceState) {
          try {
            var sParams = new URLSearchParams(window.location.search);
            if (activePlatform && activePlatform !== "all") {
              sParams.set("social", activePlatform);
            } else {
              sParams.delete("social");
            }
            var sQs = sParams.toString();
            window.history.replaceState(null, "", window.location.pathname + (sQs ? "?" + sQs : "") + window.location.hash);
          } catch (e) { }
        }
      });
    });

    try {
      var initSocial = (new URLSearchParams(window.location.search).get("social") || "").toLowerCase();
      if (initSocial && initSocial !== "all" && btns.length) {
        var matchedSBtn = null;
        btns.forEach(function (b) {
          if ((b.getAttribute("data-social-filter") || "").toLowerCase() === initSocial) {
            matchedSBtn = b;
          }
        });
        if (matchedSBtn) {
          btns.forEach(function (b) {
            b.classList.toggle("is-active", b === matchedSBtn);
            b.setAttribute("aria-pressed", String(b === matchedSBtn));
          });
          activePlatform = initSocial;
          applySocialFilter();
        }
      }
    } catch (e) { }

    var beholdUrl = (feedRoot.getAttribute("data-behold-url") || "").trim();
    if (beholdUrl && grid && window.fetch) {
      fetch(beholdUrl, { headers: { Accept: "application/json" } })
        .then(function (res) {
          return res.ok ? res.json() : null;
        })
        .then(function (data) {
          var items = data && (Array.isArray(data) ? data : data.posts);
          if (!Array.isArray(items) || !items.length) return;
          items.slice(0, 3).forEach(function (item) {
            if (!item || !item.permalink) return;
            var imgSrc = (item.sizes && item.sizes.medium && item.sizes.medium.mediaUrl) || item.thumbnailUrl || item.mediaUrl || "";
            var caption = (item.prunedCaption || item.caption || "").trim();
            if (caption.length > 175) {
              caption = caption.slice(0, 172).trim() + "…";
            }
            var card = document.createElement("article");
            card.className = "social-card";
            card.setAttribute("data-social-item", "");
            card.setAttribute("data-platform", "instagram");

            var top = document.createElement("div");
            top.className = "social-card__top";
            var brand = document.createElement("div");
            brand.className = "social-card__brand";
            var badge = document.createElement("span");
            badge.className = "social-badge social-badge--instagram";
            badge.textContent = "IG";
            var metaWrap = document.createElement("div");
            var platEl = document.createElement("div");
            platEl.className = "social-card__platform";
            platEl.textContent = item.mediaType === "VIDEO" ? "Instagram Reel" : "Instagram";
            var handleEl = document.createElement("div");
            handleEl.className = "social-card__handle";
            handleEl.textContent = "@jigyasagroverofficial";
            metaWrap.appendChild(platEl);
            metaWrap.appendChild(handleEl);
            brand.appendChild(badge);
            brand.appendChild(metaWrap);
            var dateEl = document.createElement("span");
            dateEl.className = "social-card__date";
            dateEl.textContent = item.timestamp ? new Date(item.timestamp).toLocaleDateString("en-US", { month: "short", year: "numeric" }) : "Live";
            top.appendChild(brand);
            top.appendChild(dateEl);
            card.appendChild(top);

            if (imgSrc) {
              var mediaLink = document.createElement("a");
              mediaLink.className = "social-card__media";
              mediaLink.href = item.permalink;
              mediaLink.target = "_blank";
              mediaLink.rel = "noopener";
              var img = document.createElement("img");
              img.src = imgSrc;
              img.loading = "lazy";
              img.alt = "Instagram post by Jigyasa Grover";
              mediaLink.appendChild(img);
              card.appendChild(mediaLink);
            }

            var body = document.createElement("div");
            body.className = "social-card__body";
            var kicker = document.createElement("div");
            kicker.className = "social-card__kicker";
            kicker.textContent = item.mediaType === "VIDEO" ? "Live Reel" : "Latest Dispatch";
            var excerpt = document.createElement("p");
            excerpt.className = "social-card__excerpt";
            excerpt.textContent = caption || "Stage moments and AI engineering behind the scenes.";
            body.appendChild(kicker);
            body.appendChild(excerpt);
            card.appendChild(body);

            var footer = document.createElement("div");
            footer.className = "social-card__footer";
            var tag = document.createElement("span");
            tag.className = "mono-tag";
            tag.textContent = "Instagram";
            var cta = document.createElement("a");
            cta.className = "social-card__cta";
            cta.href = item.permalink;
            cta.target = "_blank";
            cta.rel = "noopener";
            cta.textContent = "Open on Instagram ↗";
            footer.appendChild(tag);
            footer.appendChild(cta);
            card.appendChild(footer);

            grid.insertBefore(card, grid.firstChild);
          });
          applySocialFilter();
        })
        .catch(function () { });
    }
  });

  // 8. Live GitHub Profile Stat Hydration on /projects/
  var ghRoot = document.querySelector("[data-github-profile]");
  if (ghRoot && window.fetch) {
    var ghUser = ghRoot.getAttribute("data-github-profile");
    if (ghUser) {
      fetch("https://api.github.com/users/" + encodeURIComponent(ghUser), {
        headers: { Accept: "application/vnd.github+json" }
      })
        .then(function (res) {
          return res.ok ? res.json() : null;
        })
        .then(function (data) {
          if (!data) return;
          var reposEl = ghRoot.querySelector('[data-gh-stat="repos"]');
          var followersEl = ghRoot.querySelector('[data-gh-stat="followers"]');
          if (reposEl && typeof data.public_repos === "number" && data.public_repos >= 73) {
            reposEl.textContent = data.public_repos + "+";
          }
          if (followersEl && typeof data.followers === "number" && data.followers >= 425) {
            followersEl.textContent = data.followers.toLocaleString() + "+";
          }
        })
        .catch(function () { });
    }
  }

  // 9. W3C WebMCP Client-Side Tool Registration (document.modelContext / navigator.modelContext)
  var modelContext =
    (typeof document !== "undefined" && document.modelContext) ||
    (typeof navigator !== "undefined" && navigator.modelContext);

  if (modelContext && typeof modelContext.registerTool === "function") {
    var cachedAgentContext = null;
    var loadAgentContext = function () {
      if (cachedAgentContext) return Promise.resolve(cachedAgentContext);
      return fetch("/agent-context.json", { headers: { Accept: "application/json" } })
        .then(function (res) {
          if (!res.ok) throw new Error("Unable to load /agent-context.json");
          return res.json();
        })
        .then(function (json) {
          cachedAgentContext = json;
          return json;
        });
    };

    var formatToolResult = function (data) {
      return {
        content: [
          {
            type: "text",
            text: typeof data === "string" ? data : JSON.stringify(data, null, 2)
          }
        ]
      };
    };

    var safeRegister = function (toolDef) {
      try {
        Promise.resolve(modelContext.registerTool(toolDef)).catch(function () { });
      } catch (e) { }
    };

    safeRegister({
      name: "get-speaker-and-profile-kit",
      description:
        "Retrieve Jigyasa Grover's verified speaker bios (50-word, 150-word, and full 3-paragraph), phonetic name pronunciation, education, signature talk abstracts, and high-resolution press photo URLs.",
      annotations: { readOnlyHint: true },
      inputSchema: {
        type: "object",
        properties: {
          includeTalks: {
            type: "boolean",
            description: "Include signature keynote and conference session abstracts (default true)."
          }
        }
      },
      execute: function (args) {
        var includeTalks = !args || args.includeTalks !== false;
        return loadAgentContext().then(function (ctx) {
          return formatToolResult({
            identity: ctx.identity,
            speaking: includeTalks ? ctx.speaking : undefined,
            llms_full_txt: ctx.llms_full_txt
          });
        });
      }
    });

    safeRegister({
      name: "get-collaboration-channels",
      description:
        "Retrieve Jigyasa Grover's collaboration pillars, AI Go-To-Market (GTM) & developer marketing surfaces, direct booking platforms (Intro, Passionfroot, Naano, 8x), brand partners, live corporate AI workshops, and LinkedIn Learning courses.",
      annotations: { readOnlyHint: true },
      inputSchema: {
        type: "object",
        properties: {
          pillar: {
            type: "string",
            description:
              "Optional collaboration focus filter (e.g., gtm, marketing, partnerships, advisory, speaking, training, technical, media)."
          }
        }
      },
      execute: function (args) {
        var filter = args && args.pillar ? String(args.pillar).toLowerCase().trim() : "";
        return loadAgentContext().then(function (ctx) {
          var pillars = ctx.collaboration.pillars || [];
          if (filter) {
            pillars = pillars.filter(function (p) {
              var hay = (
                (p.id || "") +
                " " +
                (p.title || "") +
                " " +
                (p.summary || "") +
                " " +
                (p.inquiry_topic || "")
              ).toLowerCase();
              return hay.indexOf(filter) !== -1;
            });
          }
          return formatToolResult({
            work_with_me_url: ctx.collaboration.work_with_me_url,
            media_kit_url: ctx.collaboration.media_kit_url,
            booking_platforms: ctx.collaboration.booking_platforms,
            creator_kit: ctx.collaboration.creator_kit,
            gtm_and_ai_marketing: ctx.collaboration.gtm_and_ai_marketing,
            partnership_surfaces: ctx.collaboration.partnership_surfaces,
            partnership_packages: ctx.collaboration.partnership_packages,
            pillars: pillars,
            brand_partners: ctx.collaboration.brand_partners,
            training_clients: ctx.collaboration.training_clients,
            live_workshops: ctx.collaboration.live_workshops,
            courses: ctx.collaboration.courses
          });
        });
      }
    });

    safeRegister({
      name: "get-gtm-and-marketing-kit",
      description:
        "Retrieve Jigyasa Grover's AI Go-To-Market (GTM) and DevTools creator kit, including 80%+ senior buyer ICP metrics, launch bundles, proof links, and booking URLs.",
      annotations: { readOnlyHint: true },
      inputSchema: {
        type: "object",
        properties: {}
      },
      execute: function () {
        return loadAgentContext().then(function (ctx) {
          return formatToolResult({
            partnerships_url: "https://jigyasa-grover.github.io/partnerships/",
            advisory_url: "https://jigyasa-grover.github.io/advisory/",
            gtm_and_ai_marketing: ctx.collaboration.gtm_and_ai_marketing,
            partnership_surfaces: ctx.collaboration.partnership_surfaces,
            partnership_packages: ctx.collaboration.partnership_packages,
            brand_partners: ctx.collaboration.brand_partners,
            booking_platforms: ctx.collaboration.booking_platforms
          });
        });
      }
    });

    safeRegister({
      name: "search-technical-articles",
      description:
        "Search Jigyasa Grover's 36 indexed technical AI, ML, Cloud TPU, and open-source articles (with full Markdown twin URLs) by keyword or topic category. When viewing /blog/, also updates the live filter across all 93 essays and archives.",
      annotations: { readOnlyHint: true },
      inputSchema: {
        type: "object",
        properties: {
          query: {
            type: "string",
            description: "Optional keyword search query (e.g., TorchTPU, ADK, Gemini, TPU, ranking, privacy, Pharo)."
          },
          category: {
            type: "string",
            description:
              "Optional topic category (e.g., all, agentic ai, compute, ranking, data-centric ai, privacy, open source)."
          },
          limit: {
            type: "number",
            description: "Maximum number of matching articles to return (default 10)."
          }
        }
      },
      execute: function (args) {
        var q = args && args.query ? String(args.query).trim() : "";
        var cat = args && args.category ? String(args.category).toLowerCase().trim() : "all";
        var limit = args && typeof args.limit === "number" && args.limit > 0 ? Math.min(args.limit, 50) : 10;

        if (postRows.length) {
          if (searchInput) searchInput.value = q;
          setBlogCategory(cat);
        }

        return loadAgentContext().then(function (ctx) {
          var qLower = q.toLowerCase();
          var matches = (ctx.articles || []).filter(function (art) {
            var artCat = (art.category || "").toLowerCase();
            var catOk = cat === "all" ? true : artCat.indexOf(cat) !== -1;
            if (!catOk) return false;
            if (!qLower) return true;
            var hay = (
              (art.title || "") +
              " " +
              (art.summary || "") +
              " " +
              (art.category || "") +
              " " +
              (art.tags || []).join(" ")
            ).toLowerCase();
            return hay.indexOf(qLower) !== -1;
          });
          return formatToolResult({
            total_matches: matches.length,
            ui_synchronized: Boolean(postRows.length),
            archive_index_url: ctx.archive_index_url,
            results: matches.slice(0, limit)
          });
        });
      }
    });

    if (document.querySelector("[data-social-feed]")) {
      safeRegister({
        name: "filter-social-feed",
        description:
          "Filter the visible social and brand-partnership feed on the current page by platform or sponsorship.",
        annotations: { readOnlyHint: true },
        inputSchema: {
          type: "object",
          properties: {
            platform: {
              type: "string",
              enum: ["all", "sponsored", "linkedin", "x", "instagram", "youtube"],
              description: "Platform or sponsorship filter to activate in the UI."
            }
          },
          required: ["platform"]
        },
        execute: function (args) {
          var target = args && args.platform ? String(args.platform).toLowerCase().trim() : "all";
          var btn = document.querySelector('[data-social-filter="' + target + '"]');
          if (btn) btn.click();
          return formatToolResult({ active_filter: target, updated: Boolean(btn) });
        }
      });
    }

    if (document.querySelector("[data-press-root]")) {
      safeRegister({
        name: "search-press-features",
        description:
          "Filter and retrieve Jigyasa Grover's press clippings, broadcast segments, and podcast interviews on /press/ by format (all, press, video, podcast), search query, or layout mode (wall, ledger).",
        annotations: { readOnlyHint: true },
        inputSchema: {
          type: "object",
          properties: {
            category: {
              type: "string",
              enum: ["all", "press", "video", "podcast"],
              description: "Optional format filter to apply."
            },
            query: {
              type: "string",
              description: "Optional outlet or topic search query (e.g., Forbes, Business Insider, Google I/O, synthetic data)."
            },
            view: {
              type: "string",
              enum: ["wall", "ledger"],
              description: "Optional display mode: 'wall' for Broadsheet Clippings or 'ledger' for Compact Index."
            }
          }
        },
        execute: function (args) {
          if (args && args.category) {
            var catBtn = document.querySelector('[data-press-filter="' + String(args.category).toLowerCase() + '"]');
            if (catBtn) catBtn.click();
          }
          if (args && typeof args.query === "string") {
            var pSearch = document.getElementById("press-search");
            if (pSearch) {
              pSearch.value = args.query;
              pSearch.dispatchEvent(new Event("input"));
            }
          }
          if (args && args.view) {
            var viewBtn = document.querySelector('[data-press-view="' + String(args.view).toLowerCase() + '"]');
            if (viewBtn) viewBtn.click();
          }
          var visibleEls = Array.prototype.slice.call(document.querySelectorAll("[data-press-item]:not([hidden])"));
          var items = visibleEls.slice(0, 15).map(function (el) {
            return {
              outlet: el.getAttribute("data-outlet") || "",
              date: el.getAttribute("data-date") || "",
              category: el.getAttribute("data-category") || "",
              title: el.getAttribute("data-title") || "",
              summary: el.getAttribute("data-summary") || "",
              url: el.getAttribute("data-url") || ""
            };
          });
          return formatToolResult({
            visible_features: visibleEls.length,
            status: (document.getElementById("press-results-status") || {}).textContent || "",
            results: items
          });
        }
      });
    }
    // Note: draft-collaboration-inquiry is exposed declaratively on <form id="contact-form" toolname="draft-collaboration-inquiry">
    // without toolautosubmit (human-in-the-loop review) to prevent duplicate tool-name InvalidStateError collisions.
  }

  // 9b. Full-Row Click Delegation on Navigable .ledger-row (preserves row actions, keyboard & selection)
  document.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.button !== 0) return;
    var target = e.target;
    if (!target || typeof target.closest !== "function") return;
    if (target.closest("a, button, input, select, textarea, summary, label")) return;
    if (window.getSelection && String(window.getSelection()).trim().length > 0) return;
    var row = target.closest(".ledger-row");
    if (!row) return;
    var primary = row.querySelector(".ledger-row__title a[href], .ledger-row__title button[data-open-clip]");
    if (!primary) return;
    if (primary.tagName.toLowerCase() === "a") {
      var href = primary.getAttribute("href") || "";
      if (!href) return;
      if (e.metaKey || e.ctrlKey) {
        window.open(primary.href, "_blank", "noopener");
        return;
      }
    }
    primary.click();
  });

  // 10. Outbound Click, Booking Conversion, Search & Article Read Telemetry
  document.addEventListener("click", function (e) {
    var target = e.target;
    if (!target || typeof target.closest !== "function") return;
    var link = target.closest("a[href]");
    if (!link) return;
    var href = link.getAttribute("href") || "";
    if (!href || href.indexOf("mailto:") === 0) {
      if (href.indexOf("mailto:") === 0) {
        trackEvent("contact_mailto_click", { source_path: window.location.pathname });
      }
      return;
    }
    if (href.indexOf("http://") !== 0 && href.indexOf("https://") !== 0) return;
    try {
      var parsed = new URL(href);
      var host = (parsed.hostname || "").toLowerCase().replace(/^www\./, "");
      if (!host || host === "jigyasa-grover.github.io") return;

      var srcPath = window.location.pathname || "/";
      if (
        host === "intro.co" ||
        host === "passionfroot.me" ||
        host === "naano.com" ||
        host === "8x.business" ||
        (host === "linkedin.com" && parsed.pathname.indexOf("/meetings/") === 0)
      ) {
        trackEvent("book_consultation_click", {
          platform: host === "linkedin.com" ? "linkedin_advice" : host,
          link_url: href,
          source_path: srcPath
        });
      } else if (
        (host === "linkedin.com" && parsed.pathname.indexOf("/learning") === 0) ||
        host.indexOf("amazon.") === 0 ||
        host === "goodreads.com" ||
        host === "udacity.com"
      ) {
        trackEvent("course_or_book_click", {
          destination: host,
          link_url: href,
          source_path: srcPath
        });
      }
      trackEvent("outbound_click", {
        outbound_domain: host,
        link_url: href,
        source_path: srcPath
      });
    } catch (err) { }
  });

  var attachSearchTelemetry = function (inputEl, surfaceName) {
    if (!inputEl) return;
    var timer = null;
    var lastLogged = "";
    inputEl.addEventListener("input", function () {
      if (timer) clearTimeout(timer);
      timer = setTimeout(function () {
        var q = (inputEl.value || "").trim();
        if (q.length >= 2 && q.toLowerCase() !== lastLogged) {
          lastLogged = q.toLowerCase();
          trackEvent("view_search_results", {
            search_term: q,
            search_surface: surfaceName
          });
        }
      }, 900);
    });
  };
  attachSearchTelemetry(searchInput, "blog");
  attachSearchTelemetry(document.getElementById("press-search"), "press");

  if (prose) {
    var seen50 = false;
    var seen90 = false;
    var checkReadDepth = function () {
      if (seen50 && seen90) return;
      var rect = prose.getBoundingClientRect();
      var total = rect.height || 1;
      var viewed = window.innerHeight - rect.top;
      var ratio = viewed / total;
      if (!seen50 && ratio >= 0.5) {
        seen50 = true;
        trackEvent("article_read_milestone", { percent_scrolled: 50, page_path: window.location.pathname });
      }
      if (!seen90 && ratio >= 0.9) {
        seen90 = true;
        trackEvent("article_read_milestone", { percent_scrolled: 90, page_path: window.location.pathname });
      }
    };
    window.addEventListener("scroll", checkReadDepth, { passive: true });
  }

})();
