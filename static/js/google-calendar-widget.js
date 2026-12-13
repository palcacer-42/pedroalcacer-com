(function () {
  const el = document.getElementById('google-calendar-widget');
  if (!el) return;
  const calendarId = el.dataset.calendarId;
  const apiKey = el.dataset.apiKey;
  const endpoint = el.dataset.endpoint;

  function showMessage(msg, cls = 'gc-loading') {
    el.innerHTML = `<div class="${cls}">${msg}</div>`;
  }

  // ── Date handling ────────────────────────────────────────────────────────
  // All-day events arrive as YYYY-MM-DD. `new Date('YYYY-MM-DD')` parses that
  // string as UTC midnight, which the browser then renders as 01:00 or 02:00 in
  // Berlin — the fake time that used to show up next to all-day events. Build
  // the date in local time instead and remember that the event is all-day.
  function parseAllDay(s) {
    const p = String(s).split('-').map(Number);
    return new Date(p[0], (p[1] || 1) - 1, p[2] || 1);
  }

  // Accepts either a Google Calendar `start` object ({date} / {dateTime}) or a
  // plain string (as returned by the serverless endpoint).
  function parseStart(start) {
    if (!start) return { date: null, allDay: false };
    if (typeof start === 'string') {
      if (/^\d{4}-\d{2}-\d{2}$/.test(start)) return { date: parseAllDay(start), allDay: true };
      return { date: new Date(start), allDay: false };
    }
    if (start.date) return { date: parseAllDay(start.date), allDay: true };
    if (start.dateTime) return { date: new Date(start.dateTime), allDay: false };
    return { date: null, allDay: false };
  }

  function dateLines(when, withYear) {
    if (!when || !when.date) return { line1: '', line2: '' };
    const opts = { weekday: 'short', month: 'short', day: 'numeric' };
    if (withYear) opts.year = 'numeric';
    return {
      line1: new Intl.DateTimeFormat(undefined, opts).format(when.date),
      // All-day events have no time: print nothing rather than a made-up hour.
      line2: when.allDay
        ? ''
        : new Intl.DateTimeFormat(undefined, { hour: '2-digit', minute: '2-digit' }).format(when.date)
    };
  }

  // ── Links ────────────────────────────────────────────────────────────────
  // Prefer the event's own link (website / box office) found in the description.
  // Never fall back to the generic Google Calendar htmlLink: it told the visitor
  // nothing and made "More info" point at Google instead of the concert.
  function eventUrl(ev) {
    if (!ev) return '';
    return (ev.description && findFirstUrl(ev.description)) || ev.url || '';
  }

  // Turn bare http(s)/www URLs inside plain text into real links.
  function linkifyText(text) {
    const re = /((?:https?:\/\/|www\.)[^\s<>"')]+)/gi;
    let out = '';
    let last = 0;
    let m;
    while ((m = re.exec(text)) !== null) {
      const raw = m[1];
      let href = raw.replace(/[.,;:)\]}]+$/, '');
      if (/^www\./i.test(href)) href = 'https://' + href;
      out += escapeHtml(text.slice(last, m.index));
      out += `<a href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(href)}</a>`;
      last = m.index + raw.length;
    }
    return out + escapeHtml(text.slice(last));
  }

  function describe(ev) {
    return ev.description ? linkifyText(ev.description).replace(/\n/g, '<br>') : '';
  }

  // If a serverless endpoint is provided, use it (no API keys needed client-side)
  if (endpoint) {
    fetch(endpoint).then(resp => {
      if (!resp.ok) throw new Error('Network response not ok');
      return resp.json();
    }).then(data => {
      if (!data || data.length === 0) {
        showMessage('No upcoming concerts.', 'gc-empty');
        return;
      }
      const ul = document.createElement('ul');
      ul.className = 'gc-list';
      data.forEach(ev => {
        const when = parseStart(ev.start);
        const lines = dateLines(when, false);
        const li = document.createElement('li');
        li.className = when.allDay ? 'gc-item gc-item-allday' : 'gc-item';
        const title = ev.title || 'Event';
        const locHtml = ev.location ? `<span class="gc-location">${escapeHtml(ev.location)}</span>` : '';
        // Prefer the concert's own link inside the description over Google Calendar
        const url = eventUrl(ev);
        const titleContent = escapeHtml(title);
        const titleLinkHtml = url ? `<a class="gc-title-link" href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${titleContent}</a>` : `<span class="gc-title-text">${titleContent}</span>`;
        const desc = describe(ev);
        const detailsHtml = `
          <details>
            <summary>
              <div class="gc-summary-left">${titleLinkHtml}<span class="gc-expander" aria-hidden="true">▸</span>${locHtml}</div>
              <div class="gc-summary-date"><span class="gc-date-line1">${escapeHtml(lines.line1)}</span>${lines.line2 ? `<span class="gc-date-line2">${escapeHtml(lines.line2)}</span>` : ''}</div>
            </summary>
            <div class="gc-details">${desc}${url ? `<div class="gc-more"><a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">More info</a></div>` : ''}</div>
          </details>`;
        li.innerHTML = detailsHtml;
        ul.appendChild(li);
        // prevent title link clicks from toggling the details
        const link = li.querySelector('.gc-title-link');
        if (link) {
          // First click: expand the <details>. Second click (when open): follow the link.
          link.addEventListener('click', function (e) {
            const details = this.closest('details');
            if (details && !details.open) {
              e.preventDefault();
              e.stopPropagation();
              details.open = true;
              // move focus back to the summary so keyboard users remain oriented
              const summary = details.querySelector('summary');
              if (summary) summary.focus();
            }
            // if already open, allow the default (link opens in new tab)
          });
          link.addEventListener('keydown', function (e) {
            if (e.key === 'Enter' || e.key === ' ') {
              const details = this.closest('details');
              if (details && !details.open) {
                e.preventDefault();
                e.stopPropagation();
                details.open = true;
                const summary = details.querySelector('summary');
                if (summary) summary.focus();
              }
              // otherwise let the keypress follow the link (target _blank)
            }
          });
        }
        // (no interception) title link opens in new tab
      });
      el.innerHTML = '';
      const container = document.createElement('div');
      container.className = 'gc-list-container';
      container.tabIndex = 0;
      container.setAttribute('aria-label', 'Upcoming concerts');
      container.appendChild(ul);
      el.appendChild(container);
    }).catch(err => {
      console.error('Calendar endpoint error', err);
      showMessage('Could not load calendar.', 'gc-error');
    });
    return;
  }

  // Fallback to Google API if apiKey is present
  if (!calendarId) {
    showMessage('Calendar not configured. Add the calendar ID to site params.', 'gc-error');
    return;
  }
  if (!apiKey) {
    // No API key available — render the public Google Calendar embed as a fallback.
    // Agenda mode ("Terminübersicht") instead of the monthly grid: visitors must
    // see at a glance what is coming up, without clicking through a month view.
    const lang = (document.documentElement.lang || 'en').slice(0, 2);
    const wrap = document.createElement('div');
    wrap.className = 'calendar-embed';
    const embedParams = new URLSearchParams({
      src: calendarId,
      mode: 'AGENDA',
      hl: lang,
      ctz: 'Europe/Berlin',
      showTitle: '0',
      showPrint: '0',
      showTabs: '0',
      showCalendars: '0',
      showTz: '0',
      wkst: '2'
    });
    wrap.innerHTML = `<iframe title="Upcoming dates" src="https://calendar.google.com/calendar/embed?${embedParams.toString()}" style="border:0" width="100%" height="420" frameborder="0" scrolling="yes"></iframe>`;
    el.innerHTML = '';
    el.appendChild(wrap);
    return;
  }

  // Fetch all events (up to 2000) by removing timeMin and increasing maxResults
  const maxResults = 2500; // Increased to ensure we get enough past events too
  const url = `https://www.googleapis.com/calendar/v3/calendars/${encodeURIComponent(calendarId)}/events?key=${encodeURIComponent(apiKey)}&singleEvents=true&orderBy=startTime&maxResults=${maxResults}`;

  fetch(url).then(resp => {
    if (!resp.ok) {
      return resp.text().then(t => { throw new Error(`HTTP ${resp.status}: ${t}`); });
    }
    return resp.json();
  }).then(data => {
    if (!data.items || data.items.length === 0) {
      showMessage('No concerts found.', 'gc-empty');
      return;
    }

    const now = new Date();
    // Filter cancelled
    const rawEvents = data.items.filter(ev => ev.status !== 'cancelled' && (ev.start.dateTime || ev.start.date));

    // Sort all by start time ascending (Oldest -> Newest)
    rawEvents.sort((a, b) => {
      const da = parseStart(a.start).date;
      const db = parseStart(b.start).date;
      return (da || 0) - (db || 0);
    });

    const ul = document.createElement('ul');
    ul.className = 'gc-list';

    let dividerInserted = false;

    // We want a single list.
    // We will insert a visual "today/next" divider before the first future event.
    rawEvents.forEach(ev => {
      const when = parseStart(ev.start);
      const d = when.date;

      // Check if we reached the first future event
      if (!dividerInserted && d && d >= now) {
        const liDivider = document.createElement('li');
        liDivider.className = 'gc-datum-line';
        liDivider.id = 'gc-today-marker';
        liDivider.innerHTML = `<span>NEXT</span><div class="gc-line"></div>`;
        ul.appendChild(liDivider);
        dividerInserted = true;
      }

      const li = document.createElement('li');
      li.className = when.allDay ? 'gc-item gc-item-allday' : 'gc-item';
      // Optional: add class for past/future styling if needed
      if (d && d < now) {
        li.classList.add('gc-item-past');
      }

      const title = ev.summary || 'Event';
      const locHtml = ev.location ? `<span class="gc-location">${escapeHtml(ev.location)}</span>` : '';
      const lines = dateLines(when, true);

      // Prefer the concert's own link (website / tickets) from the description
      const url = eventUrl(ev);
      const titleContent = escapeHtml(title);
      const titleLinkHtml = url ? `<a class="gc-title-link" href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${titleContent}</a>` : `<span class="gc-title-text">${titleContent}</span>`;
      const desc = describe(ev);

      const detailsHtml = `
        <details>
          <summary>
            <div class="gc-summary-left">${titleLinkHtml}<span class="gc-expander" aria-hidden="true">▸</span>${locHtml}</div>
            <div class="gc-summary-date"><span class="gc-date-line1">${escapeHtml(lines.line1)}</span>${lines.line2 ? `<span class="gc-date-line2">${escapeHtml(lines.line2)}</span>` : ''}</div>
          </summary>
          <div class="gc-details">${desc}${url ? `<div class="gc-more"><a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">More info</a></div>` : ''}</div>
        </details>`;
      li.innerHTML = detailsHtml;
      ul.appendChild(li);

      // Re-attach listeners (same as before)
      const link = li.querySelector('.gc-title-link');
      if (link) {
        link.addEventListener('click', function (e) {
          const details = this.closest('details');
          if (details && !details.open) {
            e.preventDefault();
            e.stopPropagation();
            details.open = true;
            const summary = details.querySelector('summary');
            if (summary) summary.focus();
          }
        });
        link.addEventListener('keydown', function (e) {
          if (e.key === 'Enter' || e.key === ' ') {
            const details = this.closest('details');
            if (details && !details.open) {
              e.preventDefault();
              e.stopPropagation();
              details.open = true;
              const summary = details.querySelector('summary');
              if (summary) summary.focus();
            }
          }
        });
      }
    });

    // If all events were in the past and we never inserted the divider, insert it at the end?
    // Or if all events are in the future, it would be at the start.
    // The loop logic 'd >= now' handles "all future" (inserts at index 0).
    // If "all past", dividerInserted remains false. Let's append it at the end to show "Now".
    if (!dividerInserted) {
      const liDivider = document.createElement('li');
      liDivider.className = 'gc-datum-line';
      liDivider.id = 'gc-today-marker';
      liDivider.innerHTML = `<span>NEXT</span><div class="gc-line"></div>`;
      ul.appendChild(liDivider);
    }

    el.innerHTML = '';
    const container = document.createElement('div');
    container.className = 'gc-list-container';
    container.tabIndex = 0;
    container.setAttribute('aria-label', 'Concert Calendar');
    container.appendChild(ul);
    el.appendChild(container);

    // Auto-scroll to the divider
    // We need a slight delay to ensure rendering is done? Usually synchronous in simple DOM, 
    // but good practice to let the browser paint or layout first if needed.
    // However, scrolling immediately usually works.
    // Auto-scroll logic: scroll the CONTAINER, not the window
    setTimeout(() => {
      const marker = document.getElementById('gc-today-marker');
      if (marker && container) {
        // Use getBoundingClientRect for robust relative positioning
        const markerRect = marker.getBoundingClientRect();
        const containerRect = container.getBoundingClientRect();
        const relativeTop = markerRect.top - containerRect.top;

        // Adjust scroll position to bring marker to top
        // (Add current relative position to current scroll position)
        container.scrollTop = container.scrollTop + relativeTop;
      }
    }, 0);

  }).catch(err => {
    console.error('Google Calendar fetch error', err);
    showMessage('Could not load calendar — check API key and calendar visibility.', 'gc-error');
  });

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": "&#39;" }[c];
    });
  }

  function findFirstUrl(text) {
    if (!text) return null;
    // Try to find an http(s) URL or a www. URL. Trim trailing punctuation.
    const re = /(https?:\/\/[^\s<>"')]+)|(www\.[^\s<>"')]+)/i;
    const m = text.match(re);
    if (!m) return null;
    let url = m[0];
    // If it starts with www., add protocol
    if (/^www\./i.test(url)) url = 'https://' + url;
    // Trim trailing punctuation characters
    url = url.replace(/[\.\,;:\)\]\!\?]+$/, '');
    return url;
  }

  // Modal helpers
  let _modal = null;
  function showModal(ev) {
    closeModal();
    const title = escapeHtml(ev.title || 'Event');
    const when = parseStart(ev.start);
    const lines = dateLines(when, true);
    const dateStr = lines.line2 ? `${lines.line1}, ${lines.line2}` : lines.line1;
    const location = ev.location ? escapeHtml(ev.location) : '';
    const desc = describe(ev);
    const url = eventUrl(ev) || '';

    const overlay = document.createElement('div');
    overlay.className = 'gc-modal-overlay';

    const dialog = document.createElement('div');
    dialog.className = 'gc-modal-dialog';

    const closeBtn = document.createElement('button');
    closeBtn.className = 'gc-modal-close';
    closeBtn.setAttribute('aria-label', 'Close');
    closeBtn.innerHTML = '✕';
    closeBtn.addEventListener('click', closeModal);

    const h = document.createElement('h4');
    h.className = 'gc-modal-title';
    h.innerHTML = title;

    const meta = document.createElement('div');
    meta.className = 'gc-modal-meta';
    meta.innerHTML = `<span class="gc-date">${escapeHtml(dateStr)}</span>${location ? '<span class="gc-location"> — ' + location + '</span>' : ''}`;

    const content = document.createElement('div');
    content.className = 'gc-modal-content';
    content.innerHTML = desc || '<em>No additional information.</em>';

    const actions = document.createElement('div');
    actions.className = 'gc-modal-actions';
    if (url) {
      const a = document.createElement('a');
      a.href = url;
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
      a.className = 'gc-modal-link';
      a.textContent = 'Open link';
      actions.appendChild(a);
    }

    dialog.appendChild(closeBtn);
    dialog.appendChild(h);
    dialog.appendChild(meta);
    dialog.appendChild(content);
    dialog.appendChild(actions);

    overlay.appendChild(dialog);
    document.body.appendChild(overlay);
    _modal = overlay;

    // accessibility
    overlay.tabIndex = -1;
    overlay.focus();
    function onKey(e) { if (e.key === 'Escape') closeModal(); }
    overlay._keyHandler = onKey;
    document.addEventListener('keydown', onKey);
    overlay.addEventListener('click', function (e) { if (e.target === overlay) closeModal(); });
  }

  function closeModal() {
    if (!_modal) return;
    document.removeEventListener('keydown', _modal._keyHandler);
    _modal.remove();
    _modal = null;
  }
})();
