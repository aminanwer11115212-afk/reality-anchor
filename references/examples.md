# Before vs. After Examples (Ideal-World AI vs. reality-anchor v2.0)

## Example 1: Multi-Branch POS Architecture

### Anti-Pattern (Standard AI Response)

> "To build a multi-branch POS system, create a Next.js web app hosted on Vercel connected to a cloud PostgreSQL database on Supabase. Use REST API routes to create invoices with an auto-incrementing `invoice_id` column, and add an OpenAI GPT-4o API call to summarize daily sales."

**Why this fails in the real world:**

- A 2-hour internet outage halts checkout across all branches.
- Two branches operating intermittently cannot generate sequential `invoice_id` numbers without database locks.
- Recurring cloud API costs and international card requirements break unit economics for local merchants.

### Ideal Output (`reality-anchor` Response)

1. **Silent Ideal-World Assumptions Exposed:**
   - Assumes 100% internet uptime at retail checkout counters.
   - Assumes merchants can pay recurring USD cloud API bills via international credit cards.

2. **4-Axis Friction Audit (Quantified):**
   - **Connectivity (92/100):** Checkout reads and writes execute in under 15 ms against a local SQLite database (`WAL` mode, `synchronous = FULL`) inside an Electron/React shell. Invoice IDs use client-generated `ULID` keys (`AT-01J...`). A 48-hour outage at 50 invoices/hour queues 2,400 transactions (`~7.59 MB` WAL footprint), draining in `~34 seconds` over a 512 kbps reconnect link.
   - **Compute (90/100):** Replace cloud LLM calls with deterministic SQL aggregation queries for daily reports, plus an optional local 7B `Q4_K_M` model (`5.02 GB` total VRAM, well below the `6.8 GB` 85% ceiling on an 8GB GPU).
   - **Economic (88/100):** Zero recurring USD API dependencies per store.
   - **Day-2 OS Recovery (90/100):** Auto-export an encrypted SQLite snapshot every 15 minutes to `D:\POS_Backups\` and a USB drive using atomic `fsync` writes.

3. **Three-Tier Blueprint & Kill-Switch Matrix:**
   - **Tier 1 (Offline Baseline):** Standalone `setup.exe` with local SQLite and LAN/USB encrypted sync export.
   - **Tier 2 (Hybrid Mode):** PowerSync background delta synchronization to Supabase in 100-row batches whenever internet ping is below `1,500 ms`.
   - **Tier 3 (Kill-Switch):** If sync latency exceeds `2,500 ms` or packet loss exceeds `5%`, pause background sync for 10 minutes and queue all mutations locally.

4. **Reality Resilience Score (`90.1/100` - Grade A) & 5-Minute Verification:**
   - Disable Wi-Fi, ring up 5 concurrent invoices, forcefully terminate the app process via Task Manager, relaunch, and verify all 5 invoices remain intact in `local_mutation_queue`.

## Example 2: Software Contract Pricing Under Currency Volatility

### Anti-Pattern (Standard AI Response)

> "If your client wants a 10,000,000 local-currency system paid 50% upfront and 50% after 60 days, send an invoice for 5,000,000 today and 5,000,000 upon delivery."

### Ideal Output (`reality-anchor` Response)

1. **Silent Ideal-World Assumptions Exposed:**
   - Assumes 0% exchange-rate depreciation over the 60-day development cycle.

2. **4-Axis Friction Audit (Quantified via `stress_calc.py fx`):**
   - At an initial FX rate of `10,000` local units per USD, the `10,000,000` contract equals **$1,000 USD** ($500 upfront + $500 deferred).
   - If the exchange rate shifts by 20% to `12,500` over 60 days and P2P conversion spread is `2.5%`, the second `5,000,000` payment drops to **$390.00 USD** net purchasing power (`22.0% loss`, or **$110.00 USD** lost). To preserve the full $500 net value, the indexed nominal payout required is **6,410,256.41** local units.

3. **Three-Tier Blueprint & Kill-Switch:**
   - **Tier 1 (Zero-FX-Risk Baseline):** Anchor the contract to $1,000 USD equivalent, settled in local currency at the prevailing rate on the actual day each payment is transferred (using Clause 1 in `references/contract-clauses.md`).
   - **Tier 2 (Split-Milestone Corridor):** Split into 3 tranches (`50%` Day 0, `25%` Day 20, `25%` Day 40) with a `+/- 5%` FX corridor clause.
   - **Tier 3 (Kill-Switch):** Deploy with a staging license key that converts to a perpetual production key only upon verified settlement of the final indexed tranche.
