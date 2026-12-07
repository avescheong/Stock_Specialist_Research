# SSR Sovereign Research Studio (`v1.5.3`)
### Personal AI Stock Researcher — Closed-Loop Self-Hosting Architecture

**SSR Sovereign Research Studio** is a private, **100% offline-first, self-hosted personal equity research workstation** built for disciplined Bursa Malaysia and global equity investing. It replaces scattered spreadsheets, static PDFs, and ephemeral AI chats with a **closed-loop, auditable research system** where you own 100% of your data, valuation models, and private portfolio holdings.

- **Live Self-Hosted App (GitHub Pages):** `https://avescheong.github.io/Stock_Specialist_Research/` (served directly from `index.html`)
- **Zero-Backend Privacy:** No external database, no third-party CDNs, no tracking, and no cloud login required. Your personal share counts and cost basis live strictly in your own browser (`localStorage`) and your own exported HTML file.
- **Active Build:** `SSR_Sovereign_Studio_v1.5.3_Offline.html` (14 audited counters, **6/6 veto pillars across all 13 counters**, Light + Dark Mode, Print A4 PDF, `0` JS errors, `0` MWG warnings, `CLS = 0`).

---

## The Closed-Loop Self-Hosting Concept

Most investors lose their research trail across disconnected chat threads and broker PDFs. This system operates as a **3-Pillar Closed Loop**:

1. **Canonical Primary Data Vault (Google Drive — `Data Vault/`):**
   Every covered stock has a dedicated vault folder holding its official audited Annual Reports (`.pdf`), quarterly Bursa filings, and verified `*_Facts_*.json` baselines (14 stock folders / 135 canonical files). Heavy `.pdf` binaries stay in Google Drive (excluded from Git via `.gitignore`) so this GitHub repo stays ultra-fast (< 1 MB).
2. **Deterministic AI Research Engine (`SSR Staff v1.7.0` + `HA-L5-CHL` Hurdle):**
   Whenever you onboard a new ticker (`@SSR <ticker>`) or run a live market refresh, the AI research engine pulls live quotes/FX, cross-checks primary audited filings (`0.000%` Balance Sheet footing variance), runs a deterministic 5-model valuation against your CAPM hurdle (`MGS 10Y + Blume Beta × ERP + 300 bps`), and enforces strict ex-dividend & news-decay rules.
3. **Self-Hosted Sovereign GUI (`index.html` on GitHub Pages + Local Offline HTML):**
   Updated reports write directly back into the single-file Studio HTML (`SSR_Sovereign_Studio_v1.5.3_Offline.html`), which you publish to GitHub Pages or open offline on any laptop/phone. You can also export a self-contained snapshot via **Save HTML** or import delta updates anytime via **Update Data (Prompt Pack)**.

---

## Seven Built-In Decision Views

1. **Watchlist Hub (14):** Actionable Buy/Hold/Trim KPIs, valuation range bars, MYR/Native currency lens, and instant search/filter/sort.
2. **5-Part Compendium Reader:** Executive Thesis & SWOT, 5-Year Audited Financials (with FCF/Dividend Coverage & Debt Bridge), 5-Model Valuation + Interactive What-If Simulator, Smart Money & Technicals, and Phase 5 IVP Audit Trail.
3. **Compare & Allocate (`Alpha Radar`):** Interactive Quality vs. Hurdle Alpha scatter plot paired with a live capital allocator.
4. **Smart Money Flow (`EPF & Inst.`):** Auto-aggregated institutional cross-holdings roll-up for **EPF (KWSP)**, **PNB / ASNB**, **KWAP**, **Sovereign Anchors** (Khazanah, PETRONAS, HLFG), and **Foreign / 13F funds** with 100% stacked capital-footing bars and live Buying vs. Trimming filters.
5. **Portfolio & Risk (`Stress & Divs` — NEW in v1.5.3):**
   - **Private My Holdings & Cost Basis:** Track actual shares held, average cost, unrealized P&L, portfolio weights, and Yield-on-Cost locally.
   - **Portfolio Macro Stress-Test Simulator:** Stress-test correlated portfolio impact from **BNM OPR shocks (`±75 bps`)**, **USD/MYR FX moves (`3.80–4.60`)**, and **Market Multiple shocks (`±20%`)**.
   - **Sector Concentration Guardrail:** Automatic 35% single-sector cap warning (preventing unintentional over-concentration in Malaysian banks or US tech).
   - **Forward 12-Month Dividend Calendar & RM 100k Tax Guardrail:** Jan–Dec projected MYR cash-flow bar chart + live tracking against Malaysia's **RM 100,000/yr 2% dividend tax threshold**.
6. **Upload & Local Vault:** Drag-and-drop JSON or Markdown report ingestion with schema auto-adaptation.
7. **Gemini Bridge & Offline Engine:** One-click prompt pack generator for rapid closed-loop refreshes.

---

## Audited Coverage Universe (As of 2026-12-07 | USD/MYR 4.1763)

| Ticker | Company | Spot | Adj. FV | 12M ER | Alpha vs Hurdle | Net Yield | Verdict | Custody |
|---|---|---:|---:|---:|---:|---:|---|---|
| `5296.KL` | MR D.I.Y. Group (M) Berhad | RM 1.05 | RM 1.45 | +44.29% | +32.66 pp | 6.19% | **STRONG ACCUMULATE** | `CANONICAL_SEALED` |
| `4197.KL` | Sime Darby Berhad | RM 2.06 | RM 2.48 | +27.18% | +15.34 pp | 6.80% | **STRONG ACCUMULATE** | `CANONICAL_SEALED` |
| `1023.KL` | CIMB Group Holdings Berhad | RM 7.25 | RM 8.47 | +22.90% | +10.63 pp | 6.07% | **ACCUMULATE** | `CANONICAL_SEALED` |
| `5819.KL` | Hong Leong Bank Berhad | RM 21.00 | RM 24.40 | +21.43% | +10.27 pp | 5.24% | **STRONG ACCUMULATE** | `CANONICAL_SEALED` |
| `5347.KL` | Tenaga Nasional Berhad | RM 12.82 | RM 14.96 | +20.83% | +9.41 pp | 4.13% | **STRONG ACCUMULATE** | `CANONICAL_SEALED` |
| `1066.KL` | RHB Bank Berhad | RM 7.42 | RM 8.46 | +20.75% | +9.03 pp | 6.74% | **ACCUMULATE** | `CANONICAL_SEALED` |
| `1155.KL` | Malayan Banking Berhad (Maybank) | RM 10.22 | RM 11.20 | +15.85% | +4.59 pp | 6.26% | **ACCUMULATE** | `CANONICAL_SEALED` |
| `NASDAQ:SPCX` | Space Exploration Technologies Corp. (SpaceX) | $132.01 | $152.37 | +15.42% | +0.61 pp | 0.00% | **HOLD (EVENT-CAPPED)** | `CUSTODY_PENDING` |
| `5183.KL` | PETRONAS Chemicals Group Berhad | RM 3.56 | RM 3.93 | +13.20% | +0.26 pp | 2.81% | **ACCUMULATE** | `CANONICAL_SEALED` |
| `NASDAQ:NVDA` | NVIDIA Corporation | $138.81 | $158.95 | +15.01% | -1.15 pp | 0.50% | **HOLD** | `CUSTODY_PENDING` |
| `5285.KL` | SD Guthrie Berhad | RM 5.85 | RM 6.18 | +9.32% | -1.52 pp | 3.68% | **HOLD** | `CANONICAL_SEALED` |
| `1295.KL` | Public Bank Berhad | RM 4.62 | RM 4.69 | +6.47% | -4.76 pp | 4.87% | **HOLD / WATCH** | `CANONICAL_SEALED` |
| `5326.KL` | 99 Speed Mart Retail Holdings Berhad | RM 3.36 | RM 3.44 | +3.72% | -7.34 pp | 1.34% | **HOLD / WATCHLIST** | `CANONICAL_SEALED` |
| `5238.KL` | AirAsia Group Berhad | RM 0.43 | RM 0.36 | -16.28% | -32.70 pp | 0.00% | **TRIM / SELL** | `VERIFIED_LOCAL` |
---

## Self-Hosting & 1-Click GitHub Publishing

1. **Local / Offline Use:** Double-click `index.html` (or `SSR_Sovereign_Studio_v1.5.3_Offline.html`) in any modern browser — works 100% offline with zero dependencies.
2. **Publish to Your GitHub Repo:** Run `./push_to_github.sh` (macOS/Linux/Git Bash) or `push_to_github.bat` (Windows) from this folder to commit and push to `https://github.com/avescheong/Stock_Specialist_Research.git`.
3. **Enable GitHub Pages:** In GitHub **Settings → Pages**, choose **Deploy from a branch** → `main` → `/ (root)` to access your personal research desk anywhere at `https://avescheong.github.io/Stock_Specialist_Research/`.

*Disclaimer: Personal investment research workspace built for educational and private decision-support use only; not licensed financial advice.*


## Free Daily Price Sync (GitHub Actions — Zero Server)

Starting in **v1.5.4**, this repository includes an automated, free-tier GitHub Actions workflow (`.github/workflows/daily_price_sync.yml`) + `scripts/fetch_prices.py` that refreshes `data/live_prices.json` every weekday at **6:15 PM MYT** (after Bursa Malaysia close) and **6:15 AM MYT** (after NYSE/NASDAQ close).

### One-Time Setup on GitHub (30 Seconds)
1. Push this release to your GitHub repository (`push_to_github.bat` or `push_to_github.sh`).
2. Open your repo on GitHub -> **Settings** -> **Actions** -> **General** -> scroll to **Workflow permissions** -> select **Read and write permissions** -> click **Save**.
3. Open the **Actions** tab -> click **Daily Free Price Sync (Bursa + US + FX)** -> click **Run workflow** to test your first live sync immediately.

Your personal share counts and cost basis remain 100% private inside your browser's `localStorage` and local JSON backup.
