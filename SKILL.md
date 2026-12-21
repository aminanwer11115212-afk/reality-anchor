---
name: reality-anchor
license: Apache-2.0
description: Stress-test any AI plan, software architecture, financial calculation, or workflow against real-world friction and non-ideal environments. Use whenever the user asks for a realistic plan, production-ready system design, pricing or contract evaluation, hardware-constrained AI setup, or business strategy, or when standard AI advice assumes ideal connectivity, unlimited compute, stable currency, or frictionless payment rails.
---
# reality-anchor

Eliminate ideal-world blindness in general AI responses by auditing hidden environmental assumptions, quantifying operational and financial fragility, and re-engineering plans, architectures, and contracts to survive real-world connectivity, hardware, economic, and OS constraints.

## When to Use

- User asks to plan, architect, or evaluate a software system, database sync pipeline, POS/ERP app, or business workflow that must work reliably in production
- User evaluates project pricing, invoices, milestones, freelance rates, or financial projections where currency stability, payment rails, or settlement delays matter
- User designs local AI, video rendering, or development pipelines under strict hardware, VRAM, RAM, power, or bandwidth ceilings
- User asks to stress-test an idea, uncover hidden failure modes, or make an AI-generated plan credible and executable outside ideal lab conditions
- User operates in environments with intermittent internet, restricted international payment gateways, or volatile exchange rates

## Steps

### 1. Expose Silent Ideal-World Assumptions

Scan the initial problem or draft solution and strip out unstated ideal-world defaults. Explicitly list the top 2 to 4 silent assumptions that standard AI models make for this task:

- **Infrastructure default:** Assuming 100% continuous fiber internet uptime, zero packet loss, or free cloud scalability
- **Compute default:** Assuming enterprise GPU/VRAM availability, unlimited power budgets, or zero thermal throttling
- **Economic default:** Assuming zero exchange-rate (FX) depreciation between invoicing and settlement, or universal access to international payment processors
- **Operational default:** Assuming users never close the app mid-transaction, power never cuts during updates, and third-party APIs never rate-limit

### 2. Run the Quantified 4-Axis Friction Audit

Evaluate the task across the applicable friction axes and quantify the impact. Load `references/friction-playbooks.md` for technical countermeasures, load `references/contract-clauses.md` when contracts or pricing are involved, and execute `scripts/stress_calc.py` to compute exact figures:

1. **Connectivity and State Sync (Weight: 30%):** Specify what happens if the connection drops mid-operation for hours or days. Define how local state is queued (e.g., local SQLite in `WAL` mode with `synchronous = FULL` or IndexedDB mutation queue), how IDs are generated offline without collisions (`ULID` or `UUIDv7` instead of central auto-increment), and how conflicts resolve upon reconnection via delta queues.
2. **Hardware and Resource Ceiling (Weight: 25%):** Match every recommended model, container, or rendering process against actual memory, VRAM, disk I/O, and power limits. Enforce an **85% safe VRAM ceiling** (e.g., max `6.8 GB` on an 8GB GPU) using quantized models (`Q4_K_M`) and explicit unload timers (`keep_alive: 3m`).
3. **Economic and Settlement Reality (Weight: 25%):** Calculate contract and project values in both nominal local currency and real purchasing-power parity (PPP) across the expected settlement window. Account for exchange-rate slippage, P2P conversion spreads (`2% to 4%`), and milestone duration.
4. **Day-2 Human and OS Friction (Weight: 20%):** Identify the most likely operational interruption (power loss during writes, corrupted caches, interrupted OS updates, or manual operator error) and embed automatic recovery (atomic file writes, partition-isolated backups on `D:\` or USB, and offline `setup.exe` installers).

### 3. Deliver a Three-Tier Resilient Blueprint & Kill-Switch Matrix

Replace fragile single-path advice with a three-tier operational architecture (see `references/examples.md` for canonical patterns and `assets/resilience-checklist.json` for threshold defaults):

- **Tier 1 - Zero-Fragility Baseline (Local / Offline-First):** The minimum viable system or workflow that operates with zero external network dependency, zero recurring SaaS lock-in, and full local data ownership.
- **Tier 2 - Hybrid Constrained Mode:** The everyday production configuration combining local execution with asynchronous background batch sync, P2P routing, or selective cloud offloading.
- **Tier 3 - Kill-Switch and Fallback Trigger:** Define the exact quantitative threshold (e.g., network ping exceeding `2,500 ms`, packet loss exceeding `5%`, VRAM exceeding `85%` capacity, or FX spread exceeding `5%` between milestones) that automatically triggers fallback to Tier 1.

### 4. Score and Verify in Under 5 Minutes

Conclude every stress-tested plan with two mandatory validation outputs:

1. **Reality Anchor Resilience Score (`0-100`):** Compute the weighted score across the 4 axes (using `python3 scripts/stress_calc.py scorecard` when sandbox execution is available). Any plan scoring below `80/100` must be re-architected before approval.
2. **5-Minute Credibility Check:** Provide 2 to 3 concrete verification actions the user can execute in under 5 minutes (such as killing the app process during a write with Wi-Fi disabled, monitoring `nvidia-smi` peak VRAM during a batch run, or running `scripts/stress_calc.py fx` on the payment schedule).

## Required Output Structure

Format stress-tested responses using this clean diagnostic structure:

1. **Silent Ideal-World Assumptions Exposed**
2. **4-Axis Friction Audit (Quantified)**
3. **Three-Tier Resilient Blueprint & Kill-Switch Thresholds**
4. **Reality Resilience Score (`XX/100`) & 5-Minute Verification Check**

## Progressive Disclosure Resources

- Read `references/friction-playbooks.md` for production-ready SQL schemas, SQLite WAL pragmas, ULID patterns, atomic write snippets, and VRAM rules.
- Read `references/contract-clauses.md` for bilingual (Arabic and English) inflation-protection, FX-corridor, and milestone-gating contract clauses.
- Read `references/examples.md` for side-by-side comparisons of standard AI output versus `reality-anchor` output.
- Inspect `assets/resilience-checklist.json` for machine-readable audit thresholds and CI/CD readiness gates.
- Execute `python3 scripts/stress_calc.py` (`fx`, `vram`, `sync-queue`, `scorecard`) for deterministic stress calculations.
- Execute `python3 scripts/validate_skill.py` to validate skill structure and security compliance.

## Gotchas

- **Do not lecture with generic disclaimers:** Never write vague warnings like "remember to back up your data" or "consider inflation." Always specify the exact failure mechanism and the concrete engineering or contractual countermeasure.
- **Keep scope proportional:** For purely technical local-hardware tasks, focus on the Compute and Day-2 OS axes without forcing financial or FX analysis unless pricing or costs are part of the prompt.
- **Normalize multi-date financial comparisons:** Never compare nominal figures across different dates without normalizing each figure to real purchasing power at the time of settlement.
