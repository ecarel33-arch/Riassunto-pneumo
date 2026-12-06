<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0" />
  <meta name="theme-color" content="#0f5c6e" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <title>Pneumologia Digest — Report Settimanale</title>
  <style>
    :root {
      --bg: #f4f7f9;
      --surface: #ffffff;
      --surface-soft: #eef3f6;
      --text: #13222b;
      --text-muted: #536875;
      --primary: #0f5c6e;
      --primary-light: #e0f2f5;
      --border: #dce5ea;
      --accent-guideline: #7c3aed;
      --accent-guideline-bg: #f3e8ff;
      --accent-rct: #0369a1;
      --accent-rct-bg: #e0f2fe;
      --accent-meta: #0f766e;
      --accent-meta-bg: #ccfbf1;
      --accent-review: #b45309;
      --accent-review-bg: #fef3c7;
      --accent-obs: #475569;
      --accent-obs-bg: #f1f5f9;
      --star: #d97706;
      --star-bg: #fef3c7;
      --radius: 16px;
      --shadow: 0 2px 10px rgba(19, 34, 43, 0.06);
    }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.48;
      padding-bottom: 40px;
    }

    .topbar {
      position: sticky;
      top: 0;
      z-index: 20;
      background: linear-gradient(135deg, #0b4654 0%, #0f5c6e 60%, #17788f 100%);
      color: #fff;
      padding: 16px 16px 14px;
      box-shadow: 0 4px 14px rgba(11, 70, 84, 0.18);
    }

    .topbar-inner {
      max-width: 780px;
      margin: 0 auto;
    }

    .topbar-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .app-title {
      margin: 0;
      font-size: 1.22rem;
      font-weight: 700;
      letter-spacing: -0.01em;
    }

    .week-badge {
      background: rgba(255, 255, 255, 0.18);
      border: 1px solid rgba(255, 255, 255, 0.28);
      color: #fff;
      font-size: 0.76rem;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .subtitle {
      margin: 4px 0 0;
      font-size: 0.84rem;
      color: rgba(255, 255, 255, 0.88);
    }

    .container {
      max-width: 780px;
      margin: 0 auto;
      padding: 14px 14px 0;
    }

    .digest-summary {
      background: var(--surface);
      border: 1px solid var(--border);
      border-left: 4px solid var(--primary);
      border-radius: var(--radius);
      padding: 14px 16px;
      box-shadow: var(--shadow);
      margin-bottom: 14px;
    }

    .digest-summary-label {
      font-size: 0.74rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--primary);
      margin-bottom: 4px;
    }

    .digest-summary p {
      margin: 0;
      font-size: 0.92rem;
      color: var(--text);
    }

    .filters-wrap {
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 6px;
      margin-bottom: 14px;
      scrollbar-width: none;
    }

    .filters-wrap::-webkit-scrollbar {
      display: none;
    }

    .chip {
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text-muted);
      font-size: 0.82rem;
      font-weight: 600;
      padding: 8px 13px;
      border-radius: 999px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s ease;
    }

    .chip.active {
      background: var(--primary);
      color: #fff;
      border-color: var(--primary);
    }

    .chip.saved-chip.active {
      background: #b45309;
      border-color: #b45309;
      color: #fff;
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px;
      margin-bottom: 14px;
      box-shadow: var(--shadow);
    }

    .card-meta {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 6px;
      margin-bottom: 8px;
    }

    .type-pill {
      font-size: 0.73rem;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 999px;
      text-transform: uppercase;
      letter-spacing: 0.03em;
    }

    .type-Linee\ Guida { background: var(--accent-guideline-bg); color: var(--accent-guideline); }
    .type-RCT { background: var(--accent-rct-bg); color: var(--accent-rct); }
    .type-Metanalisi { background: var(--accent-meta-bg); color: var(--accent-meta); }
    .type-Revisione { background: var(--accent-review-bg); color: var(--accent-review); }
    .type-Osservazionale { background: var(--accent-obs-bg); color: var(--accent-obs); }

    .topic-tag {
      font-size: 0.75rem;
      font-weight: 600;
      color: var(--primary);
      background: var(--primary-light);
      padding: 3px 9px;
      border-radius: 999px;
    }

    .study-title {
      margin: 0 0 6px;
      font-size: 1.03rem;
      font-weight: 700;
      line-height: 1.35;
      color: var(--text);
    }

    .journal-line {
      font-size: 0.8rem;
      color: var(--text-muted);
      margin-bottom: 10px;
    }

    .takehome {
      background: var(--surface-soft);
      border-radius: 12px;
      padding: 10px 12px;
      font-size: 0.9rem;
      margin-bottom: 10px;
    }

    .takehome strong {
      color: var(--primary);
    }

    .details {
      display: none;
      border-top: 1px dashed var(--border);
      margin-top: 10px;
      padding-top: 10px;
      font-size: 0.88rem;
    }

    .details.open {
      display: block;
    }

    .detail-row {
      margin-bottom: 8px;
    }

    .detail-row:last-child {
      margin-bottom: 0;
    }

    .detail-label {
      font-weight: 700;
      color: var(--text);
      display: block;
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.03em;
      margin-bottom: 2px;
    }

    .card-actions {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-top: 12px;
      flex-wrap: wrap;
    }

    .btn {
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text);
      font-size: 0.83rem;
      font-weight: 600;
      padding: 8px 12px;
      border-radius: 10px;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .btn-primary {
      background: var(--primary-light);
      color: var(--primary);
      border-color: transparent;
    }

    .btn-saved {
      background: var(--star-bg);
      color: var(--star);
      border-color: #fcd34d;
    }

    .empty-state {
      text-align: center;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 28px 18px;
      color: var(--text-muted);
      box-shadow: var(--shadow);
    }

    .footer-note {
      margin-top: 22px;
      padding: 0 4px;
      font-size: 0.77rem;
      color: var(--text-muted);
      text-align: center;
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="topbar-top">
        <h1 class="app-title">Pneumologia Digest</h1>
        <span id="weekBadge" class="week-badge">Caricamento...</span>
      </div>
      <p class="subtitle">Sintesi settimanale • Pneumologia &amp; Terapia Intensiva Respiratoria</p>
    </div>
  </header>

  <main class="container">
    <section class="digest-summary" aria-live="polite">
      <div id="summaryLabel" class="digest-summary-label">Sintesi della settimana</div>
      <p id="digestSummary">Caricamento degli ultimi studi...</p>
    </section>

    <nav id="filtersBar" class="filters-wrap" aria-label="Filtri per ambito"></nav>

    <section id="studiesList"></section>

    <p class="footer-note">
      Schede sintetizzate automaticamente dagli abstract indicizzati su PubMed. I salvataggi restano memorizzati esclusivamente sul dispositivo in uso.
    </p>
  </main>

  <script>
    const SAVED_STORAGE_KEY = "pneumo_digest_saved_studies_v1";

    const TOPICS = [
      "Tutti",
      "Linee Guida",
      "Asma & BPCO",
      "Terapia Intensiva & NIV",
      "Interstiziopatie (ILD)",
      "Oncologia Toracica",
      "Infezioni & Pleura"
    ];

    const FALLBACK_DATA = {
      weekLabel: "Anteprima • Pneumologia",
      summary: "Selezione dimostrativa su più branche della pneumologia in attesa del collegamento al file settimanale automatico (data.json).",
      studies: [
        {
          id: "demo-1",
          type: "Linee Guida",
          topic: "Terapia Intensiva & NIV",
          title: "Aggiornamento raccomandazioni su ossigenoterapia ad alti flussi e NIV nell'insufficienza respiratoria acuta",
          journal: "Intensive Care / Pneumologia • Anteprima",
          takehome: "Confronto operativo tra HFNC, NIV e gestione del drive respiratorio per ridurre il rischio di intubazione e P-SILI.",
          design: "Revisione strutturata di evidenze cliniche in terapia intensiva respiratoria e reparti ad alta intensità.",
          results: "Indicazioni pratiche su selezione dell'interfaccia, monitoraggio del lavoro respiratorio e timing della scalata terapeutica.",
          limits: "Dati dimostrativi locali; verranno sostituiti dal report generato automaticamente da PubMed.",
          url: "https://pubmed.ncbi.nlm.nih.gov/"
        }
      ]
    };

    let currentReport = FALLBACK_DATA;
    let activeFilter = "Tutti";
    let savedStudiesMap = loadSavedStudies();

    function loadSavedStudies() {
      try {
        const raw = localStorage.getItem(SAVED_STORAGE_KEY);
        if (!raw) return {};
        const parsed = JSON.parse(raw);
        return parsed && typeof parsed === "object" ? parsed : {};
      } catch (_) {
        return {};
      }
    }

    function persistSavedStudies() {
      try {
        localStorage.setItem(SAVED_STORAGE_KEY, JSON.stringify(savedStudiesMap));
      } catch (_) {}
    }

    function toggleSaveStudy(studyId) {
      if (savedStudiesMap[studyId]) {
        delete savedStudiesMap[studyId];
      } else {
        const found = (currentReport.studies || []).find((s) => s.id === studyId);
        if (found) {
          savedStudiesMap[studyId] = found;
        }
      }
      persistSavedStudies();
      renderFilters();
      renderStudies();
    }

    function renderFilters() {
      const bar = document.getElementById("filtersBar");
      const savedCount = Object.keys(savedStudiesMap).length;
      bar.innerHTML = "";

      const savedBtn = document.createElement("button");
      savedBtn.type = "button";
      savedBtn.className = `chip saved-chip ${activeFilter === "__SAVED__" ? "active" : ""}`;
      savedBtn.textContent = `★ Salvati (${savedCount})`;
      savedBtn.onclick = () => {
        activeFilter = "__SAVED__";
        renderFilters();
        renderSummaryHeader();
        renderStudies();
      };
      bar.appendChild(savedBtn);

      TOPICS.forEach((topic) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = `chip ${activeFilter === topic ? "active" : ""}`;
        btn.textContent = topic;
        btn.onclick = () => {
          activeFilter = topic;
          renderFilters();
          renderSummaryHeader();
          renderStudies();
        };
        bar.appendChild(btn);
      });
    }

    function renderSummaryHeader() {
      const labelEl = document.getElementById("summaryLabel");
      const summaryEl = document.getElementById("digestSummary");

      if (activeFilter === "__SAVED__") {
        const count = Object.keys(savedStudiesMap).length;
        labelEl.textContent = "Archivio personale su questo dispositivo";
        summaryEl.textContent = count > 0
          ? `Hai ${count} ${count === 1 ? "articolo salvato" : "articoli salvati"} in locale, disponibili anche per le settimane passate.`
          : "Non hai ancora salvato alcun articolo. Tocca «☆ Salva» su una scheda per ritrovarla qui.";
      } else {
        labelEl.textContent = "Sintesi della settimana";
        summaryEl.textContent = currentReport.summary || "";
      }
    }

    function escapeHtml(str) {
      return String(str || "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }

    function renderStudies() {
      const listEl = document.getElementById("studiesList");
      let studies = [];

      if (activeFilter === "__SAVED__") {
        studies = Object.values(savedStudiesMap).reverse();
      } else if (activeFilter === "Tutti") {
        studies = currentReport.studies || [];
      } else {
        studies = (currentReport.studies || []).filter((s) => s.topic === activeFilter);
      }

      if (!studies.length) {
        listEl.innerHTML = `
          <div class="empty-state">
            ${activeFilter === "__SAVED__"
              ? "Nessun articolo salvato al momento su questo dispositivo."
              : "Nessuno studio trovato per questo filtro in questa settimana."}
          </div>`;
        return;
      }

      listEl.innerHTML = studies.map((study) => {
        const isSaved = Boolean(savedStudiesMap[study.id]);
        const safeType = escapeHtml(study.type || "Revisione");
        const safeTopic = escapeHtml(study.topic || "Pneumologia");
        const safeId = escapeHtml(study.id);

        return `
          <article class="card" data-id="${safeId}">
            <div class="card-meta">
              <span class="type-pill type-${safeType}">${safeType}</span>
              <span class="topic-tag">${safeTopic}</span>
            </div>
            <h2 class="study-title">${escapeHtml(study.title)}</h2>
            <div class="journal-line">${escapeHtml(study.journal)}</div>
            <div class="takehome"><strong>Messaggio chiave:</strong> ${escapeHtml(study.takehome)}</div>

            <div class="card-actions">
              <button type="button" class="btn btn-primary" onclick="toggleDetails('${safeId}')">
                Dettagli
              </button>
              <button type="button" class="btn ${isSaved ? "btn-saved" : ""}" onclick="toggleSaveStudy('${safeId}')">
                ${isSaved ? "★ Salvato" : "☆ Salva"}
              </button>
              <a class="btn" href="${escapeHtml(study.url || "https://pubmed.ncbi.nlm.nih.gov/")}" target="_blank" rel="noopener noreferrer">
                PubMed →
              </a>
            </div>

            <div id="details-${safeId}" class="details">
              <div class="detail-row">
                <span class="detail-label">Disegno e popolazione</span>
                ${escapeHtml(study.design)}
              </div>
              <div class="detail-row">
                <span class="detail-label">Risultati principali</span>
                ${escapeHtml(study.results)}
              </div>
              <div class="detail-row">
                <span class="detail-label">Limiti</span>
                ${escapeHtml(study.limits)}
              </div>
            </div>
          </article>
        `;
      }).join("");
    }

    function toggleDetails(id) {
      const el = document.getElementById(`details-${id}`);
      if (el) {
        el.classList.toggle("open");
      }
    }

    async function init() {
      document.getElementById("weekBadge").textContent = FALLBACK_DATA.weekLabel;
      renderFilters();
      renderSummaryHeader();
      renderStudies();

      try {
        const resp = await fetch(`./data.json?v=${Date.now()}`, { cache: "no-store" });
        if (!resp.ok) return;
        const data = await resp.json();
        if (data && Array.isArray(data.studies)) {
          currentReport = data;
          document.getElementById("weekBadge").textContent = data.weekLabel || "Settimana corrente";
          renderFilters();
          renderSummaryHeader();
          renderStudies();
        }
      } catch (_) {}
    }

    init();
  </script>
</body>
</html>
