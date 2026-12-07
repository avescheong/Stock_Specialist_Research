# SSR Sovereign Research Studio (`v1.4.9`)

Institutional-grade, **100% offline-first** equity research GUI and **Smart Money Flow Tracker** covering **13 audited Bursa Malaysia & US Tech counters** under the HA-L5-CHL CAPM Hurdle methodology.

- **Live Web App (GitHub Pages):** `https://avescheong.github.io/Stock_Specialist_Research/` (served from `index.html`)
- **Active Build:** `SSR_Sovereign_Studio_v1.4.9_Offline.html` (Zero CDN, Light + Dark Mode, Print A4 PDF, `0` JS errors, `CLS = 0`)
- **Canonical Primary PDF Vault:** Stored in Google Drive (`Stock_Specialist_Research / Data Vault/`, 13 stock folders / 133 canonical files — heavy `.pdf` binaries are intentionally excluded from Git via `.gitignore`)

## Coverage Universe (As of 2026-12-07, USD/MYR 4.1763)

| Ticker | Company | Spot | Adj. FV | 12M ER | Alpha vs Hurdle | Net Yield | Verdict | Custody |
|---|---|---:|---:|---:|---:|---:|---|---|
| `5296.KL` | MR D.I.Y. Group (M) Berhad | RM 1.05 | RM 1.45 | +44.29% | +32.66 pp | 6.19% | **STRONG ACCUMULATE** | `CANONICAL_SEALED` |
| `4197.KL` | Sime Darby Berhad | RM 2.06 | RM 2.48 | +27.18% | +15.34 pp | 6.80% | **STRONG ACCUMULATE** | `VERIFIED_LOCAL` |
| `1023.KL` | CIMB Group Holdings Berhad | RM 7.25 | RM 8.47 | +22.90% | +10.63 pp | 6.07% | **ACCUMULATE** | `CANONICAL_SEALED` |
| `5819.KL` | Hong Leong Bank Berhad | RM 21.00 | RM 24.40 | +21.43% | +10.27 pp | 5.24% | **STRONG ACCUMULATE** | `CANONICAL_SEALED` |
| `5347.KL` | Tenaga Nasional Berhad | RM 12.82 | RM 14.96 | +20.83% | +9.41 pp | 4.13% | **STRONG ACCUMULATE** | `CANONICAL_SEALED` |
| `1066.KL` | RHB Bank Berhad | RM 7.42 | RM 8.46 | +20.75% | +9.03 pp | 6.74% | **ACCUMULATE** | `PRE-SEAL QA PASS (100% COMPLIANT)` |
| `1155.KL` | Malayan Banking Berhad (Maybank) | RM 10.22 | RM 11.20 | +15.85% | +4.59 pp | 6.26% | **ACCUMULATE** | `CANONICAL_SEALED` |
| `NASDAQ:SPCX` | Space Exploration Technologies Corp. (SpaceX) | $132.01 | $152.37 | +15.42% | +0.61 pp | 0.00% | **HOLD (EVENT-CAPPED)** | `CUSTODY_PENDING` |
| `5183.KL` | PETRONAS Chemicals Group Berhad | RM 3.56 | RM 3.93 | +13.20% | +0.26 pp | 2.81% | **ACCUMULATE** | `CANONICAL_SEALED` |
| `NASDAQ:NVDA` | NVIDIA Corporation | $138.81 | $158.95 | +15.01% | -1.15 pp | 0.50% | **HOLD** | `CUSTODY_PENDING` |
| `5285.KL` | SD Guthrie Berhad | RM 5.85 | RM 6.18 | +9.32% | -1.52 pp | 3.68% | **HOLD** | `CANONICAL_SEALED` |
| `1295.KL` | Public Bank Berhad | RM 4.62 | RM 4.69 | +6.47% | -4.76 pp | 4.87% | **HOLD / WATCH** | `CANONICAL_SEALED` |
| `5326.KL` | 99 Speed Mart Retail Holdings Berhad | RM 3.36 | RM 3.44 | +3.72% | -7.34 pp | 1.34% | **HOLD / WATCHLIST** | `VERIFIED_LOCAL` |

## Key Studio Views

1. **Watchlist Hub (13):** Live Buy/Hold/Trim KPIs, valuation range bars, search/filter/sort, and instant MYR/Native lens switching.
2. **5-Part Compendium Reader:** Executive Summary, 5-Year Audited Financials & Debt Bridge, 5-Model Valuation & Interactive What-If Simulator, Smart Money & Technicals, and Phase 5 IVP Audit Trail.
3. **Compare & Allocate (Alpha Radar):** Interactive Quality vs. Hurdle Alpha scatter plot + dynamic capital allocator.
4. **Smart Money Flow (`EPF & Inst.`):** Cross-holdings roll-up for EPF (KWSP), PNB/ASNB, KWAP, Sovereign Anchors (Khazanah, PETRONAS, HLFG), and Foreign/13F funds with 100% stacked footing bars and live Buying vs. Trimming filters.
5. **Upload & Local Vault + Gemini Bridge:** Drag-and-drop JSON/Markdown ingestion, self-contained HTML export, and closed-loop prompt pack sync.

## Quick Publish to GitHub

Run `./push_to_github.sh` (macOS/Linux/Git Bash) or double-click `push_to_github.bat` (Windows) from this folder to commit and push straight to `https://github.com/avescheong/Stock_Specialist_Research.git`.
