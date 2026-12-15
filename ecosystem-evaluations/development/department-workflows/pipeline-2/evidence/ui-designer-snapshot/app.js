(() => {
  'use strict';

  const SVG_NS = 'http://www.w3.org/2000/svg';

  const WINGS = {
    courtyard: {
      id: 'courtyard',
      code: 'Wing 01 / Ground Level',
      name: 'Courtyard Pavilion',
      area: '68 m²',
      maxGuests: 2,
      nightlyRate: 620,
      orientation: 'East Courtyard Axis',
      materials: 'Hinoki cypress, river stone, lime plaster',
      summary:
        'Single-level residence wrapping an enclosed gravel courtyard with deep engawa eaves, cedar soaking bath, and acoustic shoji partitions.',
      plateCaption: 'PLAN 01 — COURTYARD PAVILION (68 m²)'
    },
    cedar: {
      id: 'cedar',
      code: 'Wing 02 / Upper Gallery',
      name: 'Cedar Loft',
      area: '112 m²',
      maxGuests: 4,
      nightlyRate: 880,
      orientation: 'West Cedar Canopy',
      materials: 'Charred cedar, blackened steel, white oak stair',
      summary:
        'Two-bay double-height timber residence with a mezzanine sleeping gallery, cantilevered oak stair, and sheltered west cedar terrace.',
      plateCaption: 'PLAN 02 — CEDAR LOFT (112 m²)'
    },
    garden: {
      id: 'garden',
      code: 'Wing 03 / South Corner',
      name: 'Garden Study',
      area: '54 m²',
      maxGuests: 2,
      nightlyRate: 540,
      orientation: 'South Moss Border',
      materials: 'Washi screens, woven tatami, honed basalt',
      summary:
        'Compact contemplative corner studio featuring a tatami reading alcove, tea preparation counter, and direct threshold onto the moss border.',
      plateCaption: 'PLAN 03 — GARDEN STUDY (54 m²)'
    }
  };

  const currencyFormatter = new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    maximumFractionDigits: 0
  });

  const dateFormatter = new Intl.DateTimeFormat('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  });

  function svgEl(tag, attrs) {
    const node = document.createElementNS(SVG_NS, tag);
    for (const [key, value] of Object.entries(attrs)) {
      node.setAttribute(key, String(value));
    }
    return node;
  }

  function buildWingSvg(wing) {
    const titleId = `plate-title-${wing.id}`;
    const svg = svgEl('svg', {
      class: 'wing-svg',
      viewBox: '0 0 520 320',
      role: 'img',
      'aria-labelledby': titleId
    });

    const title = svgEl('title', { id: titleId });
    title.textContent = `${wing.name} Architectural Floor Plan`;
    svg.appendChild(title);

    svg.appendChild(svgEl('rect', { width: 520, height: 320, fill: '#101110' }));

    if (wing.id === 'courtyard') {
      svg.appendChild(svgEl('rect', { x: 44, y: 40, width: 432, height: 240, fill: '#151715', stroke: '#F5F4EF', 'stroke-width': 1.5 }));
      svg.appendChild(svgEl('rect', { x: 190, y: 96, width: 140, height: 128, fill: '#101110', stroke: '#B9E78A', 'stroke-width': 1.5 }));
      svg.appendChild(svgEl('circle', { cx: 260, cy: 160, r: 26, fill: 'none', stroke: '#B9E78A', 'stroke-opacity': 0.7, 'stroke-width': 1 }));
      svg.appendChild(svgEl('circle', { cx: 260, cy: 160, r: 42, fill: 'none', stroke: '#B9E78A', 'stroke-opacity': 0.35, 'stroke-width': 1, 'stroke-dasharray': '4 4' }));
      svg.appendChild(svgEl('line', { x1: 44, y1: 156, x2: 190, y2: 156, stroke: '#737773', 'stroke-width': 1 }));
      svg.appendChild(svgEl('line', { x1: 330, y1: 156, x2: 476, y2: 156, stroke: '#737773', 'stroke-width': 1 }));
      svg.appendChild(svgEl('rect', { x: 64, y: 60, width: 106, height: 76, fill: 'none', stroke: '#F5F4EF', 'stroke-opacity': 0.55, 'stroke-width': 1 }));
      svg.appendChild(svgEl('rect', { x: 350, y: 176, width: 106, height: 84, fill: 'none', stroke: '#F5F4EF', 'stroke-opacity': 0.55, 'stroke-width': 1 }));
    } else if (wing.id === 'cedar') {
      svg.appendChild(svgEl('rect', { x: 44, y: 36, width: 432, height: 244, fill: '#151715', stroke: '#F5F4EF', 'stroke-width': 1.5 }));
      // Double-height west bay & mezzanine
      svg.appendChild(svgEl('rect', { x: 44, y: 36, width: 224, height: 244, fill: '#181B18', stroke: '#F5F4EF', 'stroke-width': 1.25 }));
      svg.appendChild(svgEl('rect', { x: 268, y: 36, width: 208, height: 152, fill: '#101110', stroke: '#B9E78A', 'stroke-width': 1.25 }));
      // Cantilevered stair treads
      for (let i = 0; i < 6; i += 1) {
        svg.appendChild(svgEl('line', {
          x1: 284 + i * 16,
          y1: 196,
          x2: 284 + i * 16,
          y2: 256,
          stroke: '#B9E78A',
          'stroke-opacity': 0.8,
          'stroke-width': 1.25
        }));
      }
      // West cedar deck louver lines
      for (let y = 58; y <= 258; y += 22) {
        svg.appendChild(svgEl('line', { x1: 24, y1: y, x2: 44, y2: y, stroke: '#737773', 'stroke-width': 1 }));
      }
      svg.appendChild(svgEl('rect', { x: 74, y: 74, width: 156, height: 96, fill: 'none', stroke: '#F5F4EF', 'stroke-opacity': 0.55, 'stroke-width': 1 }));
    } else {
      // Garden Study
      svg.appendChild(svgEl('rect', { x: 64, y: 52, width: 344, height: 214, fill: '#151715', stroke: '#F5F4EF', 'stroke-width': 1.5 }));
      // Tatami grid modules
      svg.appendChild(svgEl('rect', { x: 86, y: 74, width: 136, height: 84, fill: 'none', stroke: '#F5F4EF', 'stroke-opacity': 0.65, 'stroke-width': 1 }));
      svg.appendChild(svgEl('rect', { x: 86, y: 158, width: 136, height: 84, fill: 'none', stroke: '#F5F4EF', 'stroke-opacity': 0.65, 'stroke-width': 1 }));
      svg.appendChild(svgEl('rect', { x: 222, y: 74, width: 162, height: 168, fill: '#181C17', stroke: '#737773', 'stroke-width': 1 }));
      // Moss border & stepping stones
      svg.appendChild(svgEl('rect', { x: 408, y: 52, width: 68, height: 214, fill: '#101110', stroke: '#B9E78A', 'stroke-width': 1.25 }));
      svg.appendChild(svgEl('circle', { cx: 442, cy: 96, r: 10, fill: '#B9E78A', 'fill-opacity': 0.75 }));
      svg.appendChild(svgEl('circle', { cx: 438, cy: 148, r: 12, fill: '#B9E78A', 'fill-opacity': 0.55 }));
      svg.appendChild(svgEl('circle', { cx: 446, cy: 204, r: 9, fill: '#B9E78A', 'fill-opacity': 0.4 }));
    }

    const label = svgEl('text', {
      x: 58,
      y: 298,
      fill: '#B8BDB7',
      'font-family': 'Inter, sans-serif',
      'font-size': 11
    });
    label.textContent = wing.plateCaption;
    svg.appendChild(label);

    return svg;
  }

  function toLocalIsoDate(date) {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
  }

  function addDays(date, days) {
    const copy = new Date(date.getFullYear(), date.getMonth(), date.getDate() + days);
    return copy;
  }

  function parseIsoDate(iso) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(iso)) {
      return null;
    }
    const [y, m, d] = iso.split('-').map(Number);
    const parsed = new Date(y, m - 1, d);
    if (
      parsed.getFullYear() !== y ||
      parsed.getMonth() !== m - 1 ||
      parsed.getDate() !== d
    ) {
      return null;
    }
    return parsed;
  }

  function diffNights(checkInStr, checkOutStr) {
    const start = parseIsoDate(checkInStr);
    const end = parseIsoDate(checkOutStr);
    if (!start || !end) {
      return 0;
    }
    const msPerDay = 86400000;
    const utcStart = Date.UTC(start.getFullYear(), start.getMonth(), start.getDate());
    const utcEnd = Date.UTC(end.getFullYear(), end.getMonth(), end.getDate());
    return Math.round((utcEnd - utcStart) / msPerDay);
  }

  function init() {
    // 1. Mobile Nav Drawer
    const navToggle = document.getElementById('nav-toggle');
    const drawer = document.getElementById('mobile-drawer');
    const drawerClose = document.getElementById('drawer-close');
    const backdrop = document.getElementById('drawer-backdrop');
    const drawerLinks = Array.from(document.querySelectorAll('.mobile-drawer__link'));
    let isDrawerOpen = false;

    function openDrawer() {
      if (!drawer || !backdrop || !navToggle) return;
      isDrawerOpen = true;
      drawer.hidden = false;
      backdrop.hidden = false;
      drawer.setAttribute('aria-hidden', 'false');
      navToggle.setAttribute('aria-expanded', 'true');
      if (drawerClose) {
        drawerClose.focus();
      }
    }

    function closeDrawer(restoreFocus) {
      if (!drawer || !backdrop || !navToggle || !isDrawerOpen) return;
      isDrawerOpen = false;
      drawer.hidden = true;
      backdrop.hidden = true;
      drawer.setAttribute('aria-hidden', 'true');
      navToggle.setAttribute('aria-expanded', 'false');
      if (restoreFocus) {
        navToggle.focus();
      }
    }

    if (navToggle) {
      navToggle.addEventListener('click', () => {
        if (isDrawerOpen) {
          closeDrawer(true);
        } else {
          openDrawer();
        }
      });
    }

    if (drawerClose) {
      drawerClose.addEventListener('click', () => closeDrawer(true));
    }

    if (backdrop) {
      backdrop.addEventListener('click', () => closeDrawer(true));
    }

    drawerLinks.forEach((link) => {
      link.addEventListener('click', () => closeDrawer(false));
    });

    document.addEventListener('keydown', (event) => {
      if (!isDrawerOpen) return;
      if (event.key === 'Escape') {
        event.preventDefault();
        closeDrawer(true);
        return;
      }
      if (event.key === 'Tab' && drawer) {
        const focusables = [drawerClose, ...drawerLinks].filter(Boolean);
        if (focusables.length === 0) return;
        const first = focusables[0];
        const last = focusables[focusables.length - 1];
        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault();
          last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault();
          first.focus();
        }
      }
    });

    const desktopMedia = window.matchMedia('(min-width: 48rem)');
    desktopMedia.addEventListener('change', (event) => {
      if (event.matches && isDrawerOpen) {
        closeDrawer(false);
      }
    });

    // 2. Wing Switcher + Inquiry Sync
    const wingTabs = Array.from(document.querySelectorAll('.wing-tab'));
    const wingDetailPanel = document.getElementById('wing-detail-panel');
    const wingPlateContainer = document.getElementById('wing-plate-container');
    const wingCodeEl = document.getElementById('wing-code');
    const wingNameEl = document.getElementById('wing-name');
    const wingSummaryEl = document.getElementById('wing-summary');
    const specAreaEl = document.getElementById('spec-area');
    const specCapacityEl = document.getElementById('spec-capacity');
    const specOrientationEl = document.getElementById('spec-orientation');
    const specMaterialsEl = document.getElementById('spec-materials');
    const specRateEl = document.getElementById('spec-rate');
    const selectWingBtn = document.getElementById('select-wing-for-inquiry');
    const syncStatusEl = document.getElementById('wing-sync-status');

    // Form elements
    const form = document.getElementById('inquiry-form');
    const receipt = document.getElementById('inquiry-receipt');
    const receiptList = document.getElementById('receipt-list');
    const errorSummary = document.getElementById('form-error-summary');
    const errorSummaryList = document.getElementById('form-error-summary-list');

    const guestNameInput = document.getElementById('guest-name');
    const guestEmailInput = document.getElementById('guest-email');
    const wingSelect = document.getElementById('wing-select');
    const guestCountInput = document.getElementById('guest-count');
    const guestCountHint = document.getElementById('guest-count-hint');
    const checkInInput = document.getElementById('check-in');
    const checkOutInput = document.getElementById('check-out');
    const notesInput = document.getElementById('stay-notes');

    const submitBtn = document.getElementById('submit-inquiry');
    const submitLabel = document.getElementById('submit-label');
    const editInquiryBtn = document.getElementById('edit-inquiry-btn');
    const newInquiryBtn = document.getElementById('new-inquiry-btn');

    const estimateWingLabel = document.getElementById('estimate-wing-label');
    const estimateAmountEl = document.getElementById('estimate-amount');
    const estimateBreakdownEl = document.getElementById('estimate-breakdown');

    let activeWingId = 'courtyard';
    let isSubmitting = false;
    let submissionCounter = 104;
    const touchedFields = new Set();

    const today = new Date();
    const todayIso = toLocalIsoDate(today);
    const defaultCheckInIso = toLocalIsoDate(addDays(today, 14));
    const defaultCheckOutIso = toLocalIsoDate(addDays(today, 17));

    function setDefaultDates() {
      if (checkInInput) {
        checkInInput.min = todayIso;
        checkInInput.value = defaultCheckInIso;
      }
      if (checkOutInput) {
        checkOutInput.min = toLocalIsoDate(addDays(today, 1));
        checkOutInput.value = defaultCheckOutIso;
      }
    }

    setDefaultDates();

    function getFieldErrorElement(input) {
      if (!input) return null;
      return document.getElementById(`${input.id}-error`);
    }

    function setFieldError(input, message) {
      if (!input) return;
      const errEl = getFieldErrorElement(input);
      if (message) {
        input.setAttribute('aria-invalid', 'true');
        if (input === guestCountInput && guestCountHint && errEl) {
          input.setAttribute('aria-describedby', `${guestCountHint.id} ${errEl.id}`);
        } else if (errEl) {
          input.setAttribute('aria-describedby', errEl.id);
        }
        if (errEl) {
          errEl.textContent = message;
          errEl.hidden = false;
        }
      } else {
        input.removeAttribute('aria-invalid');
        if (input === guestCountInput && guestCountHint) {
          input.setAttribute('aria-describedby', guestCountHint.id);
        } else {
          input.removeAttribute('aria-describedby');
        }
        if (errEl) {
          errEl.textContent = '';
          errEl.hidden = true;
        }
      }
    }

    function validateField(input) {
      if (!input) return '';
      const wing = WINGS[activeWingId] || WINGS.courtyard;

      if (input === guestNameInput) {
        const val = input.value.trim();
        if (!val) return 'Enter your full name.';
        if (val.length < 2) return 'Enter at least 2 characters for your full name.';
        return '';
      }

      if (input === guestEmailInput) {
        const val = input.value.trim();
        if (!val) return 'Enter an email address for your simulation receipt.';
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val)) {
          return 'Enter a valid email address, such as guest@example.invalid.';
        }
        return '';
      }

      if (input === guestCountInput) {
        const raw = input.value.trim();
        if (!raw) return `Enter guest count between 1 and ${wing.maxGuests}.`;
        const count = Number(raw);
        if (!Number.isInteger(count) || count < 1) {
          return 'Guest count must be at least 1.';
        }
        if (count > wing.maxGuests) {
          const altText = wing.id === 'cedar' ? '' : ' or switch to Cedar Loft (max 4)';
          return `${wing.name} accommodates up to ${wing.maxGuests} guests. Reduce guests to ${wing.maxGuests}${altText}.`;
        }
        return '';
      }

      if (input === checkInInput) {
        const val = input.value.trim();
        if (!val) return 'Choose a check-in date.';
        if (!parseIsoDate(val)) return 'Enter a valid check-in date.';
        if (val < todayIso) return 'Check-in date cannot be in the past.';
        return '';
      }

      if (input === checkOutInput) {
        const val = input.value.trim();
        if (!val) return 'Choose a check-out date.';
        if (!parseIsoDate(val)) return 'Enter a valid check-out date.';
        const nights = diffNights(checkInInput ? checkInInput.value : '', val);
        if (checkInInput && checkInInput.value && nights <= 0) {
          return 'Check-out date must be at least 1 night after check-in.';
        }
        if (nights > 30) {
          return 'Simulation inquiries support stays up to 30 nights.';
        }
        return '';
      }

      return '';
    }

    function updateEstimate() {
      const wing = WINGS[activeWingId] || WINGS.courtyard;
      const nights = diffNights(
        checkInInput ? checkInInput.value : '',
        checkOutInput ? checkOutInput.value : ''
      );

      if (estimateWingLabel) {
        estimateWingLabel.textContent = wing.name;
      }

      if (nights > 0 && nights <= 30) {
        const total = nights * wing.nightlyRate;
        const nightUnit = nights === 1 ? 'night' : 'nights';
        if (estimateAmountEl) {
          estimateAmountEl.textContent = currencyFormatter.format(total);
        }
        if (estimateBreakdownEl) {
          estimateBreakdownEl.textContent = `${nights} ${nightUnit} × ${currencyFormatter.format(wing.nightlyRate)} simulated rate · Max ${wing.maxGuests} guests`;
        }
      } else {
        if (estimateAmountEl) {
          estimateAmountEl.textContent = 'Select valid dates';
        }
        if (estimateBreakdownEl) {
          estimateBreakdownEl.textContent = `Simulated base rate: ${currencyFormatter.format(wing.nightlyRate)} / night · Max ${wing.maxGuests} guests`;
        }
      }
    }

    function updateGuestLimitUi() {
      const wing = WINGS[activeWingId] || WINGS.courtyard;
      if (guestCountInput) {
        guestCountInput.max = String(wing.maxGuests);
      }
      if (guestCountHint) {
        guestCountHint.textContent = `Current wing limit: up to ${wing.maxGuests} guests.`;
      }
      // Enforce immediate capacity feedback whenever switching wings
      if (guestCountInput) {
        const currentCount = Number(guestCountInput.value);
        if (guestCountInput.value.trim() !== '' && currentCount > wing.maxGuests) {
          touchedFields.add(guestCountInput);
          setFieldError(guestCountInput, validateField(guestCountInput));
        } else if (guestCountInput.getAttribute('aria-invalid') === 'true' || touchedFields.has(guestCountInput)) {
          setFieldError(guestCountInput, validateField(guestCountInput));
        }
      }
    }

    function renderWing(wingId, syncFormSelect) {
      const wing = WINGS[wingId] || WINGS.courtyard;
      activeWingId = wing.id;

      wingTabs.forEach((tab) => {
        const selected = tab.dataset.wingId === wing.id;
        tab.classList.toggle('is-active', selected);
        tab.setAttribute('aria-selected', selected ? 'true' : 'false');
        tab.tabIndex = selected ? 0 : -1;
        if (selected && wingDetailPanel) {
          wingDetailPanel.setAttribute('aria-labelledby', tab.id);
        }
      });

      if (wingPlateContainer) {
        wingPlateContainer.replaceChildren(buildWingSvg(wing));
      }
      if (wingCodeEl) wingCodeEl.textContent = wing.code;
      if (wingNameEl) wingNameEl.textContent = wing.name;
      if (wingSummaryEl) wingSummaryEl.textContent = wing.summary;
      if (specAreaEl) specAreaEl.textContent = wing.area;
      if (specCapacityEl) specCapacityEl.textContent = `${wing.maxGuests} guests`;
      if (specOrientationEl) specOrientationEl.textContent = wing.orientation;
      if (specMaterialsEl) specMaterialsEl.textContent = wing.materials;
      if (specRateEl) {
        specRateEl.textContent = `${currencyFormatter.format(wing.nightlyRate)} / night (mock)`;
      }
      if (selectWingBtn) {
        selectWingBtn.textContent = `Select ${wing.name} for Inquiry`;
      }
      if (syncStatusEl) {
        syncStatusEl.textContent = `${wing.name} synced with inquiry form`;
      }

      if (syncFormSelect && wingSelect && wingSelect.value !== wing.id) {
        wingSelect.value = wing.id;
      }

      updateGuestLimitUi();
      updateEstimate();
    }

    wingTabs.forEach((tab, index) => {
      tab.addEventListener('click', () => {
        renderWing(tab.dataset.wingId, true);
      });

      tab.addEventListener('keydown', (event) => {
        let nextIndex = null;
        if (event.key === 'ArrowDown' || event.key === 'ArrowRight') {
          nextIndex = (index + 1) % wingTabs.length;
        } else if (event.key === 'ArrowUp' || event.key === 'ArrowLeft') {
          nextIndex = (index - 1 + wingTabs.length) % wingTabs.length;
        } else if (event.key === 'Home') {
          nextIndex = 0;
        } else if (event.key === 'End') {
          nextIndex = wingTabs.length - 1;
        }

        if (nextIndex !== null) {
          event.preventDefault();
          const targetTab = wingTabs[nextIndex];
          renderWing(targetTab.dataset.wingId, true);
          targetTab.focus();
        }
      });
    });

    if (selectWingBtn) {
      selectWingBtn.addEventListener('click', () => {
        renderWing(activeWingId, true);
        const inquirySection = document.getElementById('inquiry');
        if (inquirySection) {
          const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
          inquirySection.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth', block: 'start' });
        }
        if (receipt && !receipt.hidden && form) {
          receipt.hidden = true;
          form.hidden = false;
        }
        if (guestCountInput && guestCountInput.getAttribute('aria-invalid') === 'true') {
          guestCountInput.focus({ preventScroll: true });
        } else if (guestNameInput) {
          guestNameInput.focus({ preventScroll: true });
        }
      });
    }

    if (wingSelect) {
      wingSelect.addEventListener('change', () => {
        renderWing(wingSelect.value, false);
        refreshErrorSummaryIfVisible();
      });
    }

    const validatedFields = [
      guestNameInput,
      guestEmailInput,
      guestCountInput,
      checkInInput,
      checkOutInput
    ].filter(Boolean);

    function refreshErrorSummaryIfVisible() {
      if (!errorSummary || errorSummary.hidden) return;
      const errors = collectErrors();
      renderErrorSummary(errors);
    }

    function collectErrors() {
      const labels = new Map([
        [guestNameInput, 'Full Name'],
        [guestEmailInput, 'Email Address'],
        [guestCountInput, 'Guests'],
        [checkInInput, 'Check-in Date'],
        [checkOutInput, 'Check-out Date']
      ]);
      const errors = [];
      validatedFields.forEach((field) => {
        const message = validateField(field);
        if (message) {
          errors.push({ field, label: labels.get(field) || 'Field', message });
        }
      });
      return errors;
    }

    function renderErrorSummary(errors) {
      if (!errorSummary || !errorSummaryList) return;
      if (errors.length === 0) {
        errorSummary.hidden = true;
        errorSummaryList.replaceChildren();
        return;
      }

      const items = errors.map(({ field, label, message }) => {
        const li = document.createElement('li');
        const link = document.createElement('a');
        link.className = 'form-error-summary__link';
        link.href = `#${field.id}`;
        link.textContent = `${label}: ${message}`;
        link.addEventListener('click', (event) => {
          event.preventDefault();
          field.focus();
        });
        li.appendChild(link);
        return li;
      });

      errorSummaryList.replaceChildren(...items);
      errorSummary.hidden = false;
    }

    validatedFields.forEach((field) => {
      field.addEventListener('blur', () => {
        if (field.value.trim() !== '' || touchedFields.has(field)) {
          touchedFields.add(field);
          setFieldError(field, validateField(field));
        }
      });

      field.addEventListener('input', () => {
        if (field === checkInInput || field === checkOutInput) {
          if (checkInInput && checkOutInput && checkInInput.value) {
            const parsedIn = parseIsoDate(checkInInput.value);
            if (parsedIn) {
              checkOutInput.min = toLocalIsoDate(addDays(parsedIn, 1));
            }
          }
          updateEstimate();
        }
        if (field === guestCountInput) {
          updateEstimate();
        }

        if (field.getAttribute('aria-invalid') === 'true') {
          setFieldError(field, validateField(field));
          if (field === checkInInput && checkOutInput && checkOutInput.getAttribute('aria-invalid') === 'true') {
            setFieldError(checkOutInput, validateField(checkOutInput));
          }
          refreshErrorSummaryIfVisible();
        }
      });
    });

    function formatDisplayDate(iso) {
      const parsed = parseIsoDate(iso);
      return parsed ? dateFormatter.format(parsed) : iso;
    }

    function renderReceipt(data) {
      if (!receiptList || !receipt || !form) return;

      const rows = [
        ['Simulation Reference', data.referenceId],
        ['Preferred Wing', `${data.wing.name} (${data.wing.area}, max ${data.wing.maxGuests} guests)`],
        ['Guest Name', data.guestName],
        ['Email Address', data.guestEmail],
        ['Stay Window', `${formatDisplayDate(data.checkIn)} — ${formatDisplayDate(data.checkOut)} (${data.nights} ${data.nights === 1 ? 'night' : 'nights'})`],
        ['Party Size', `${data.guests} ${data.guests === 1 ? 'guest' : 'guests'}`],
        ['Simulated Estimate', `${currencyFormatter.format(data.total)} (mock non-binding)`]
      ];

      if (data.notes) {
        rows.push(['Arrival Notes', data.notes]);
      }

      const rowNodes = rows.map(([term, value]) => {
        const wrapper = document.createElement('div');
        wrapper.className = 'receipt-list__row';
        const dt = document.createElement('dt');
        dt.textContent = term;
        const dd = document.createElement('dd');
        dd.textContent = value;
        wrapper.append(dt, dd);
        return wrapper;
      });

      receiptList.replaceChildren(...rowNodes);
      form.hidden = true;
      receipt.hidden = false;
      receipt.focus();
    }

    if (form) {
      form.addEventListener('submit', (event) => {
        event.preventDefault();
        if (isSubmitting) return;

        const errors = [];
        validatedFields.forEach((field) => {
          touchedFields.add(field);
          const message = validateField(field);
          setFieldError(field, message);
          if (message) {
            errors.push({ field, message });
          }
        });

        if (errors.length > 0) {
          const summaryErrors = collectErrors();
          renderErrorSummary(summaryErrors);
          errors[0].field.focus();
          return;
        }

        renderErrorSummary([]);
        isSubmitting = true;
        form.setAttribute('aria-busy', 'true');
        if (submitBtn) {
          submitBtn.disabled = true;
          submitBtn.setAttribute('aria-busy', 'true');
          submitBtn.classList.add('is-loading');
        }
        if (submitLabel) {
          submitLabel.textContent = 'Preparing Simulation Receipt…';
        }

        const wing = WINGS[activeWingId] || WINGS.courtyard;
        const checkIn = checkInInput ? checkInInput.value : '';
        const checkOut = checkOutInput ? checkOutInput.value : '';
        const nights = diffNights(checkIn, checkOut);
        const guests = Number(guestCountInput ? guestCountInput.value : 1);
        const guestName = guestNameInput ? guestNameInput.value.trim() : '';
        const guestEmail = guestEmailInput ? guestEmailInput.value.trim() : '';
        const notes = notesInput ? notesInput.value.trim() : '';

        window.setTimeout(() => {
          submissionCounter += 1;
          isSubmitting = false;
          form.removeAttribute('aria-busy');
          if (submitBtn) {
            submitBtn.disabled = false;
            submitBtn.removeAttribute('aria-busy');
            submitBtn.classList.remove('is-loading');
          }
          if (submitLabel) {
            submitLabel.textContent = 'Preview Inquiry Receipt';
          }

          renderReceipt({
            referenceId: `SIM-KH-${submissionCounter}`,
            wing,
            guestName,
            guestEmail,
            checkIn,
            checkOut,
            nights,
            guests,
            total: nights * wing.nightlyRate,
            notes
          });
        }, 400);
      });
    }

    if (editInquiryBtn) {
      editInquiryBtn.addEventListener('click', () => {
        if (!receipt || !form) return;
        receipt.hidden = true;
        form.hidden = false;
        if (guestNameInput) {
          guestNameInput.focus();
        }
      });
    }

    if (newInquiryBtn) {
      newInquiryBtn.addEventListener('click', () => {
        if (!receipt || !form) return;
        form.reset();
        setDefaultDates();
        if (guestCountInput) {
          guestCountInput.value = '2';
        }
        touchedFields.clear();
        validatedFields.forEach((field) => setFieldError(field, ''));
        renderErrorSummary([]);
        renderWing('courtyard', true);
        receipt.hidden = true;
        form.hidden = false;
        if (guestNameInput) {
          guestNameInput.focus();
        }
      });
    }

    // Initial render
    renderWing('courtyard', true);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
