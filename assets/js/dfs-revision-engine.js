/**
 * Master Functional Skills (MFS) - Digital Skills Dedicated Revision Engine
 * Handles Dyslexia Tints, Fluency Drills, Auto-Saving Scratchpads & Solution Drawers.
 */

(function () {
  'use strict';

  // --------------------------------------------------------------------------
  // 1. Dyslexia Background Tint & Font Mode System
  // --------------------------------------------------------------------------
  function initTint() {
    const savedTint = localStorage.getItem('mfs_site_tint') || 'cream';
    applyTint(savedTint);

    const savedDyslexia = localStorage.getItem('mfs_dyslexia_mode') === 'true';
    if (savedDyslexia) {
      document.body.classList.add('dyslexia-mode');
    }
    const savedFocus = localStorage.getItem('mfs_focus_mode') === 'true';
    if (savedFocus) {
      document.documentElement.setAttribute('data-focus', 'true');
      document.body.classList.add('focus-mode');
    }
    injectFocusMenuButton();
    applyFocusMode(savedFocus, false);

    // Close menu when clicking outside
    document.addEventListener('click', function (e) {
      const menu = document.getElementById('tintMenu');
      const toggle = document.getElementById('tintToggle');
      if (menu && menu.classList.contains('show') && !menu.contains(e.target) && !toggle.contains(e.target)) {
        menu.classList.remove('show');
      }
    });
  }

  function applyTint(tint) {
    document.documentElement.setAttribute('data-tint', tint);
    document.body.setAttribute('data-tint', tint);
    localStorage.setItem('mfs_site_tint', tint);

    const swatchMap = {
      cream: '#fdfbf7',
      peach: '#fff7ed',
      cool: '#f0f9ff',
      sage: '#f0fdf4',
      none: '#ffffff'
    };

    const labelMap = {
      cream: 'Cream Tint',
      peach: 'Soft Peach',
      cool: 'Cool Mist',
      sage: 'Soft Sage',
      none: 'No Tint'
    };

    const indicator = document.getElementById('tintCurrentSwatch');
    if (indicator) {
      indicator.style.backgroundColor = swatchMap[tint] || '#fdfbf7';
    }

    const label = document.getElementById('tintLabel');
    if (label) {
      label.textContent = labelMap[tint] || 'Cream Tint';
    }

    document.querySelectorAll('.tint-option-btn').forEach(btn => {
      if (btn.getAttribute('data-tint') === tint) {
        btn.classList.add('active');
      } else {
        btn.classList.remove('active');
      }
    });
  }

  window.setSiteTint = function (tint, event) {
    if (event) {
      event.preventDefault();
      event.stopPropagation();
    }
    applyTint(tint);
    const menu = document.getElementById('tintMenu');
    if (menu) menu.classList.remove('show');
  };

  window.toggleTintMenu = function (event) {
    if (event) {
      event.preventDefault();
      event.stopPropagation();
    }
    const menu = document.getElementById('tintMenu');
    if (menu) {
      menu.classList.toggle('show');
    }
  };

  window.toggleDyslexiaMode = function (ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    const isDyslexia = document.body.classList.toggle('dyslexia-mode');
    localStorage.setItem('mfs_dyslexia_mode', isDyslexia ? 'true' : 'false');
    const btn = document.getElementById('dyslexiaToggle');
    if (btn) btn.classList.toggle('active', isDyslexia);
  };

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

  window.toggleFocusMode = function (ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    var isOn = document.documentElement.getAttribute('data-focus') === 'true' || document.body.classList.contains('focus-mode');
    applyFocusMode(!isOn, true);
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
    if (anchor && anchor.parentNode === menu) menu.insertBefore(btn, anchor);
    else menu.appendChild(btn);
  }

  if (typeof window.openGlobalSearch !== 'function') {
    window.openGlobalSearch = function (ev) {
      if (ev && ev.stopPropagation) ev.stopPropagation();
      if (window.MfsSearch && typeof window.MfsSearch.open === 'function') {
        window.MfsSearch.open();
        return;
      }
      var dfsRoot = (document.querySelector('script[src*="dfs-revision-engine.js"]') || {}).src || '';
      var root = window.location.pathname.includes('/digital-skills/') ? '../../' : '';
      var sc = document.createElement('script');
      sc.id = 'mfsSearchScript';
      sc.src = root + 'assets/js/mfs-search.js?v=20261120v12';
      sc.onload = function () {
        if (window.MfsSearch && typeof window.MfsSearch.open === 'function') window.MfsSearch.open();
      };
      document.head.appendChild(sc);
    };
  }

  if (typeof window.toggleTheme !== 'function') {
    window.toggleTheme = function (ev) {
      if (ev && ev.stopPropagation) ev.stopPropagation();
      var current = document.documentElement.getAttribute('data-theme') || 'digital';
      var orig = document.documentElement.getAttribute('data-orig-theme') || (current === 'emerald' ? 'digital' : current);
      if (!document.documentElement.getAttribute('data-orig-theme')) {
        document.documentElement.setAttribute('data-orig-theme', orig);
      }
      var next = (current === 'emerald') ? orig : 'emerald';
      document.documentElement.setAttribute('data-theme', next);
      var lbl = document.getElementById('themeLabel');
      if (lbl) lbl.textContent = next === 'emerald' ? 'Emerald' : (next.charAt(0).toUpperCase() + next.slice(1));
    };
  }

  // --------------------------------------------------------------------------
  // 2. Interactive Fluency Drill Evaluator
  // --------------------------------------------------------------------------
  window.checkDrill = function (btn, isCorrect, feedbackId) {
    const parentContainer = btn.closest('.dfs-drill-options');
    if (!parentContainer) return;

    // Prevent repeated clicking
    const allButtons = parentContainer.querySelectorAll('.dfs-drill-opt-btn');
    allButtons.forEach(b => {
      b.disabled = true;
      b.style.cursor = 'default';
    });

    const feedbackBox = document.getElementById(feedbackId);

    if (isCorrect) {
      btn.classList.add('correct');
      if (feedbackBox) {
        feedbackBox.className = 'dfs-drill-feedback show correct';
        feedbackBox.innerHTML = `<strong><i class="fa-solid fa-circle-check"></i> Correct!</strong> ` + feedbackBox.getAttribute('data-explanation');
      }
    } else {
      btn.classList.add('incorrect');
      // Highlight the correct answer for clarity
      allButtons.forEach(b => {
        if (b.getAttribute('data-correct') === 'true') {
          b.classList.add('correct');
        }
      });
      if (feedbackBox) {
        feedbackBox.className = 'dfs-drill-feedback show incorrect';
        feedbackBox.innerHTML = `<strong><i class="fa-solid fa-circle-xmark"></i> Not quite.</strong> ` + feedbackBox.getAttribute('data-explanation');
      }
    }
  };

  // --------------------------------------------------------------------------
  // 3. Auto-Saving Learner Scratchpad (localStorage)
  // --------------------------------------------------------------------------
  function initScratchpads() {
    const pads = document.querySelectorAll('.dfs-scratchpad-area');
    pads.forEach(pad => {
      const storageKey = pad.getAttribute('data-storage-key') || 'dfs_scratch_' + window.location.pathname;
      const statusIndicator = pad.closest('.dfs-scratchpad-wrap')?.querySelector('.dfs-autosave-status');

      // Restore saved content
      const savedText = localStorage.getItem(storageKey);
      if (savedText) {
        pad.value = savedText;
      }

      // Auto-save on typing (debounced)
      let debounceTimer;
      pad.addEventListener('input', function () {
        if (statusIndicator) {
          statusIndicator.innerHTML = '<i class="fa-solid fa-spinner fa-spin" style="color:#d97706;"></i> Saving...';
        }
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(function () {
          localStorage.setItem(storageKey, pad.value);
          if (statusIndicator) {
            statusIndicator.innerHTML = '<i class="fa-solid fa-circle-check" style="color:#10b981;"></i> Saved in browser';
          }
        }, 500);
      });
    });
  }

  // --------------------------------------------------------------------------
  // 4. Model Solution & Mark Scheme Drawer Toggle
  // --------------------------------------------------------------------------
  window.toggleSolutionDrawer = function (drawerId, btnId) {
    const drawer = document.getElementById(drawerId);
    const btn = document.getElementById(btnId);
    if (!drawer) return;

    drawer.classList.toggle('open');
    const isOpen = drawer.classList.contains('open');

    if (btn) {
      if (isOpen) {
        btn.innerHTML = '<i class="fa-solid fa-chevron-up"></i> Hide Model Solution & Marking Criteria';
        btn.style.background = '#334155';
      } else {
        btn.innerHTML = '<i class="fa-solid fa-chevron-down"></i> View Accredited Model Solution & Mark Scheme';
        btn.style.background = '#0f172a';
      }
    }
  };

  // --------------------------------------------------------------------------
  // Initialize on DOM Ready
  // --------------------------------------------------------------------------
  document.addEventListener('DOMContentLoaded', function () {
    initTint();
    initScratchpads();
  });
})();
