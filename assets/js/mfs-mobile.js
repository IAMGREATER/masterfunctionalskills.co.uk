/**
 * MASTER FUNCTIONAL SKILLS (UK) — MINIMAL MOBILE & TABLET NAVIGATION ENGINE
 * Controls off-canvas slide-out drawer, touch ergonomics, mobile dyslexia tinting,
 * PWA installation prompt, and smooth mobile scroll helpers.
 * Auto-initializes on all mobile & tablet viewports (< 1025px / touch).
 */
(function() {
  'use strict';

  // Compute Root Path dynamically so drawer links resolve cleanly from subdirectories
  var ROOT_PATH = (function() {
    var p = window.location.pathname;
    if (p.includes('/digital-skills/entry-3/') || p.includes('/digital-skills/level-1/') || p.includes('/digital-skills/basics/')) {
      return '../../';
    }
    if (p.includes('/worksheets/') || p.includes('/topics/') || p.includes('/digital-skills/')) {
      return '../';
    }
    return '';
  })();

  function getDrawerHtml(root) {
    return `
    <div id="mfsDrawerBackdrop" class="mfs-drawer-backdrop"></div>
    <aside id="mfsMobileDrawer" class="mfs-mobile-drawer" aria-label="Mobile Navigation Drawer">
      <!-- Drawer Header with Safe-Area Padding -->
      <div class="mfs-drawer-header">
        <a href="${root}index.html" class="mfs-drawer-brand">
          <div class="mfs-brand-icon" style="width:28px; height:28px; font-size:0.85rem;"><i class="fa-solid fa-graduation-cap"></i></div>
          <span>MFS Navigation</span>
        </a>
        <button type="button" class="mfs-drawer-close" id="mfsDrawerCloseBtn" aria-label="Close menu">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- PWA Install Prompt Card (Visible when installable) -->
      <div id="mfsDrawerInstallBox" class="mfs-drawer-install-box" style="display:none;">
        <button type="button" class="btn-drawer-install" onclick="window.__mfsTriggerInstall && window.__mfsTriggerInstall()">
          <i class="fa-solid fa-mobile-screen-button"></i>
          <span>Install MFS App on Phone</span>
        </button>
      </div>

      <!-- Dyslexia & Accessibility Quick Switcher -->
      <div class="mfs-drawer-dyslexia">
        <div class="mfs-drawer-dyslexia-head">
          <span><i class="fa-solid fa-glasses"></i> Dyslexia Reading Tint</span>
          <span id="mfsDrawerTintCurrent" style="font-weight:700; color:#0284c7;">Cream</span>
        </div>
        <div class="mfs-drawer-tints-grid">
          <button type="button" class="mfs-drawer-tint-chip" data-tint="cream">
            <span class="chip-dot" style="background:#faf4e6;"></span>
            <span>Cream</span>
          </button>
          <button type="button" class="mfs-drawer-tint-chip" data-tint="peach">
            <span class="chip-dot" style="background:#ffe8d6;"></span>
            <span>Peach</span>
          </button>
          <button type="button" class="mfs-drawer-tint-chip" data-tint="cool">
            <span class="chip-dot" style="background:#e3f0f9;"></span>
            <span>Cool</span>
          </button>
          <button type="button" class="mfs-drawer-tint-chip" data-tint="sage">
            <span class="chip-dot" style="background:#e3eee5;"></span>
            <span>Sage</span>
          </button>
          <button type="button" class="mfs-drawer-tint-chip" data-tint="none">
            <span class="chip-dot" style="background:#ffffff; border-style:dashed;"></span>
            <span>White</span>
          </button>
        </div>
        <button type="button" class="mfs-drawer-dyslexia-toggle-btn" id="mfsDrawerDyslexiaToggle">
          <i class="fa-solid fa-universal-access"></i> High-Readability Mode
        </button>
        <button type="button" class="mfs-drawer-dyslexia-toggle-btn" id="mfsDrawerFocusToggle" style="margin-top:6px;">
          <i class="fa-solid fa-bullseye"></i> Focus Mode
        </button>
      </div>

      <!-- Navigation Links -->
      <nav class="mfs-drawer-nav">
        <!-- Subjects Collapsible -->
        <div class="mfs-drawer-item" id="drawerItemSubjects">
          <div class="mfs-drawer-link" onclick="window.__mfsToggleSublist('drawerItemSubjects')">
            <div class="mfs-drawer-link-left">
              <i class="fa-solid fa-book-open" style="color:#1d4ed8;"></i>
              <span style="color:#1d4ed8; font-weight:700;">Subjects &amp; Levels</span>
            </div>
            <i class="fa-solid fa-chevron-down mfs-drawer-chevron"></i>
          </div>
          <div class="mfs-drawer-sublist">
            <a href="${root}entry-level-3-maths.html" class="mfs-drawer-sublink"><i class="fa-solid fa-calculator" style="margin-right:6px; color:#0284c7;"></i> Maths Entry 3</a>
            <a href="${root}functional-skills-maths-level-1.html" class="mfs-drawer-sublink"><i class="fa-solid fa-calculator" style="margin-right:6px; color:#0284c7;"></i> Maths Level 1</a>
            <a href="${root}functional-skills-maths-level-2.html" class="mfs-drawer-sublink"><i class="fa-solid fa-calculator" style="margin-right:6px; color:#0284c7;"></i> Maths Level 2</a>
            <a href="${root}entry-level-3-english.html" class="mfs-drawer-sublink"><i class="fa-solid fa-pen-nib" style="margin-right:6px; color:#7c3aed;"></i> English Entry 3</a>
            <a href="${root}functional-skills-english-level-1.html" class="mfs-drawer-sublink"><i class="fa-solid fa-pen-nib" style="margin-right:6px; color:#7c3aed;"></i> English Level 1</a>
            <a href="${root}functional-skills-english-level-2.html" class="mfs-drawer-sublink"><i class="fa-solid fa-pen-nib" style="margin-right:6px; color:#7c3aed;"></i> English Level 2</a>
            <a href="${root}digital-skills-basics.html" class="mfs-drawer-sublink"><i class="fa-solid fa-compass" style="margin-right:6px; color:#0891b2;"></i> Digital Skills Basics</a>
            <a href="${root}digital-functional-skills-entry-3.html" class="mfs-drawer-sublink"><i class="fa-solid fa-laptop-code" style="margin-right:6px; color:#0891b2;"></i> Digital Skills Entry 3</a>
            <a href="${root}digital-functional-skills-level-1.html" class="mfs-drawer-sublink"><i class="fa-solid fa-laptop-code" style="margin-right:6px; color:#0891b2;"></i> Digital Skills Level 1</a>
            <a href="${root}digital-functional-skills.html" class="mfs-drawer-sublink"><i class="fa-solid fa-laptop-code" style="margin-right:6px; color:#0891b2;"></i> Digital Skills Hub (E3 &amp; L1)</a>
            <a href="${root}revise.html" class="mfs-drawer-sublink" style="font-weight:700; color:#0284c7;">View All Subjects &rarr;</a>
          </div>
        </div>

        <!-- Past Papers -->
        <div class="mfs-drawer-item">
          <a href="${root}functional-skills-past-papers.html" class="mfs-drawer-link">
            <div class="mfs-drawer-link-left">
              <i class="fa-solid fa-file-lines" style="color:#047857;"></i>
              <span style="color:#047857; font-weight:700;">Past Papers &amp; Models</span>
            </div>
            <i class="fa-solid fa-arrow-right" style="font-size:0.75rem; color:#94a3b8;"></i>
          </a>
        </div>

        <!-- Worksheets -->
        <div class="mfs-drawer-item">
          <a href="${root}worksheets.html" class="mfs-drawer-link">
            <div class="mfs-drawer-link-left">
              <i class="fa-solid fa-pen-to-square" style="color:#b45309;"></i>
              <span style="color:#b45309; font-weight:700;">Worksheets Directory</span>
            </div>
            <i class="fa-solid fa-arrow-right" style="font-size:0.75rem; color:#94a3b8;"></i>
          </a>
        </div>

        <!-- Revision Cards -->
        <div class="mfs-drawer-item">
          <a href="${root}revision-cards.html" class="mfs-drawer-link">
            <div class="mfs-drawer-link-left">
              <i class="fa-solid fa-clone" style="color:#d97706;"></i>
              <span style="color:#b45309; font-weight:700;">Revision Cards</span>
            </div>
            <i class="fa-solid fa-arrow-right" style="font-size:0.75rem; color:#94a3b8;"></i>
          </a>
        </div>

        <!-- Free Tools Collapsible -->
        <div class="mfs-drawer-item" id="drawerItemTools">
          <div class="mfs-drawer-link" onclick="window.__mfsToggleSublist('drawerItemTools')">
            <div class="mfs-drawer-link-left">
              <i class="fa-solid fa-layer-group" style="color:#6d28d9;"></i>
              <span style="color:#6d28d9; font-weight:700;">Free Tools &amp; Simulators</span>
            </div>
            <i class="fa-solid fa-chevron-down mfs-drawer-chevron"></i>
          </div>
          <div class="mfs-drawer-sublist">
            <a href="${root}online-mock-simulator.html" class="mfs-drawer-sublink" style="font-weight:700; color:#0284c7;"><i class="fa-solid fa-laptop-code" style="margin-right:6px;"></i> Online Mock Exam Simulator</a>
            <a href="${root}digital-functional-skills-mock-exam.html" class="mfs-drawer-sublink"><i class="fa-solid fa-desktop" style="margin-right:6px; color:#0891b2;"></i> Digital Skills Mock Player</a>
            <a href="${root}pass-mark-calculator.html" class="mfs-drawer-sublink">Pass Mark Calculator</a>
            <a href="${root}diagnostic-test.html" class="mfs-drawer-sublink">Diagnostic Skill Checker</a>
            <a href="${root}functional-skills-nets.html" class="mfs-drawer-sublink">3D Net Folding Tool</a>
            <a href="${root}video-solution.html" class="mfs-drawer-sublink">Video Walkthrough Station</a>
            <a href="${root}tools.html" class="mfs-drawer-sublink" style="font-weight:700; color:#0284c7;">All Tools &rarr;</a>
          </div>
        </div>

        <!-- Online Courses -->
        <div class="mfs-drawer-item">
          <a href="${root}courses.html" class="mfs-drawer-link">
            <div class="mfs-drawer-link-left">
              <i class="fa-solid fa-graduation-cap"></i>
              <span>Online Courses</span>
            </div>
            <i class="fa-solid fa-arrow-right" style="font-size:0.75rem; color:#94a3b8;"></i>
          </a>
        </div>

        <!-- Shop -->
        <div class="mfs-drawer-item">
          <a href="${root}shop.html" class="mfs-drawer-link">
            <div class="mfs-drawer-link-left">
              <i class="fa-solid fa-basket-shopping" style="color:#d97706;"></i>
              <span>Revision Books Shop</span>
            </div>
            <i class="fa-solid fa-arrow-right" style="font-size:0.75rem; color:#94a3b8;"></i>
          </a>
        </div>

        <!-- Contact Us -->
        <div class="mfs-drawer-item">
          <a href="${root}contact-us.html" class="mfs-drawer-link">
            <div class="mfs-drawer-link-left">
              <i class="fa-solid fa-envelope"></i>
              <span>Contact &amp; Support</span>
            </div>
            <i class="fa-solid fa-arrow-right" style="font-size:0.75rem; color:#94a3b8;"></i>
          </a>
        </div>
      </nav>

      <!-- Drawer Footer CTA with Safe-Area Padding -->
      <div class="mfs-drawer-footer">
        <a href="${root}exams.html" class="btn-drawer-exam">
          <i class="fa-solid fa-calendar-check"></i> Book Official Exam (From £149)
        </a>
      </div>
    </aside>
    <!-- Floating Back to Top Pill -->
    <button type="button" id="mfsScrollTopBtn" class="mfs-scroll-top-btn" aria-label="Scroll back to top" title="Back to top">
      <i class="fa-solid fa-arrow-up"></i>
    </button>
    `;
  }

  function initMobileNav() {
    // 1. Ensure Drawer markup exists in DOM
    if (!document.getElementById('mfsMobileDrawer')) {
      var wrapper = document.createElement('div');
      wrapper.innerHTML = getDrawerHtml(ROOT_PATH).trim();
      while (wrapper.firstChild) {
        document.body.appendChild(wrapper.firstChild);
      }
    }

    // 2. Ensure Mobile Controls exist in .mfs-navbar-inner
    var navInner = document.querySelector('.mfs-navbar-inner');
    if (navInner && !document.getElementById('mfsMobileControls')) {
      var controls = document.createElement('div');
      controls.id = 'mfsMobileControls';
      controls.className = 'mfs-mobile-controls';
      controls.innerHTML = `
        <button type="button" class="btn-mobile-tint-toggle" id="mfsMobileTintBtn" title="Change Reading Tint" aria-label="Reading Tint">
          <i class="fa-solid fa-glasses"></i>
          <span class="mobile-tint-swatch" id="mfsMobileTintSwatch"></span>
        </button>
        <button type="button" class="mfs-menu-pill" id="mfsMobileToggleBtn" title="Open Navigation Menu" aria-label="Toggle Menu">
          <i class="fa-solid fa-bars"></i>
          <span>Menu</span>
        </button>
      `;
      navInner.appendChild(controls);
    }

    var drawer = document.getElementById('mfsMobileDrawer');
    var backdrop = document.getElementById('mfsDrawerBackdrop');
    var toggleBtn = document.getElementById('mfsMobileToggleBtn');
    var closeBtn = document.getElementById('mfsDrawerCloseBtn');
    var tintBtn = document.getElementById('mfsMobileTintBtn');
    var scrollTopBtn = document.getElementById('mfsScrollTopBtn');

    function openDrawer() {
      if (!drawer || !backdrop) return;
      drawer.classList.add('active');
      backdrop.classList.add('active');
      document.body.style.overflow = 'hidden';
      syncTintUI();
      // Check install prompt state
      if (window.__mfsInstallPrompt) {
        var installContainer = document.getElementById('mfsDrawerInstallBox');
        if (installContainer) installContainer.style.display = 'block';
      }
    }

    function closeDrawer() {
      if (!drawer || !backdrop) return;
      drawer.classList.remove('active');
      backdrop.classList.remove('active');
      document.body.style.overflow = '';
    }

    if (toggleBtn) {
      toggleBtn.addEventListener('click', function(e) {
        e.preventDefault();
        openDrawer();
      });
    }

    if (closeBtn) {
      closeBtn.addEventListener('click', function(e) {
        e.preventDefault();
        closeDrawer();
      });
    }

    if (backdrop) {
      backdrop.addEventListener('click', function(e) {
        e.preventDefault();
        closeDrawer();
      });
    }

    // Quick Tint button in mobile header opens drawer to tint section
    if (tintBtn) {
      tintBtn.addEventListener('click', function(e) {
        e.preventDefault();
        openDrawer();
      });
    }

    // Auto-close drawer when any link is clicked
    if (drawer) {
      var drawerLinks = drawer.querySelectorAll('.mfs-drawer-nav a, .mfs-drawer-footer a');
      for (var i = 0; i < drawerLinks.length; i++) {
        drawerLinks[i].addEventListener('click', function() {
          closeDrawer();
        });
      }
    }

    // Escape key closes drawer
    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape' || e.key === 'Esc') {
        closeDrawer();
      }
    });

    // Touch swipe right to dismiss drawer
    var touchStartX = 0;
    var touchStartY = 0;
    if (drawer) {
      drawer.addEventListener('touchstart', function(e) {
        touchStartX = e.changedTouches[0].screenX;
        touchStartY = e.changedTouches[0].screenY;
      }, { passive: true });

      drawer.addEventListener('touchend', function(e) {
        var diffX = e.changedTouches[0].screenX - touchStartX;
        var diffY = Math.abs(e.changedTouches[0].screenY - touchStartY);
        if (diffX > 60 && diffY < 50) {
          closeDrawer();
        }
      }, { passive: true });
    }

    // Sublist toggle helper
    window.__mfsToggleSublist = function(itemId) {
      var item = document.getElementById(itemId);
      if (item) {
        item.classList.toggle('open');
      }
    };

    // Tint Buttons inside drawer
    var tintChips = document.querySelectorAll('.mfs-drawer-tint-chip');
    tintChips.forEach(function(chip) {
      chip.addEventListener('click', function() {
        var tintKey = chip.getAttribute('data-tint');
        if (window.setSiteTint) {
          window.setSiteTint(tintKey);
        } else {
          document.documentElement.setAttribute('data-tint', tintKey);
          localStorage.setItem('mfs_tint', tintKey);
        }
        syncTintUI();
      });
    });

    // Dyslexia & Focus mode toggles inside drawer
    var dysToggle = document.getElementById('mfsDrawerDyslexiaToggle');
    if (dysToggle) {
      dysToggle.addEventListener('click', function() {
        if (window.toggleDyslexiaMode) {
          window.toggleDyslexiaMode();
        } else {
          document.body.classList.toggle('dyslexia-mode');
        }
        syncTintUI();
      });
    }
    var focusToggle = document.getElementById('mfsDrawerFocusToggle');
    if (focusToggle) {
      focusToggle.addEventListener('click', function() {
        if (window.toggleFocusMode) {
          window.toggleFocusMode();
        } else {
          var nextFocus = !document.body.classList.contains('focus-mode');
          document.body.classList.toggle('focus-mode', nextFocus);
          if (nextFocus) document.documentElement.setAttribute('data-focus', 'true');
          else document.documentElement.removeAttribute('data-focus');
          try { localStorage.setItem('mfs_focus_mode', nextFocus ? 'true' : 'false'); } catch (e) {}
        }
        syncTintUI();
      });
    }

    function syncTintUI() {
      var curTint = document.documentElement.getAttribute('data-tint') || localStorage.getItem('mfs_tint') || 'cream';
      var tintNameElem = document.getElementById('mfsDrawerTintCurrent');
      var names = { cream: 'Cream', peach: 'Peach', cool: 'Cool', sage: 'Sage', none: 'White' };
      var colors = { cream: '#faf4e6', peach: '#ffe8d6', cool: '#e3f0f9', sage: '#e3eee5', none: '#ffffff' };
      if (tintNameElem) {
        tintNameElem.textContent = names[curTint] || 'Cream';
      }

      var mobileSwatch = document.getElementById('mfsMobileTintSwatch');
      if (mobileSwatch) {
        mobileSwatch.style.background = colors[curTint] || '#faf4e6';
      }

      tintChips.forEach(function(c) {
        if (c.getAttribute('data-tint') === curTint) {
          c.classList.add('active');
        } else {
          c.classList.remove('active');
        }
      });

      var isDys = document.documentElement.getAttribute('data-dyslexia') === 'true' || document.body.classList.contains('dyslexia-mode') || localStorage.getItem('mfs_dyslexia_mode') === 'true';
      if (dysToggle) {
        if (isDys) {
          dysToggle.classList.add('active');
        } else {
          dysToggle.classList.remove('active');
        }
      }
      var isFocus = document.documentElement.getAttribute('data-focus') === 'true' || document.body.classList.contains('focus-mode') || localStorage.getItem('mfs_focus_mode') === 'true';
      if (focusToggle) {
        focusToggle.classList.toggle('active', isFocus);
      }
    }

    // Initial sync
    syncTintUI();

    // Floating Back to Top Button Listener
    if (scrollTopBtn) {
      window.addEventListener('scroll', function() {
        if (window.pageYOffset > 350) {
          scrollTopBtn.classList.add('visible');
        } else {
          scrollTopBtn.classList.remove('visible');
        }
      }, { passive: true });

      scrollTopBtn.addEventListener('click', function(e) {
        e.preventDefault();
        window.scrollTo({
          top: 0,
          behavior: 'smooth'
        });
      });
    }

    // Initialize Mobile Footer Accordions
    initMobileFooter();

    // Initialize Mobile Responsive Tables Engine
    initResponsiveTables();

    // Initialize PFS-Style Mobile Collapses, Dropdowns & Sub-Menus
    initPfsMobileComponents();

    // Initialize Mobile Circular Icon Keys & Compact Paper Titles
    initMobileIconRowsAndKeys();

    // Initialize Phone Zero-Clutter Mode (bare video, collapsed sections, filter pills)
    initMobileZeroClutter();

    // Initialize Mobile Collapsible Section Touchlines (homepage + long hubs/FAQs)
    initMobileSectionDrawers();

    // Initialize Mobile-Only Compact Selling Card Toggles (courses, exams, shop, exam-*)
    initMobileSellingCards();
  }

  /**
   * Injects 1-line Mobile Icon Key legends above Past Papers, Worksheets & Curriculum Hubs,
   * and creates clean mobile-shortened Past Paper titles without affecting desktop or search.
   */
  function initMobileIconRowsAndKeys() {
    // 1. Past Papers Directory (#papersDirectory)
    var papersDir = document.getElementById('papersDirectory');
    if (papersDir && !document.getElementById('mfsPapersIconKey')) {
      var path = window.location.pathname || '';
      if (/\/(functional-skills-past-papers|past-papers|test_dyslexia_)/i.test(path)) {
        document.body.classList.add('mfs-multi-board-hub');
      }

      var hasOnlineMock = !!papersDir.querySelector('a[href*="simulator"], a[href*="mock-exam"]');
      var hasModel = !!papersDir.querySelector('a.btn-paper-model');
      var hasVideo = !!papersDir.querySelector('a[href*="video-solution"], a.btn-paper-video');

      var keyBar = document.createElement('div');
      keyBar.id = 'mfsPapersIconKey';
      keyBar.className = 'mfs-mobile-icon-key';
      keyBar.setAttribute('aria-label', 'Mobile button icon legend');
      keyBar.innerHTML =
        '<span class="mfs-key-label">Icons</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#eff6ff; border:1px solid #93c5fd; color:#0284c7;"><i class="fa-solid fa-file-pdf"></i></span>Paper</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#f0fdf4; border:1px solid #86efac; color:#16a34a;"><i class="fa-solid fa-clipboard-check"></i></span>Marks</span>' +
        (hasModel ? '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#fffbeb; border:1px solid #fcd34d; color:#d97706;"><i class="fa-solid fa-lightbulb"></i></span>Model</span>' : '') +
        (hasOnlineMock ? '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#0284c7; color:#ffffff;"><i class="fa-solid fa-laptop-code"></i></span>Sit Online</span>' : '') +
        (hasVideo ? '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#fff1f2; border:1px solid #fda4af; color:#e11d48;"><i class="fa-solid fa-circle-play"></i></span>Video</span>' : '');
      papersDir.parentNode.insertBefore(keyBar, papersDir);

      // Shorten repetitive verbose paper prefixes on mobile (keep full title on >=768px)
      var titles = papersDir.querySelectorAll('.past-paper-title');
      titles.forEach(function(h4) {
        if (h4.classList.contains('has-short-title')) return;
        var full = (h4.textContent || '').replace(/\s+/g, ' ').trim();
        var shortTxt = full
          .replace(/^(Pearson\s+)?(Edexcel|City\s*&\s*Guilds|NCFE|AQA|Open\s*Awards|Highfield|NOCN)\s+(Functional\s+Skills\s+)?(Maths|Mathematics|English|ICT|Digital\s+Skills)\s+(Entry\s+Level\s+[123]|Entry\s+[123]|Level\s+[12])\s*[—–\-:]?\s*/i, '')
          .trim();
        if (shortTxt && shortTxt.length >= 4 && shortTxt.length < full.length) {
          h4.classList.add('has-short-title');
          h4.innerHTML = '';
          var sFull = document.createElement('span');
          sFull.className = 'mfs-full-paper-title';
          sFull.textContent = full;
          var sShort = document.createElement('span');
          sShort.className = 'mfs-short-paper-title';
          sShort.textContent = shortTxt;
          h4.appendChild(sFull);
          h4.appendChild(sShort);
        }
      });

      // Ensure accessible labels on circular icon buttons
      papersDir.querySelectorAll('.past-paper-actions > a.btn-paper').forEach(function(a) {
        var lbl = (a.textContent || '').replace(/\s+/g, ' ').trim();
        if (lbl && !a.getAttribute('title')) a.setAttribute('title', lbl);
        if (lbl && !a.getAttribute('aria-label')) a.setAttribute('aria-label', lbl);
      });
    }

    // 2. Worksheets Hub (#directoryContent on worksheets.html)
    var wsDir = document.getElementById('directoryContent');
    if (wsDir && wsDir.querySelector('.hub-topic-card') && !document.getElementById('mfsWorksheetsIconKey')) {
      var wsKey = document.createElement('div');
      wsKey.id = 'mfsWorksheetsIconKey';
      wsKey.className = 'mfs-mobile-icon-key';
      wsKey.setAttribute('aria-label', 'Mobile worksheet icon legend');
      wsKey.innerHTML =
        '<span class="mfs-key-label">Icons</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#0284c7; color:#ffffff;"><i class="fa-solid fa-book-bookmark"></i></span>Guide</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#eff6ff; border:1px solid #93c5fd; color:#2563eb;"><i class="fa-solid fa-pen-ruler"></i></span>Drills</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#f0fdf4; border:1px solid #86efac; color:#16a34a;"><i class="fa-solid fa-check"></i></span>Drill Key</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#fff1f2; border:1px solid #fda4af; color:#e11d48;"><i class="fa-solid fa-file-pdf"></i></span>Exam Qs</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#fffbeb; border:1px solid #fcd34d; color:#d97706;"><i class="fa-solid fa-clipboard-check"></i></span>Marks</span>';
      wsDir.parentNode.insertBefore(wsKey, wsDir);
    }

    // 3. Revision & Digital Skills Curriculum Hubs (.topic-actions-group)
    var tableWrap = document.getElementById('tableViewContainer') || document.getElementById('topicsContainer');
    if (tableWrap && tableWrap.querySelector('.topic-actions-group') && !document.getElementById('mfsTopicsIconKey')) {
      var hasVid = !!tableWrap.querySelector('.btn-mfs-video');
      var hasWorkout = !!tableWrap.querySelector('.btn-mfs-workout');
      var hubKey = document.createElement('div');
      hubKey.id = 'mfsTopicsIconKey';
      hubKey.className = 'mfs-mobile-icon-key';
      hubKey.setAttribute('aria-label', 'Mobile curriculum icon legend');
      hubKey.innerHTML =
        '<span class="mfs-key-label">Icons</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#0284c7; color:#ffffff;"><i class="fa-solid fa-book-open"></i></span>Revise</span>' +
        (hasVid ? '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#ffffff; border:1px solid #fca5a5; color:#ef4444;"><i class="fa-solid fa-circle-play"></i></span>Video</span>' : '') +
        (hasWorkout ? '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#ffffff; border:1px solid #93c5fd; color:#2563eb;"><i class="fa-solid fa-pen-ruler"></i></span>Drills</span>' : '') +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#ffffff; border:1px solid #cbd5e1; color:#e11d48;"><i class="fa-solid fa-file-lines"></i></span>Practice</span>' +
        '<span class="mfs-key-chip"><span class="mfs-key-dot" style="background:#f0fdf4; border:1px solid #86efac; color:#15803d;"><i class="fa-solid fa-list-check"></i></span>Check</span>';
      tableWrap.parentNode.insertBefore(hubKey, tableWrap);
    }
  }

  /**
   * PFS Mobile Collapses, Resource Dropdowns & Mega-Menu Accordion Controller
   * Supports [data-toggle="collapse"], [data-toggle="dropdown"], and .hs-has-sub-menu
   * across both MFS and PFS-cloned page templates.
   */
  function initPfsMobileComponents() {
    // 1. [data-toggle="collapse"] handler (FAQ accordions, Worked Examples, #navBar)
    var collapseBtns = document.querySelectorAll('[data-toggle="collapse"]');
    collapseBtns.forEach(function(btn) {
      if (btn.__mfsCollapseBound) return;
      btn.__mfsCollapseBound = true;
      btn.addEventListener('click', function(e) {
        e.preventDefault();
        var targetSel = btn.getAttribute('data-target') || btn.getAttribute('href');
        if (!targetSel || targetSel === '#') return;
        var target = document.querySelector(targetSel);
        if (!target) return;

        var isShown = target.classList.contains('show');
        if (isShown) {
          target.classList.remove('show');
          btn.classList.add('collapsed');
          btn.setAttribute('aria-expanded', 'false');
        } else {
          target.classList.add('show');
          btn.classList.remove('collapsed');
          btn.setAttribute('aria-expanded', 'true');
        }
      });
    });

    // 2. [data-toggle="dropdown"] handler (PFS Mobile "Choose Resource" dropdowns)
    var dropdownBtns = document.querySelectorAll('[data-toggle="dropdown"]');
    dropdownBtns.forEach(function(btn) {
      if (btn.__mfsDropdownBound) return;
      btn.__mfsDropdownBound = true;
      btn.addEventListener('click', function(e) {
        e.preventDefault();
        e.stopPropagation();
        var menu = btn.nextElementSibling;
        if (!menu) return;
        var isOpen = menu.classList.contains('show');
        document.querySelectorAll('.dropdown-menu.show').forEach(function(m) {
          m.classList.remove('show');
          m.style.display = '';
        });
        if (!isOpen) {
          menu.classList.add('show');
          menu.style.display = 'block';
          btn.setAttribute('aria-expanded', 'true');
        } else {
          btn.setAttribute('aria-expanded', 'false');
        }
      });
    });

    // Close open dropdowns when tapping outside
    document.addEventListener('click', function(e) {
      if (!e.target.closest('.dropdown, [data-toggle="dropdown"]')) {
        document.querySelectorAll('.dropdown-menu.show').forEach(function(m) {
          m.classList.remove('show');
          m.style.display = '';
        });
      }
    });
  }

  /**
   * Mobile Portrait Responsive Tables Engine
   * Ensures no table has data cut off or requires horizontal side-scrolling.
   * Automatically extracts column headers and sets data-label on every td,
   * pushing column data onto clean stacked lines in portrait mobile view.
   */
  function initResponsiveTables() {
    var tables = document.querySelectorAll('table');
    if (!tables || tables.length === 0) return;

    for (var t = 0; t < tables.length; t++) {
      var table = tables[t];

      // Preserve only compact numeric/data grids as tables; let prose tables stack into cards
      var hasExplicitStack = table.classList.contains('table-stack-mobile') ||
                             table.classList.contains('course-compare-table') ||
                             table.classList.contains('boundaries-table') ||
                             table.classList.contains('comp-table');
      var allCells = table.querySelectorAll('td');
      var thEls = table.querySelectorAll('thead th, tr:first-child th');
      var firstRow = table.querySelector('tbody tr') || table.querySelector('tr');
      var colCount = Math.max(thEls.length, firstRow ? firstRow.children.length : 0);
      var shortOrNumCells = 0;
      var totalLen = 0;
      var maxLen = 0;
      for (var cIdx = 0; cIdx < allCells.length; cIdx++) {
        var txt = (allCells[cIdx].textContent || '').replace(/\s+/g, ' ').trim();
        totalLen += txt.length;
        if (txt.length > maxLen) maxLen = txt.length;
        if (/^[£$€+\-]?\d[\d,.:/%\s×÷+\-°]*$/.test(txt) || txt.length <= 10) shortOrNumCells++;
      }
      var avgLen = allCells.length > 0 ? (totalLen / allCells.length) : 999;
      var looksLikeCompactGrid = colCount > 0 && colCount <= 5 &&
                                 allCells.length > 0 &&
                                 (shortOrNumCells / allCells.length) >= 0.60 &&
                                 avgLen <= 10 &&
                                 maxLen <= 28;
      var isMatrix = looksLikeCompactGrid ||
                     (!hasExplicitStack &&
                      (table.classList.contains('math-matrix-table') ||
                       table.classList.contains('keep-table-grid')));
      if (isMatrix) {
        table.classList.add('keep-table-grid');
        var pWrap = table.parentElement;
        if (pWrap && !pWrap.classList.contains('mfs-table-scroll-wrap')) {
          pWrap.style.overflowX = 'auto';
          pWrap.style.webkitOverflowScrolling = 'touch';
          pWrap.style.maxWidth = '100%';
        }
      }

      // Extract column headers
      var headers = [];
      var ths = table.querySelectorAll('thead th, tr:first-child th');
      if (ths.length > 0) {
        for (var h = 0; h < ths.length; h++) {
          headers.push(ths[h].textContent.replace(/\s+/g, ' ').trim());
        }
      }

      // Populate data-label attributes on every td
      var rows = table.querySelectorAll('tbody tr');
      if (rows.length === 0) {
        var allRows = table.querySelectorAll('tr');
        if (allRows.length > 1 && allRows[0].querySelector('th')) {
          rows = Array.prototype.slice.call(allRows, 1);
        }
      }

      if (rows.length > 0 && headers.length > 0) {
        for (var r = 0; r < rows.length; r++) {
          var tds = rows[r].querySelectorAll('td');
          for (var d = 0; d < tds.length; d++) {
            if (headers[d] && !tds[d].getAttribute('data-label')) {
              tds[d].setAttribute('data-label', headers[d]);
            }
          }
        }
      }

      // If not marked as a matrix grid, ensure table-stack-mobile is added
      if (!isMatrix) {
        table.classList.add('table-stack-mobile');
      }

      // Only unwrap horizontal scroll when table is intentionally stacked into cards
      var parent = table.parentElement;
      if (parent && !isMatrix) {
        if (parent.classList.contains('table-responsive') || 
            parent.classList.contains('boundaries-table-wrap') ||
            parent.classList.contains('comparison-table-container')) {
          parent.style.overflowX = 'visible';
        }
      }
    }
  }

  /**
   * Phone Zero-Clutter Engine (<= 768px CSS activates visual changes):
   * - Bare video player with YouTube chip tucked inside chapters drawer
   * - Interactive lab desktop/tablet notice
   * - Collapsible revision sections (collapsed until tapped) + Floating Sections pill
   * - Past Papers secondary filters tucked behind More filters pill
   */
  function initMobileZeroClutter() {
    // A. Bare Video Player enhancements
    var station = document.getElementById('videoMasterclassStation');
    if (station) {
      var jumpBar = document.getElementById('mcJumpBar');
      var ytLink = document.getElementById('mcYoutubeLink');
      if (jumpBar && ytLink && !jumpBar.querySelector('.mfs-mob-yt-chip')) {
        var ytChip = document.createElement('a');
        ytChip.className = 'mfs-mob-yt-chip';
        ytChip.href = ytLink.href;
        ytChip.target = '_blank';
        ytChip.rel = 'noopener';
        ytChip.innerHTML = '<i class="fa-brands fa-youtube"></i> Watch on YouTube';
        jumpBar.appendChild(ytChip);

        station.querySelectorAll('.mc-part-tab').forEach(function(tab) {
          tab.addEventListener('click', function() {
            setTimeout(function() {
              if (ytLink && ytChip) ytChip.href = ytLink.href;
            }, 0);
          });
        });
      }

      // Wrap verbose subtitle inside multi-part tabs so phones show concise "Part 1", "Part 2"
      station.querySelectorAll('.mc-part-tab').forEach(function(tab) {
        if (tab.querySelector('.mfs-part-sub')) return;
        var html = tab.innerHTML;
        var m = html.match(/^(<i[^>]*><\/i>\s*Part\s+\d+)\s*[:\-–]\s*(.+)$/i);
        if (m) {
          tab.innerHTML = m[1] + '<span class="mfs-part-sub">: ' + m[2] + '</span>';
        }
      });
    }

    // B. Interactive software lab notice on phones
    var lab = document.getElementById('interactive-lab');
    if (lab && !lab.querySelector('.mfs-mob-desktop-note')) {
      var note = document.createElement('div');
      note.className = 'mfs-mob-desktop-note';
      note.innerHTML = '<i class="fa-solid fa-laptop"></i><span><strong>Best on a laptop or tablet:</strong> Open this page on a larger screen to use the interactive software lab.</span>';
      lab.insertBefore(note, lab.firstChild);
    }

    // C. Collapsible Revision Sections + Floating Sections Jump Pill
    var revContainer = document.querySelector('.revision-content') || document.querySelector('main') || document.querySelector('.dfs-layout-wrap');
    if (revContainer) {
      var allSections = Array.prototype.slice.call(
        revContainer.querySelectorAll('section.revision-section, section.dfs-section')
      );
      if (allSections.length >= 3) {
        var skipCollapse = {
          'video-station': true,
          'golden-rules': true,
          'interactive-lab': true,
          'level-progression-card': true,
          'curriculum-links': true
        };

        var jumpItems = [];

        function pickIcon(id) {
          if (!id) return 'fa-book-open';
          var low = id.toLowerCase();
          if (low.indexOf('video') !== -1) return 'fa-circle-play';
          if (low.indexOf('golden') !== -1) return 'fa-star';
          if (low.indexOf('spec') !== -1) return 'fa-clipboard-check';
          if (low.indexOf('real-world') !== -1) return 'fa-earth-europe';
          if (low.indexOf('model') !== -1) return 'fa-lightbulb';
          if (low.indexOf('trap') !== -1 || low.indexOf('mistake') !== -1) return 'fa-triangle-exclamation';
          if (low.indexOf('practice') !== -1 || low.indexOf('drill') !== -1) return 'fa-circle-check';
          if (low.indexOf('download') !== -1) return 'fa-file-arrow-down';
          return 'fa-book-open';
        }

        function cleanHeadingText(el) {
          if (!el) return '';
          var clone = el.cloneNode(true);
          clone.querySelectorAll('span[style*="float"], .badge, .section-badge, .dfs-section-badge').forEach(function(b) {
            if (b.parentNode) b.parentNode.removeChild(b);
          });
          return (clone.textContent || '').replace(/\s+/g, ' ').trim();
        }

        var urlHash = (window.location.hash || '').replace(/^#/, '');

        allSections.forEach(function(sec) {
          var sid = sec.getAttribute('id') || '';
          var icon = pickIcon(sid);

          if (sid === 'video-station') {
            jumpItems.push({ id: sid, label: 'Video Masterclass', icon: icon, el: sec });
            return;
          }
          if (sid === 'golden-rules') {
            var grH2 = sec.querySelector('h2');
            jumpItems.push({ id: sid, label: cleanHeadingText(grH2) || 'Key Golden Rules', icon: icon, el: sec });
            return;
          }
          if (skipCollapse[sid]) {
            return;
          }
          if (sec.querySelector('.mfs-mob-acc-btn')) {
            return;
          }

          var headEl = null;
          var titleText = '';
          var h2 = sec.querySelector(':scope > h2, :scope > .section-header-row, :scope > .dfs-section-header, :scope > .math-visual-card > .math-visual-card-title');
          if (!h2) {
            h2 = sec.querySelector('h2, .dfs-section-title, .math-visual-card-title');
          }
          if (h2) {
            headEl = h2;
            var innerTitle = h2.querySelector('h2, .dfs-section-title, .section-title') || h2;
            titleText = cleanHeadingText(innerTitle);
          }

          if (!titleText && sid) {
            var tocMatch = document.querySelector('.sidebar-toc-link[href="#' + sid + '"]');
            if (tocMatch) {
              titleText = (tocMatch.textContent || '').replace(/\s+/g, ' ').trim();
            }
          }
          if (!titleText && sid) {
            titleText = sid.replace(/[-_]+/g, ' ').replace(/\b\w/g, function(c) { return c.toUpperCase(); });
          }
          if (!titleText) {
            titleText = 'Section Details';
          }

          if (headEl && (headEl.parentNode === sec || (headEl.parentNode && headEl.parentNode.parentNode === sec))) {
            headEl.classList.add('mfs-mob-dup-head');
          }

          var startOpen = (urlHash && sid && urlHash === sid);
          sec.classList.add('mfs-mob-collapsible');
          if (!startOpen) {
            sec.classList.add('mfs-mob-collapsed');
          }

          var btn = document.createElement('button');
          btn.type = 'button';
          btn.className = 'mfs-mob-acc-btn';
          btn.setAttribute('aria-expanded', startOpen ? 'true' : 'false');
          btn.innerHTML =
            '<span class="mfs-mob-acc-left"><i class="fa-solid ' + icon + '"></i><span></span></span>' +
            '<i class="fa-solid fa-chevron-down mfs-mob-acc-chev"></i>';
          btn.querySelector('.mfs-mob-acc-left span').textContent = titleText;

          btn.addEventListener('click', function() {
            var nowCollapsed = sec.classList.toggle('mfs-mob-collapsed');
            btn.setAttribute('aria-expanded', nowCollapsed ? 'false' : 'true');
          });

          sec.insertBefore(btn, sec.firstChild);
          jumpItems.push({ id: sid, label: titleText, icon: icon, el: sec, btn: btn });
        });

        // Floating Sections Pill & Bottom Sheet
        if (jumpItems.length >= 3 && !document.getElementById('mfsMobSectionsFab')) {
          var fab = document.createElement('button');
          fab.id = 'mfsMobSectionsFab';
          fab.type = 'button';
          fab.className = 'mfs-mob-sections-fab';
          fab.setAttribute('aria-label', 'Jump to revision section');
          fab.innerHTML = '<i class="fa-solid fa-list-ul"></i><span>Sections</span><i class="fa-solid fa-chevron-up" style="font-size:0.72rem; opacity:0.85;"></i>';

          var backdrop = document.createElement('div');
          backdrop.id = 'mfsMobSectionsBackdrop';
          backdrop.className = 'mfs-mob-sections-backdrop';

          var sheet = document.createElement('div');
          sheet.id = 'mfsMobSectionsSheet';
          sheet.className = 'mfs-mob-sections-sheet';
          sheet.setAttribute('role', 'dialog');
          sheet.setAttribute('aria-label', 'Topic sections');
          sheet.innerHTML =
            '<div class="mfs-mob-sheet-head"><span>Jump to Section</span><button type="button" class="mfs-mob-sheet-close" aria-label="Close"><i class="fa-solid fa-xmark"></i></button></div>' +
            '<div class="mfs-mob-sheet-list"></div>';

          var listEl = sheet.querySelector('.mfs-mob-sheet-list');

          function closeSheet() {
            backdrop.classList.remove('is-open');
            sheet.classList.remove('is-open');
          }

          jumpItems.forEach(function(item) {
            var rowBtn = document.createElement('button');
            rowBtn.type = 'button';
            rowBtn.className = 'mfs-mob-sheet-item';
            rowBtn.innerHTML = '<i class="fa-solid ' + item.icon + '"></i><span></span>';
            rowBtn.querySelector('span').textContent = item.label;
            rowBtn.addEventListener('click', function() {
              closeSheet();
              if (item.el && item.el.classList.contains('mfs-mob-collapsed')) {
                item.el.classList.remove('mfs-mob-collapsed');
                if (item.btn) item.btn.setAttribute('aria-expanded', 'true');
              }
              if (item.el && item.el.scrollIntoView) {
                item.el.scrollIntoView({ behavior: 'smooth', block: 'start' });
              }
            });
            listEl.appendChild(rowBtn);
          });

          fab.addEventListener('click', function() {
            backdrop.classList.add('is-open');
            sheet.classList.add('is-open');
          });
          backdrop.addEventListener('click', closeSheet);
          sheet.querySelector('.mfs-mob-sheet-close').addEventListener('click', closeSheet);

          document.body.appendChild(backdrop);
          document.body.appendChild(sheet);
          document.body.appendChild(fab);
        }
      }
    }

    // D. Past Papers Mobile: tuck Format row & Quick Filter Chips behind one pill
    var papersDir = document.getElementById('papersDirectory');
    if (papersDir && !document.querySelector('.mfs-mob-more-filters-btn')) {
      var formatPills = document.getElementById('formatFilterPills');
      var formatRow = formatPills ? formatPills.closest('.finder-row') : null;
      var quickChips = document.querySelector('.paper-filter-chips');
      var filterHost = (formatRow && formatRow.parentNode) || (quickChips && quickChips.parentNode);

      if (filterHost && (formatRow || quickChips)) {
        var extraEls = [];
        if (formatRow) {
          var prevEl = formatRow.previousElementSibling;
          if (prevEl && prevEl.classList.contains('finder-row-divider')) {
            prevEl.classList.add('mfs-mob-extra-filter');
            extraEls.push(prevEl);
          }
          formatRow.classList.add('mfs-mob-extra-filter');
          extraEls.push(formatRow);
        }
        if (quickChips) {
          quickChips.classList.add('mfs-mob-extra-filter');
          extraEls.push(quickChips);
        }

        if (extraEls.length > 0) {
          var moreBtn = document.createElement('button');
          moreBtn.type = 'button';
          moreBtn.className = 'mfs-mob-more-filters-btn';
          moreBtn.setAttribute('aria-expanded', 'false');
          moreBtn.innerHTML = '<span>More filters</span><i class="fa-solid fa-chevron-down"></i>';

          moreBtn.addEventListener('click', function() {
            var isOpen = filterHost.classList.toggle('mfs-mob-filters-open');
            moreBtn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
            moreBtn.querySelector('span').textContent = isOpen ? 'Fewer filters' : 'More filters';
          });

          extraEls[0].parentNode.insertBefore(moreBtn, extraEls[0]);
        }
      }
    }
  }

  /**
   * Mobile Footer Accordion Engine
   * Collapses bulky link columns into tap-to-expand compact cards on mobile.
   */
  function initMobileFooter() {
    var footer = document.querySelector('.mfs-footer');
    if (!footer) return;
    var cols = footer.querySelectorAll('.footer-col, .footer-links-col');
    if (!cols || cols.length === 0) return;

    for (var i = 0; i < cols.length; i++) {
      var col = cols[i];
      if (col.classList.contains('footer-brand') || col.querySelector('.mfs-brand')) {
        continue;
      }

      var h4 = col.querySelector('h4');
      var links = col.querySelector('.footer-links, ul');
      if (!h4 || !links) continue;

      col.classList.add('mfs-footer-accordion');
      if (!h4.querySelector('.mfs-footer-chevron')) {
        var chevron = document.createElement('i');
        chevron.className = 'fa-solid fa-chevron-down mfs-footer-chevron';
        h4.appendChild(chevron);
      }

      h4.setAttribute('role', 'button');
      h4.setAttribute('tabindex', '0');
      h4.setAttribute('aria-expanded', 'false');

      (function(c, heading) {
        function toggle(e) {
          if (e) e.preventDefault();
          var isOpen = c.classList.toggle('is-open');
          heading.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
        }

        heading.onclick = toggle;
        heading.onkeydown = function(e) {
          if (e.key === 'Enter' || e.key === ' ') {
            toggle(e);
          }
        };
      })(col, h4);
    }
  }

  /**
   * Mobile Tap-to-Expand Section Touchlines
   * Reduces below-the-fold scrolling on homepage & long landing/FAQ pages on <= 768px phones.
   * Desktop & tablet (>= 769px) hide .mfs-mob-drawer-bar and keep all sections expanded.
   */
  function initMobileSectionDrawers() {
    if (document.body.getAttribute('data-mob-drawers-init') === 'true') return;
    document.body.setAttribute('data-mob-drawers-init', 'true');

    var urlHash = (window.location.hash || '').replace(/^#/, '');

    function cleanSectionTitle(el, fallback) {
      if (!el) return fallback;
      var h = el.querySelector('h2, h3, .section-title, .mfs-section-title h2, .mfs-section-title h3');
      if (!h) return fallback;
      var clone = h.cloneNode(true);
      clone.querySelectorAll('span.badge, .section-tag, .badge-count').forEach(function(b) {
        if (b.parentNode) b.parentNode.removeChild(b);
      });
      var txt = (clone.textContent || '').replace(/\s+/g, ' ').trim();
      return txt || fallback;
    }

    function iconForTitle(title, fallbackIcon) {
      var low = (title || '').toLowerCase();
      if (low.indexOf('faq') !== -1 || low.indexOf('question') !== -1) return 'fa-circle-question';
      if (low.indexOf('career') !== -1 || low.indexOf('university') !== -1) return 'fa-briefcase';
      if (low.indexOf('qualification') !== -1 || low.indexOf('subject') !== -1) return 'fa-layer-group';
      if (low.indexOf('syllabus') !== -1) return 'fa-list-check';
      if (low.indexOf('compare') !== -1) return 'fa-table-columns';
      if (low.indexOf('how ') !== -1) return 'fa-route';
      if (low.indexOf('protection') !== -1 || low.indexOf('bundle') !== -1) return 'fa-shield-halved';
      if (low.indexOf('exam mode') !== -1) return 'fa-laptop';
      if (low.indexOf('accept') !== -1 || low.indexOf('awarding') !== -1 || low.indexOf('standard') !== -1) return 'fa-building-columns';
      if (low.indexOf('learner') !== -1) return 'fa-comments';
      if (low.indexOf('included') !== -1) return 'fa-circle-check';
      if (low.indexOf('guidance') !== -1 || low.indexOf('not sure') !== -1) return 'fa-headset';
      return fallbackIcon || 'fa-chevron-down';
    }

    function makeSectionDrawer(el, fallbackTitle, fallbackIcon) {
      if (!el || el.classList.contains('mfs-mob-section-drawer')) return;
      if (el.querySelector(':scope > .mfs-mob-acc-btn, :scope > .mfs-mob-drawer-bar')) return;

      var title = cleanSectionTitle(el, fallbackTitle || 'More details');
      var icon = iconForTitle(title, fallbackIcon);
      var sid = el.getAttribute('id') || '';
      var startOpen = !!(urlHash && ((sid && sid === urlHash) || el.querySelector('#' + CSS.escape(urlHash))));

      el.classList.add('mfs-mob-section-drawer');
      if (!startOpen) {
        el.classList.add('is-mob-collapsed');
      }

      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'mfs-mob-drawer-bar';
      btn.setAttribute('aria-expanded', startOpen ? 'true' : 'false');
      btn.innerHTML =
        '<span class="mfs-mob-drawer-left"><i class="fa-solid ' + icon + '"></i><span class="mfs-mob-drawer-title"></span></span>' +
        '<span class="mfs-mob-drawer-right"><span class="mfs-mob-drawer-hint">' + (startOpen ? 'Hide' : 'Tap to open') + '</span><i class="fa-solid fa-chevron-down mfs-mob-drawer-chev"></i></span>';
      btn.querySelector('.mfs-mob-drawer-title').textContent = title;

      btn.addEventListener('click', function() {
        var nowCollapsed = el.classList.toggle('is-mob-collapsed');
        btn.setAttribute('aria-expanded', nowCollapsed ? 'false' : 'true');
        btn.querySelector('.mfs-mob-drawer-hint').textContent = nowCollapsed ? 'Tap to open' : 'Hide';
      });

      el.insertBefore(btn, el.firstChild);
    }

    var page = (window.location.pathname.split('/').pop() || 'index.html').toLowerCase();
    if (!page || page === '/') page = 'index.html';
    if (page.indexOf('.') === -1) page = page + '.html';

    // 1. Homepage: keep Hero, Awarding Bodies, Hub Cards & Pocket Revision Cards open; collapse everything below Pocket Revision Cards
    if (page === 'index.html') {
      var homeSections = Array.prototype.slice.call(document.body.querySelectorAll(':scope > section'));
      var pocketIdx = -1;
      for (var i = 0; i < homeSections.length; i++) {
        if ((homeSections[i].textContent || '').indexOf('Pocket Revision Cards') !== -1) {
          pocketIdx = i;
          break;
        }
      }
      if (pocketIdx !== -1) {
        for (var j = pocketIdx + 1; j < homeSections.length; j++) {
          makeSectionDrawer(homeSections[j], 'More Information', 'fa-layer-group');
        }
      }
    }

    // 2. Main Past Papers page: collapse bottom Subject Directory (#subjects-grid)
    if (page === 'functional-skills-past-papers.html') {
      makeSectionDrawer(document.getElementById('subjects-grid'), 'Functional Skills Past Papers by Subject & Level', 'fa-folder-open');
    }

    // 3. Courses page: keep Hero + #courses-catalogue open; collapse top promo strips & every section below #courses-catalogue
    if (page === 'courses.html') {
      makeSectionDrawer(document.querySelector('section.awarding-bodies-section'), 'Courses Matched to Real Exam Standards', 'fa-building-columns');
      makeSectionDrawer(document.querySelector('section.feature-strip-section'), 'What Is Included in Every Course', 'fa-circle-check');
      var cat = document.getElementById('courses-catalogue');
      if (cat) {
        var cur = cat.nextElementSibling;
        while (cur && cur.tagName !== 'FOOTER') {
          if (cur.tagName === 'SECTION' || (cur.tagName === 'DIV' && cur.querySelector('.cta-consult-banner'))) {
            makeSectionDrawer(cur, 'Course Details', 'fa-list-check');
          }
          cur = cur.nextElementSibling;
        }
      }
    }

    // 4. Exams page: keep Hero + #exam-pricing open; collapse Level 1/DFS strip & every section below #exam-pricing
    if (page === 'exams.html') {
      makeSectionDrawer(document.querySelector('.mfs-l1-dfs-exam-strip'), 'Level 1, Level 2 & Digital Skills Exams', 'fa-layer-group');
      var pricing = document.getElementById('exam-pricing');
      if (pricing) {
        var exCur = pricing.nextElementSibling;
        while (exCur && exCur.tagName !== 'FOOTER') {
          if (exCur.tagName === 'SECTION') {
            makeSectionDrawer(exCur, 'Exam Details', 'fa-shield-halved');
          }
          exCur = exCur.nextElementSibling;
        }
      }
    }

    // 4b. Individual course selling pages: keep Hero & #packages open; collapse middle marketing & FAQ sections
    if (/^course-(maths|english|digital-skills)/.test(page)) {
      var heroSec = document.querySelector('section.mfs-hero-section');
      document.body.querySelectorAll(':scope > section').forEach(function(sec) {
        if (sec === heroSec || sec.id === 'packages') return;
        makeSectionDrawer(sec, 'Course Details & Syllabus', 'fa-list-check');
      });
    }

    // 4c. Study Shop FAQ block
    if (page === 'shop.html') {
      makeSectionDrawer(document.querySelector('.shop-faq-wrap'), 'Frequently Asked Questions', 'fa-circle-question');
    }

    // 4d. Tutors & Resource Hub: collapse the 6 bulky downloadable resource libraries on mobile
    if (page === 'tutors.html') {
      ['dfe-statutory', 'edexcel', 'city-guilds', 'open-awards', 'worksheets-library', 'curriculum-design'].forEach(function(id) {
        makeSectionDrawer(document.getElementById(id), 'Tutor Resource Section', 'fa-folder-open');
      });
    }

    // 4e. Book Exam optional sections: collapse Step 4 (Extra Time) and Step 5 (Optional Upgrades) cleanly
    if (page === 'book-exam.html') {
      makeSectionDrawer(document.getElementById('sectionStep4'), '4. Extra Time & Access Adjustments (Optional)', 'fa-universal-access');
      var addonCard = document.getElementById('addonResitCard');
      var step5Card = addonCard ? addonCard.closest('.booking-card') : null;
      if (step5Card) {
        makeSectionDrawer(step5Card, '5. Optional Pass Protection & Course Upgrade', 'fa-shield-halved');
      }
    }

    // 5. Site-wide FAQs on all remaining pages (revise.html, subject hubs, digital hub, etc.)
    document.querySelectorAll('section.mfs-faq-section, section.faq-section').forEach(function(faqSec) {
      makeSectionDrawer(faqSec, 'Frequently Asked Questions', 'fa-circle-question');
    });

    // 6. Digital Functional Skills Video Walkthrough grids: fully open on desktop/tablet, compact pill bar on mobile (<= 768px)
    var vidEl = document.getElementById('video-masterclasses') || document.getElementById('dfs-video-masterclasses');
    if (vidEl && !vidEl.classList.contains('mfs-mob-section-drawer')) {
      var vidCount = vidEl.querySelectorAll('.btn-mfs-video').length;
      var vidLabel = 'Video Walkthroughs' + (vidCount > 0 ? ' (' + vidCount + ')' : '');
      makeSectionDrawer(vidEl, vidLabel, 'fa-circle-play');
      vidEl.classList.add('mfs-mob-section-drawer--video');
      var vTitle = vidEl.querySelector(':scope > .mfs-mob-drawer-bar .mfs-mob-drawer-title');
      if (vTitle) vTitle.textContent = vidLabel;
      var vIcon = vidEl.querySelector(':scope > .mfs-mob-drawer-bar .mfs-mob-drawer-left i');
      if (vIcon) vIcon.className = 'fa-solid fa-circle-play';
    }

    // Auto-expand any collapsed drawer when user taps an in-page #anchor link pointing inside it
    document.addEventListener('click', function(ev) {
      var link = ev.target && ev.target.closest ? ev.target.closest('a[href^="#"]') : null;
      if (!link) return;
      var href = link.getAttribute('href') || '';
      if (href.length < 2) return;
      var targetEl = document.getElementById(href.slice(1));
      if (!targetEl) return;
      var drawer = targetEl.classList.contains('mfs-mob-section-drawer') ? targetEl : targetEl.closest('.mfs-mob-section-drawer');
      if (drawer && drawer.classList.contains('is-mob-collapsed')) {
        drawer.classList.remove('is-mob-collapsed');
        var bar = drawer.querySelector(':scope > .mfs-mob-drawer-bar');
        if (bar) {
          bar.setAttribute('aria-expanded', 'true');
          var hint = bar.querySelector('.mfs-mob-drawer-hint');
          if (hint) hint.textContent = 'Hide';
        }
      }
    });
  }

  function initMobileSellingCards() {
    if (document.body.getAttribute('data-mob-selling-init') === 'true') return;
    document.body.setAttribute('data-mob-selling-init', 'true');

    function addCardExpander(card, targetNodes, label, openLabel) {
      var nodes = Array.prototype.slice.call(targetNodes || []).filter(Boolean);
      if (!card || nodes.length === 0) return;
      if (nodes[0].parentNode && nodes[0].parentNode.classList.contains('mfs-mob-card-extra')) return;

      var wrap = document.createElement('div');
      wrap.className = 'mfs-mob-card-extra is-mob-card-collapsed';
      var parent = nodes[0].parentNode;
      parent.insertBefore(wrap, nodes[0]);
      nodes.forEach(function(n) { wrap.appendChild(n); });

      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'mfs-mob-card-more-btn';
      btn.setAttribute('aria-expanded', 'false');
      btn.innerHTML = '<span></span><i class="fa-solid fa-chevron-down mfs-mob-card-chev"></i>';
      var lblSpan = btn.querySelector('span');
      lblSpan.textContent = label;

      btn.addEventListener('click', function() {
        var isCollapsed = wrap.classList.toggle('is-mob-card-collapsed');
        btn.setAttribute('aria-expanded', isCollapsed ? 'false' : 'true');
        lblSpan.textContent = isCollapsed ? label : (openLabel || 'Hide details');
      });

      parent.insertBefore(btn, wrap);
    }

    // 1. Courses catalogue (.course-card-enhanced)
    document.querySelectorAll('.course-card-enhanced').forEach(function(card) {
      var feat = card.querySelector('.card-features-section');
      if (!feat) return;
      var cnt = feat.querySelectorAll('.card-checklist li').length;
      addCardExpander(card, [feat], "What's included" + (cnt ? ' (' + cnt + ')' : ''), 'Hide features');
    });

    // 2. Exams hub cards (.exam-card-v2)
    document.querySelectorAll('.exam-card-v2').forEach(function(card) {
      var comp = card.querySelector('.card-component-box');
      var list = card.querySelector('.card-features-list');
      var teaser = card.querySelector('.card-addon-teaser');
      addCardExpander(card, [comp, list, teaser], "Exam details & what's included", 'Hide details');
    });

    // 3. Individual course pricing cards (.pricing-card)
    document.querySelectorAll('.pricing-card').forEach(function(card) {
      var list = card.querySelector('ul.feature-check-list');
      if (!list) return;
      var cnt = list.querySelectorAll('li').length;
      addCardExpander(card, [list], "What's included" + (cnt ? ' (' + cnt + ')' : ''), 'Hide features');
    });

    // 4. Individual exam landing pages (.native-grid-2 info card)
    document.querySelectorAll('.native-grid-2 .native-card:not(.featured)').forEach(function(card) {
      var list = card.querySelector('ul.native-check');
      if (!list) return;
      addCardExpander(card, [list], 'Exam breakdown & details', 'Hide breakdown');
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initMobileNav);
  } else {
    initMobileNav();
  }
})();
