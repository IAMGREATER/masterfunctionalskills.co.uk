/**
 * MASTER FUNCTIONAL SKILLS — MEMBERSHIP, LOGIN & PROGRESS ENGINE
 * -------------------------------------------------------------
 * Self-contained client-side membership layer for the static MFS site.
 *
 * Responsibilities:
 *   1. Login / account  — stores a lightweight learner profile (name + email)
 *      in localStorage (no server; a real auth/payment backend is a later phase).
 *   2. Premium paywall  — marks a learner as "premium" so gated content unlocks.
 *      Unlock paths: a membership code, a Stripe Payment Link (scaffolded), or
 *      QA override. The FREE tier always keeps the sample content (first 5 cards
 *      per deck + watermarked sample PDFs) so visitors can preview the product.
 *   3. Progress & mastery — records which cards/quizzes a learner has viewed and
 *      mastered, and exposes per-deck progress percentages for a dashboard.
 *
 * API (window.MFSMembership):
 *   init()                -> boot (safe to call repeatedly)
 *   getProfile()          -> { name, email, premium, since } | null
 *   isPremium()           -> boolean
 *   login(name, email)    -> create/update profile
 *   logout()              -> clear profile
 *   unlockWithCode(code)  -> boolean (redeem membership code)
 *   openCheckout()        -> redirect to Stripe Payment Link (if configured)
 *   markViewed(cardId)    -> record a viewed card
 *   markMastered(cardId, on) -> set/clear mastery for a card
 *   isMastered(cardId)    -> boolean
 *   getProgress()         -> { mastered, viewed, total, percent, byDeck }
 *   ui()                  -> render the membership UI shell (login/membership panel)
 *
 * Storage keys: mfs_member_profile, mfs_member_progress
 */
(function () {
  'use strict';

  var PROFILE_KEY = 'mfs_member_profile_v1';
  var PROGRESS_KEY = 'mfs_member_progress_v1';

  // Membership codes that unlock the full deck (used for physical-card owners
  // and internal QA). Rotate/expand via a backend in a later phase.
  var MEMBERSHIP_CODES = ['mfs2026', 'member', 'premium'];

  // Stripe Payment Link (scaffold). Paste the live link from the Stripe dashboard
  // (Master Action Plan → Task 2.1) to activate paid membership checkout.
  var STRIPE_MEMBERSHIP_LINK = '';

  function readJSON(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (e) {
      return fallback;
    }
  }
  function writeJSON(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch (e) {}
  }

  function nowISO() {
    return new Date().toISOString();
  }

  function getProfile() {
    return readJSON(PROFILE_KEY, null);
  }

  function isPremium() {
    var p = getProfile();
    return !!(p && p.premium);
  }

  function login(name, email) {
    var existing = getProfile() || {};
    var profile = {
      name: String(name || '').trim() || 'Learner',
      email: String(email || '').trim().toLowerCase(),
      premium: !!existing.premium,
      since: existing.since || nowISO(),
      updated: nowISO()
    };
    writeJSON(PROFILE_KEY, profile);
    return profile;
  }

  function logout() {
    localStorage.removeItem(PROFILE_KEY);
  }

  function unlockWithCode(code) {
    var clean = String(code || '').trim().toLowerCase();
    if (MEMBERSHIP_CODES.indexOf(clean) === -1) {
      return false;
    }
    var p = getProfile() || {};
    p.premium = true;
    p.since = p.since || nowISO();
    p.unlocked = nowISO();
    writeJSON(PROFILE_KEY, p);
    return true;
  }

  function openCheckout() {
    if (STRIPE_MEMBERSHIP_LINK) {
      var p = getProfile();
      var sep = STRIPE_MEMBERSHIP_LINK.indexOf('?') > -1 ? '&' : '?';
      var url = STRIPE_MEMBERSHIP_LINK + sep;
      if (p && p.email) {
        url += 'prefilled_email=' + encodeURIComponent(p.email) + '&';
      }
      window.location.href = url;
      return true;
    }
    // No live link yet: open the membership page instead.
    window.location.href = 'membership.html';
    return false;
  }

  function getProgressState() {
    return readJSON(PROGRESS_KEY, { viewed: [], mastered: {} });
  }

  function markViewed(cardId) {
    var st = getProgressState();
    if (!st.viewed) st.viewed = [];
    if (st.viewed.indexOf(cardId) === -1) {
      st.viewed.push(cardId);
    }
    writeJSON(PROGRESS_KEY, st);
    return st;
  }

  function markMastered(cardId, on) {
    var st = getProgressState();
    if (!st.mastered) st.mastered = {};
    if (on === false) {
      delete st.mastered[cardId];
    } else {
      st.mastered[cardId] = nowISO();
    }
    writeJSON(PROGRESS_KEY, st);
    return st;
  }

  function isMastered(cardId) {
    var st = getProgressState();
    return !!(st.mastered && st.mastered[cardId]);
  }

  /**
   * Compute progress. `decks` is an optional map of deckKey -> cardId[] to
   * produce per-deck percentages. Returns a plain object.
   */
  function getProgress(decks) {
    var st = getProgressState();
    var masteredCount = st.mastered ? Object.keys(st.mastered).length : 0;
    var viewedCount = st.viewed ? st.viewed.length : 0;
    var byDeck = null;
    var totalCards = 0;
    var totalMastered = 0;
    if (decks) {
      byDeck = {};
      Object.keys(decks).forEach(function (key) {
        var ids = decks[key] || [];
        var mastered = ids.filter(function (id) { return !!(st.mastered && st.mastered[id]); }).length;
        totalCards += ids.length;
        totalMastered += mastered;
        byDeck[key] = {
          total: ids.length,
          mastered: mastered,
          percent: ids.length ? Math.round((mastered / ids.length) * 100) : 0
        };
      });
    }
    var percent = totalCards ? Math.round((totalMastered / totalCards) * 100) : 0;
    return {
      mastered: masteredCount,
      viewed: viewedCount,
      total: totalCards || null,
      percent: percent,
      byDeck: byDeck
    };
  }

  function escapeHtml(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (m) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m];
    });
  }

  window.MFSMembership = {
    init: function () {},
    getProfile: getProfile,
    isPremium: isPremium,
    login: login,
    logout: logout,
    unlockWithCode: unlockWithCode,
    openCheckout: openCheckout,
    markViewed: markViewed,
    markMastered: markMastered,
    isMastered: isMastered,
    getProgress: getProgress,
    escapeHtml: escapeHtml
  };
})();
