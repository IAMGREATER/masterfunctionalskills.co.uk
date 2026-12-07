/**
 * MASTER FUNCTIONAL SKILLS (UK) — DYSLEXIA ACCESSIBILITY & TINT ENGINE
 * Glare-reduction background tints: Cream (#faf4e6), Soft Peach (#ffe8d6), Cool Mist (#e3f0f9), Soft Sage (#e3eee5), No Tint (#ffffff)
 * Controls top access bar: [⚪ Tint ⌵] [🚹 Dyslexia] [🎨 Sapphire] across all pages.
 */
(function() {
  'use strict';

  // Resolve relative root prefix dynamically so root & nested (/digital-skills/level-1/) pages load assets reliably
  var _tintScript = document.currentScript || document.querySelector('script[src*="mfs-tint.js"]');
  var ROOT_PREFIX = (_tintScript && _tintScript.getAttribute('src'))
    ? _tintScript.getAttribute('src').replace(/assets\/js\/mfs-tint\.js.*$/, '')
    : '';
  var MFS_STEALTH_PREVIEW = true; // Toggled by scripts/toggle_public_seo.py

  // Expose global tint variables so onclick calls like setSiteTint(peach, event) or setSiteTint('peach', event) both work
  window.cream = 'cream';
  window.peach = 'peach';
  window.cool = 'cool';
  window.sage = 'sage';
  window.none = 'none';

  var TINTS = {
    cream: { name: 'Cream', swatch: '#faf4e6', border: '#e6dfd1', isDefault: true },
    peach: { name: 'Soft Peach', swatch: '#ffe8d6', border: '#f0bca0' },
    cool:  { name: 'Cool Mist', swatch: '#e3f0f9', border: '#bedcf0' },
    sage:  { name: 'Soft Sage', swatch: '#e3eee5', border: '#bcdcc1' },
    none:  { name: 'No Tint', swatch: '#ffffff', border: '#cbd5e1', isNone: true }
  };

  function getSavedTint() {
    var saved = localStorage.getItem('mfs_tint') || localStorage.getItem('mfs_user_tint');
    if (saved && TINTS[saved]) {
      return saved;
    }
    return 'cream'; // Default is calming light cream tint
  }

  function applyTint(tintKey, save) {
    if (!TINTS[tintKey]) tintKey = 'cream';
    if (save !== false) {
      try {
        localStorage.setItem('mfs_tint', tintKey);
        localStorage.setItem('mfs_user_tint', tintKey);
      } catch (e) {}
    }

    // Apply attribute to html and class to body
    document.documentElement.setAttribute('data-tint', tintKey);
    if (document.body) {
      Object.keys(TINTS).forEach(function(k) {
        document.body.classList.remove('tint-' + k);
      });
      document.body.classList.add('tint-' + tintKey);
    }

    // Update Top Bar elements
    var label = document.getElementById('tintLabel');
    if (label) {
      label.textContent = tintKey === 'none' ? 'No Tint' : (TINTS[tintKey].name + ' Tint');
    }
    var currentSwatch = document.getElementById('tintCurrentSwatch');
    if (currentSwatch) {
      currentSwatch.style.background = TINTS[tintKey].swatch;
      currentSwatch.style.borderColor = TINTS[tintKey].border;
    }

    // Update Floating Pill elements if present
    var floatSwatch = document.getElementById('floatTintSwatch');
    if (floatSwatch) {
      floatSwatch.style.background = TINTS[tintKey].swatch;
      floatSwatch.style.borderColor = TINTS[tintKey].border;
    }
    var floatText = document.getElementById('floatTintText');
    if (floatText) {
      floatText.textContent = tintKey === 'none' ? 'No Tint' : (TINTS[tintKey].name + ' Tint');
    }

    // Update active state in all tint menus
    document.querySelectorAll('.tint-option-btn').forEach(function(btn) {
      var bTint = btn.getAttribute('data-tint');
      if (bTint === tintKey) {
        btn.classList.add('active');
      } else {
        btn.classList.remove('active');
      }
    });
  }

  window.setSiteTint = function(tintKey, ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    applyTint(tintKey, true);
    closeAllTintMenus();
  };

  window.toggleTintMenu = function(ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    var menu = document.getElementById('tintMenu');
    if (menu) {
      var isShow = menu.classList.contains('show');
      closeAllTintMenus();
      if (!isShow) menu.classList.add('show');
    }
  };

  window.toggleFloatingTintMenu = function(ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    var menu = document.getElementById('floatingTintMenu');
    if (menu) {
      var isShow = menu.classList.contains('show');
      closeAllTintMenus();
      if (!isShow) menu.classList.add('show');
    }
  };

  window.quickToggleTint = function(ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    var current = getSavedTint();
    var next = current === 'none' ? 'cream' : 'none';
    applyTint(next, true);
  };

  function closeAllTintMenus() {
    document.querySelectorAll('.tint-picker-menu').forEach(function(m) {
      m.classList.remove('show');
    });
  }

  // Dismiss on clicking outside
  document.addEventListener('click', function(e) {
    if (!e.target.closest('.mfs-tint-dropdown-wrap') && !e.target.closest('.mfs-floating-tint-wrap')) {
      closeAllTintMenus();
    }
  });

  // Dismiss on Escape key
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
      closeAllTintMenus();
    }
  });

  function ensureFloatingWidget() {
    var existing = document.getElementById('floatingTintWidget');
    if (existing) existing.remove();
  }

  // ==========================================================================
  // DYSLEXIA HIGH-READABILITY MODE
  // ==========================================================================
  function applyDyslexiaMode(enabled, save) {
    if (save !== false) {
      try {
        localStorage.setItem('mfs_dyslexia_mode', enabled ? 'true' : 'false');
      } catch (e) {}
    }
    if (enabled) {
      document.documentElement.setAttribute('data-dyslexia', 'true');
      if (document.body) document.body.classList.add('dyslexia-mode');
    } else {
      document.documentElement.removeAttribute('data-dyslexia');
      if (document.body) document.body.classList.remove('dyslexia-mode');
    }
    var btn = document.getElementById('dyslexiaToggle');
    if (btn) {
      if (enabled) {
        btn.classList.add('active');
      } else {
        btn.classList.remove('active');
      }
    }
  }

  window.toggleDyslexiaMode = function(ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    var isCurrentlyOn = document.documentElement.getAttribute('data-dyslexia') === 'true' ||
                        (document.body && document.body.classList.contains('dyslexia-mode'));
    applyDyslexiaMode(!isCurrentlyOn, true);
  };

  // ==========================================================================
  // FOCUS MODE (Reduced Clutter & Calm Reading Line Spacing)
  // ==========================================================================
  function applyFocusMode(enabled, save) {
    if (save !== false) {
      try { localStorage.setItem('mfs_focus_mode', enabled ? 'true' : 'false'); } catch (e) {}
    }
    if (enabled) {
      document.documentElement.setAttribute('data-focus', 'true');
      if (document.body) document.body.classList.add('focus-mode');
    } else {
      document.documentElement.removeAttribute('data-focus');
      if (document.body) document.body.classList.remove('focus-mode');
    }
    var btn = document.getElementById('focusModeToggle');
    if (btn) btn.classList.toggle('active', !!enabled);
    var lbl = document.getElementById('focusModeLabel');
    if (lbl) lbl.textContent = enabled ? 'On' : 'Off';
    var mobBtn = document.getElementById('mfsDrawerFocusToggle');
    if (mobBtn) mobBtn.classList.toggle('active', !!enabled);
  }

  window.toggleFocusMode = function(ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    var isCurrentlyOn = document.documentElement.getAttribute('data-focus') === 'true' ||
                        (document.body && document.body.classList.contains('focus-mode'));
    applyFocusMode(!isCurrentlyOn, true);
  };

  function injectFocusMenuButton() {
    var menu = document.getElementById('tintMenu');
    if (!menu || document.getElementById('focusModeToggle')) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.id = 'focusModeToggle';
    btn.className = 'tint-access-row';
    btn.setAttribute('onclick', 'toggleFocusMode(event)');
    btn.innerHTML = '<span class="tint-access-row-left"><i class="fa-solid fa-bullseye" style="color:var(--accent);"></i> Focus Mode</span><span id="focusModeLabel" style="font-size:0.75rem; color:var(--text-muted);">Off</span>';
    var anchor = document.getElementById('themeToggle');
    if (anchor && anchor.parentNode === menu) {
      menu.insertBefore(btn, anchor);
    } else {
      menu.appendChild(btn);
    }
  }

  function initHubUnitAccordions() {
    var rows = Array.prototype.slice.call(document.querySelectorAll('.topic-row'));
    if (rows.length <= 10) return;
    var parent = rows[0].parentNode;
    if (!parent || parent.querySelector('.mfs-hub-unit')) return;
    for (var i = 0; i < rows.length; i++) {
      if (rows[i].parentNode !== parent) return;
    }

    var meta = {
      numbers:       { title: 'Using Numbers', icon: 'fa-arrow-down-1-9' },
      measures:      { title: 'Measures, Shape & Space', icon: 'fa-ruler-combined' },
      data:          { title: 'Handling Data', icon: 'fa-chart-column' },
      reading:       { title: 'Reading Skills', icon: 'fa-book-open' },
      writing:       { title: 'Writing Skills', icon: 'fa-pen-nib' },
      spag:          { title: 'Spelling, Punctuation & Grammar', icon: 'fa-spell-check' },
      slc:           { title: 'Speaking & Listening', icon: 'fa-comments' },
      devices:       { title: 'Using Devices & Handling Information', icon: 'fa-laptop' },
      creating:      { title: 'Creating & Editing', icon: 'fa-file-pen' },
      communicating: { title: 'Communicating', icon: 'fa-envelope-open-text' },
      transacting:   { title: 'Transacting', icon: 'fa-credit-card' },
      safety:        { title: 'Being Safe & Responsible Online', icon: 'fa-shield-halved' },
      general:       { title: 'Core Topics', icon: 'fa-layer-group' }
    };

    var groups = {};
    var order = [];
    rows.forEach(function(row) {
      var tag = row.querySelector('[data-cat]');
      var cat = (row.getAttribute('data-cat') || row.getAttribute('data-category') || '').toLowerCase().replace(/^cat-/, '').trim();
      if (!cat && tag) {
        cat = (tag.getAttribute('data-cat') || '').toLowerCase().trim();
      }
      if (!cat) {
        var txt = (tag ? tag.className : row.textContent).toLowerCase();
        if (txt.indexOf('num') !== -1) cat = 'numbers';
        else if (txt.indexOf('meas') !== -1) cat = 'measures';
        else if (txt.indexOf('data') !== -1) cat = 'data';
        else if (txt.indexOf('read') !== -1) cat = 'reading';
        else if (txt.indexOf('writ') !== -1) cat = 'writing';
        else if (txt.indexOf('spag') !== -1) cat = 'spag';
        else if (txt.indexOf('slc') !== -1 || txt.indexOf('speak') !== -1) cat = 'slc';
        else if (txt.indexOf('device') !== -1) cat = 'devices';
        else if (txt.indexOf('creat') !== -1) cat = 'creating';
        else if (txt.indexOf('comm') !== -1) cat = 'communicating';
        else if (txt.indexOf('transact') !== -1) cat = 'transacting';
        else if (txt.indexOf('safe') !== -1) cat = 'safety';
        else cat = 'general';
      }
      if (!groups[cat]) {
        groups[cat] = [];
        order.push(cat);
      }
      groups[cat].push(row);
    });
    if (order.length < 2) return;

    var marker = document.createElement('div');
    marker.style.display = 'none';
    parent.insertBefore(marker, rows[0]);
    var unitEls = [];
    order.forEach(function(cat, idx) {
      var info = meta[cat] || { title: cat.charAt(0).toUpperCase() + cat.slice(1), icon: 'fa-layer-group' };
      var unit = document.createElement('div');
      unit.className = 'mfs-hub-unit' + (idx > 0 ? ' is-collapsed' : '');
      unit.setAttribute('data-unit-cat', cat);
      unit.setAttribute('data-default-collapsed', idx > 0 ? '1' : '0');

      var head = document.createElement('button');
      head.type = 'button';
      head.className = 'mfs-hub-unit-head';
      head.setAttribute('aria-expanded', idx === 0 ? 'true' : 'false');
      head.innerHTML =
        '<span class="mfs-hub-unit-left"><i class="fa-solid ' + info.icon + '"></i><span>' + info.title + '</span></span>' +
        '<span class="mfs-hub-unit-right"><span class="mfs-hub-unit-count">' + groups[cat].length + ' topics</span><i class="fa-solid fa-chevron-down mfs-hub-unit-chev"></i></span>';

      var body = document.createElement('div');
      body.className = 'mfs-hub-unit-body';
      groups[cat].forEach(function(r) { body.appendChild(r); });

      head.addEventListener('click', function() {
        var nowCollapsed = unit.classList.toggle('is-collapsed');
        head.setAttribute('aria-expanded', nowCollapsed ? 'false' : 'true');
      });

      unit.appendChild(head);
      unit.appendChild(body);
      parent.insertBefore(unit, marker);
      unitEls.push(unit);
    });
    if (marker.parentNode) marker.parentNode.removeChild(marker);

    function syncUnitsWithFilters() {
      var qInput = document.getElementById('topicSearchInput') || document.getElementById('topicSearch');
      var hasQuery = qInput && (qInput.value || '').trim().length > 0;
      var activePill = document.querySelector('#mfsHubFilterBar .mfs-filter-pill.active, .category-filter-bar .btn-cat-filter.active, .category-filter-bar .filter-btn.active, .filter-chip.active');
      var activeCat = activePill ? (activePill.getAttribute('data-filter') || (/^\s*all\b/i.test(activePill.textContent || '') ? 'all' : 'filtered')) : 'all';
      var isFiltered = hasQuery || (activeCat !== 'all');

      unitEls.forEach(function(unit) {
        var uRows = unit.querySelectorAll('.topic-row');
        var visibleCount = 0;
        uRows.forEach(function(r) {
          if (r.style.display !== 'none') visibleCount++;
        });
        if (visibleCount === 0) {
          unit.style.display = 'none';
        } else {
          unit.style.display = '';
          if (isFiltered) {
            unit.classList.remove('is-collapsed');
            unit.querySelector('.mfs-hub-unit-head').setAttribute('aria-expanded', 'true');
          } else {
            var defCol = unit.getAttribute('data-default-collapsed') === '1';
            unit.classList.toggle('is-collapsed', defCol);
            unit.querySelector('.mfs-hub-unit-head').setAttribute('aria-expanded', defCol ? 'false' : 'true');
          }
        }
      });
    }

    var searchInput = document.getElementById('topicSearchInput') || document.getElementById('topicSearch');
    if (searchInput) {
      searchInput.addEventListener('input', function() { setTimeout(syncUnitsWithFilters, 0); });
    }
    var filterContainers = Array.prototype.slice.call(document.querySelectorAll('#mfsHubFilterBar, .category-filter-bar'));
    document.querySelectorAll('.filter-chip').forEach(function(chip) {
      if (chip.parentNode && filterContainers.indexOf(chip.parentNode) === -1) {
        filterContainers.push(chip.parentNode);
      }
    });
    filterContainers.forEach(function(bar) {
      bar.addEventListener('click', function() { setTimeout(syncUnitsWithFilters, 0); });
    });
  }

  function initHubMasteryTracker() {
    if (document.getElementById('mfsMasteryLabel')) return;

    var rowItems = Array.prototype.slice.call(document.querySelectorAll('.topic-row'));
    var cardItems = rowItems.length === 0
      ? Array.prototype.slice.call(document.querySelectorAll('.basics-unit-card'))
      : [];
    var items = rowItems.length > 0 ? rowItems : cardItems;
    if (items.length === 0) return;

    var pageSlug = (window.location.pathname.split('/').pop() || 'hub')
      .replace(/\.html$/i, '')
      .replace(/[^a-z0-9_-]/gi, '_');
    var STORAGE_KEY = 'mfs_prog_' + pageSlug;
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}'); } catch (e) {}

    var widget = document.createElement('div');
    widget.className = 'mfs-mastery-widget';
    widget.title = 'Tick topics as you complete them — saved automatically on this device';
    widget.innerHTML =
      '<span id="mfsMasteryLabel">0 / ' + items.length + ' Mastered</span>' +
      '<div class="mfs-mastery-track"><div class="mfs-mastery-fill" id="mfsMasteryFill"></div></div>';

    if (rowItems.length > 0) {
      var firstChip = document.querySelector('.filter-chip');
      var filterMount = document.querySelector('.category-filter-bar') || (firstChip ? firstChip.parentNode : null);
      if (filterMount) {
        filterMount.style.alignItems = 'center';
        filterMount.appendChild(widget);
      } else {
        var standaloneRowBar = document.createElement('div');
        standaloneRowBar.className = 'mfs-mastery-standalone-bar';
        standaloneRowBar.innerHTML = '<span style="font-weight:700; font-size:0.9rem; color:var(--navy-dark,#0f172a);"><i class="fa-solid fa-list-check" style="color:var(--accent,#0284c7); margin-right:6px;"></i> Your Topic Progress</span>';
        standaloneRowBar.appendChild(widget);
        var host = document.getElementById('topicsContainer') || rowItems[0].closest('.mfs-hub-unit') || rowItems[0];
        if (host && host.parentNode) host.parentNode.insertBefore(standaloneRowBar, host);
      }
    } else {
      var grid = document.querySelector('.basics-module-grid');
      if (grid && grid.parentNode) {
        var basicsBar = document.createElement('div');
        basicsBar.className = 'mfs-mastery-standalone-bar';
        basicsBar.innerHTML = '<span style="font-weight:700; font-size:0.9rem; color:var(--navy-dark,#0f172a);"><i class="fa-solid fa-list-check" style="color:var(--accent,#0284c7); margin-right:6px;"></i> Track Your Digital Basics Progress</span>';
        basicsBar.appendChild(widget);
        grid.parentNode.insertBefore(basicsBar, grid);
      }
    }

    function updateMasteryBar() {
      var done = 0;
      items.forEach(function(item) {
        var chk = item.querySelector('.mfs-topic-done-chk, .mfs-mastery-check');
        if (chk && chk.checked) done++;
      });
      var lbl = document.getElementById('mfsMasteryLabel');
      var fill = document.getElementById('mfsMasteryFill');
      if (lbl) lbl.textContent = done + ' / ' + items.length + ' Mastered';
      if (fill && items.length > 0) fill.style.width = Math.round((done / items.length) * 100) + '%';
    }

    items.forEach(function(item, idx) {
      var isCard = cardItems.length > 0;
      var titleEl = isCard ? item.querySelector('h3') : item.querySelector('.topic-title');
      if (!titleEl || item.querySelector('.mfs-topic-done-chk, .mfs-mastery-check')) return;

      var key = (titleEl.textContent || ('item_' + idx)).trim().toLowerCase().replace(/\s+/g, '_');
      var chk = document.createElement('input');
      chk.type = 'checkbox';
      chk.className = 'mfs-topic-done-chk';
      chk.title = 'Mark topic as revised';
      chk.setAttribute('aria-label', 'Mark topic as revised');
      chk.checked = !!saved[key];
      chk.addEventListener('click', function(ev) { ev.stopPropagation(); });
      chk.addEventListener('change', function() {
        saved[key] = chk.checked;
        try { localStorage.setItem(STORAGE_KEY, JSON.stringify(saved)); } catch (e) {}
        updateMasteryBar();
      });

      titleEl.style.display = 'flex';
      titleEl.style.alignItems = isCard ? 'flex-start' : 'center';
      titleEl.style.gap = '6px';
      if (isCard) chk.style.marginTop = '3px';
      titleEl.insertBefore(chk, titleEl.firstChild);
    });

    updateMasteryBar();
  }

  // ==========================================================================
  // THEME ENGINE (Subject Suites & Palette Modes)
  // ==========================================================================
  function getSavedTheme() {
    var docTheme = document.documentElement.getAttribute('data-theme');
    // If page explicitly declares a subject theme, respect it unconditionally
    if (docTheme && (docTheme === 'english' || docTheme === 'maths' || docTheme === 'digital' || docTheme === 'violet' || docTheme === 'cyan')) {
      return docTheme;
    }
    var saved = localStorage.getItem('mfs_theme');
    if (saved && (saved === 'emerald' || saved === 'sapphire' || saved === 'crimson' || saved === 'teal' || saved === 'oxford-blue')) {
      return saved;
    }
    return docTheme || 'sapphire';
  }

  function applyTheme(themeKey, save) {
    var validThemes = ['sapphire', 'emerald', 'crimson', 'teal', 'oxford-blue', 'english', 'maths', 'digital', 'violet', 'cyan'];
    if (!validThemes.includes(themeKey)) themeKey = 'sapphire';
    if (save !== false && themeKey !== 'english' && themeKey !== 'maths' && themeKey !== 'digital') {
      try {
        localStorage.setItem('mfs_theme', themeKey);
      } catch (e) {}
    }
    document.documentElement.setAttribute('data-theme', themeKey);
    var lbl = document.getElementById('themeLabel');
    if (lbl) {
      var nameMap = {
        'sapphire': 'Sapphire',
        'emerald': 'Emerald',
        'crimson': 'Crimson',
        'teal': 'Teal',
        'oxford-blue': 'Oxford Blue',
        'english': 'English',
        'maths': 'Maths',
        'digital': 'Digital'
      };
      lbl.textContent = nameMap[themeKey] || 'Palette';
    }
    var toggleBtn = document.getElementById('themeToggle');
    if (toggleBtn) {
      toggleBtn.title = 'Switch Palette: ' + (themeKey === 'emerald' ? 'Sapphire' : 'Emerald');
    }
  }

  window.toggleTheme = function(ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    var current = document.documentElement.getAttribute('data-theme') || getSavedTheme();
    var orig = document.documentElement.getAttribute('data-orig-theme') || (current === 'english' || current === 'maths' || current === 'digital' ? current : 'sapphire');
    var next = (current === 'emerald') ? orig : 'emerald';
    applyTheme(next, true);
  };

  // ==========================================================================
  // GLOBAL SEARCH SHORTCUT (Ctrl+K)
  // ==========================================================================
  window.openGlobalSearch = function(ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    if (window.MfsSearch && typeof window.MfsSearch.open === 'function') {
      window.MfsSearch.open();
      return;
    }
    var existing = document.getElementById('mfsSearchScript');
    if (existing) {
      existing.addEventListener('load', function() {
        if (window.MfsSearch && typeof window.MfsSearch.open === 'function') {
          window.MfsSearch.open();
        }
      }, { once: true });
      return;
    }
    var sc = document.createElement('script');
    sc.id = 'mfsSearchScript';
    sc.src = ROOT_PREFIX + 'assets/js/mfs-search.js?v=20261120v12';
    sc.onload = function() {
      if (window.MfsSearch && typeof window.MfsSearch.open === 'function') {
        window.MfsSearch.open();
      }
    };
    document.head.appendChild(sc);
  };

  // Early execution to eliminate any flash of unstyled tint or theme
  var initialTint = getSavedTint();
  document.documentElement.setAttribute('data-tint', initialTint);

  var pageDeclaredTheme = document.documentElement.getAttribute('data-theme');
  if (pageDeclaredTheme) {
    document.documentElement.setAttribute('data-orig-theme', pageDeclaredTheme);
  }
  var initialTheme = getSavedTheme();
  document.documentElement.setAttribute('data-theme', initialTheme);

  var initialDyslexia = localStorage.getItem('mfs_dyslexia_mode') === 'true';
  if (initialDyslexia) {
    document.documentElement.setAttribute('data-dyslexia', 'true');
  }
  var initialFocus = localStorage.getItem('mfs_focus_mode') === 'true';
  if (initialFocus) {
    document.documentElement.setAttribute('data-focus', 'true');
  }

  // Auto-load Global Instant Search engine (Ctrl+K)
  if (!document.getElementById('mfsSearchScript')) {
    var searchScript = document.createElement('script');
    searchScript.id = 'mfsSearchScript';
    searchScript.src = ROOT_PREFIX + 'assets/js/mfs-search.js?v=20261120v12';
    document.head.appendChild(searchScript);
  }

  function initTouchDropdowns() {
    if (window.__MFS_TOUCH_DROPDOWNS_INIT) return;
    window.__MFS_TOUCH_DROPDOWNS_INIT = true;

    function isTouchInteraction(e) {
      if (e && (e.pointerType === 'touch' || e.pointerType === 'pen')) return true;
      if (window.matchMedia && window.matchMedia('(hover: none)').matches) return true;
      if (window.innerWidth <= 1080) return true;
      return false;
    }

    function closeAllDropdowns(exceptItem) {
      var openItems = document.querySelectorAll('.mfs-nav-item.open');
      for (var i = 0; i < openItems.length; i++) {
        if (openItems[i] !== exceptItem) {
          openItems[i].classList.remove('open');
          var link = openItems[i].querySelector('.mfs-nav-link');
          if (link) link.setAttribute('aria-expanded', 'false');
        }
      }
    }

    function adjustDropdownPosition(dropdown) {
      if (!dropdown || window.innerWidth <= 991) return;
      dropdown.style.left = '';
      dropdown.style.right = '';
      var rect = dropdown.getBoundingClientRect();
      var vw = window.innerWidth;
      if (rect.right > vw - 12) {
        var overflowX = rect.right - (vw - 12);
        dropdown.style.left = (-overflowX) + 'px';
      }
    }

    document.addEventListener('click', function(e) {
      var navLink = e.target.closest('.mfs-nav-item > .mfs-nav-link');
      var navItem = navLink ? navLink.closest('.mfs-nav-item') : null;
      var dropdown = navItem ? navItem.querySelector('.mfs-dropdown-menu') : null;

      if (navLink && dropdown) {
        if (isTouchInteraction(e)) {
          var isOpen = navItem.classList.contains('open');
          e.preventDefault();
          e.stopPropagation();

          if (isOpen) {
            navItem.classList.remove('open');
            navLink.setAttribute('aria-expanded', 'false');
          } else {
            closeAllDropdowns(navItem);
            navItem.classList.add('open');
            navLink.setAttribute('aria-expanded', 'true');
            adjustDropdownPosition(dropdown);
          }
          return;
        }
      }

      if (!e.target.closest('.mfs-nav-item')) {
        closeAllDropdowns(null);
      }
    });

    document.addEventListener('touchstart', function(e) {
      if (!e.target.closest('.mfs-navbar')) {
        closeAllDropdowns(null);
      }
    }, { passive: true });

    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape' || e.key === 'Esc') {
        closeAllDropdowns(null);
      }
    });

    window.addEventListener('resize', function() {
      if (window.innerWidth > 1080) {
        closeAllDropdowns(null);
      }
    }, { passive: true });
  }

  function initDOM() {
    ensureFloatingWidget();
    injectFocusMenuButton();
    applyTint(initialTint, false);
    applyTheme(initialTheme, false);
    if (initialDyslexia) {
      applyDyslexiaMode(true, false);
    }
    if (initialFocus) {
      applyFocusMode(true, false);
    }
    initHubUnitAccordions();
    initHubMasteryTracker();
    initTouchDropdowns();
    // Inject compact Global Search icon button ONLY on legacy pages missing #mfsNavSearchBtn
    var navActions = document.querySelector('.mfs-nav-actions');
    if (navActions && !document.getElementById('mfsNavSearchBtn')) {
      var sBtn = document.createElement('button');
      sBtn.type = 'button';
      sBtn.id = 'mfsNavSearchBtn';
      sBtn.className = 'mfs-nav-icon-btn';
      sBtn.title = 'Search MFS (Ctrl+K)';
      sBtn.setAttribute('aria-label', 'Search site');
      sBtn.innerHTML = '<i class="fa-solid fa-magnifying-glass"></i>';
      sBtn.onclick = function(e) { if (window.openGlobalSearch) window.openGlobalSearch(e); };
      navActions.insertBefore(sBtn, navActions.firstChild);
    }
    var mobCtrl = document.getElementById('mfsMobileControls');
    if (mobCtrl && !document.getElementById('mfsMobSearchBtn')) {
      var mBtn = document.createElement('button');
      mBtn.type = 'button';
      mBtn.id = 'mfsMobSearchBtn';
      mBtn.title = 'Search MFS';
      mBtn.setAttribute('aria-label', 'Search');
      mBtn.style.cssText = 'display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:9999px;background:rgba(255,255,255,0.12);color:#ffffff;border:1px solid rgba(255,255,255,0.22);cursor:pointer;font-size:0.88rem;flex-shrink:0;';
      mBtn.innerHTML = '<i class="fa-solid fa-magnifying-glass"></i>';
      mBtn.onclick = function(e) { if (window.openGlobalSearch) window.openGlobalSearch(e); };
      mobCtrl.insertBefore(mBtn, mobCtrl.firstChild);
    }

    // Load Private Pre-Release Access Gate (Stealth Mode)
    if (MFS_STEALTH_PREVIEW && !document.getElementById('mfsPrivateGateScript')) {
      var gateScript = document.createElement('script');
      gateScript.id = 'mfsPrivateGateScript';
      gateScript.src = ROOT_PREFIX + 'assets/js/mfs-private-gate.js?v=20261120v12';
      document.body.appendChild(gateScript);
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initDOM);
  } else {
    initDOM();
  }
})();
