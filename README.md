# ⚓ reality-anchor (v2.0)

**Cure "Ideal-World Blindness" in AI Coding & General Agents.**

[![Agent Skills Spec](https://img.shields.io/badge/Agent_Skills-v1.0_Compliant-2575fc)](https://agentskills.io/home)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-228a49)](LICENSE)
[![Author](https://img.shields.io/badge/Author-Amin_Anwar_Ahmed-192967)](https://github.com/aminanwer11115212-afk)

> Standard AI models assume 100% fiber internet uptime, unlimited cloud VRAM, 0% currency depreciation between invoicing and settlement, and unrestricted global payment gateways. **`reality-anchor`** forces any AI agent (Claude Code, Cursor, Gemini CLI, Codex, OpenClaw) to strip out silent "Silicon Valley defaults", quantify operational fragility, and engineer plans, architectures, and contracts that survive real-world friction.

## Why `reality-anchor` Exists

The [GitSkills dataset (arXiv:2608.10906)](https://arxiv.org/html/2608.10906v1) indexes 3.79M+ public `SKILL.md` files. `reality-anchor` focuses on one gap: the environmental, hardware and economic fragility that breaks AI-generated plans in the field.

The [Agent Skills reusability study (arXiv:2608.08453)](https://arxiv.org/html/2608.08453v1) found that **89.3%** of public skills trip at least one check derived from the official specification, and large monolithic skills that skip `scripts/` and `references/` are one of those defects. `reality-anchor` v2.0 uses a **Progressive Disclosure** layout with deterministic Python tools and automated spec validation (`scripts/validate_skill.py`).

## With vs. Without `reality-anchor`

`reality-anchor` does not change the model. Agents that support skills read its description, and when a task matches (system design, pricing or contracts, local AI on limited hardware, business plans) they load it and follow its procedure.

**Without it**, the agent answers with the defaults it absorbed from most of the internet: the network is always up, every action hits a cloud database, IDs come from a central auto-increment column, there is a big GPU or an easy-to-pay cloud API, a price quoted today is worth the same in 60 days, and nobody kills the app mid-write. The plan reads well, but those assumptions are never written down, so nobody checks them.

**With it**, the agent must:

1. **Expose the silent assumptions** it would otherwise make for this task (2 to 4 of them).
2. **Run a quantified 4-axis friction audit:** connectivity and sync (30%), hardware ceiling (25%), economics and FX (25%), day-2 human and OS friction (20%), using `scripts/stress_calc.py` for the numbers instead of guessing.
3. **Deliver a three-tier blueprint:** an offline baseline, an everyday hybrid mode, and a kill switch with numeric thresholds (ping over 2,500 ms, packet loss over 5%, VRAM over 85%, FX drift over 5%).
4. **Score and verify:** a 0-100 resilience score (below 80 means redesign) plus 2 or 3 checks you can run in under 5 minutes.

| Prompt | Typical answer without the skill | Answer with `reality-anchor` |
|---|---|---|
| "Design a POS for a shop with several branches." | Next.js on Vercel + cloud Postgres, auto-increment `invoice_id`, a paid LLM API for daily reports. One 2-hour outage stops checkout in every branch. | Local SQLite (`WAL`, `synchronous = FULL`), branch-prefixed `ULID` invoice IDs, an outbox queue synced in 100-row batches when ping is under 1,500 ms. A 48 h outage at 50 invoices/h queues 2,400 rows (~7.6 MB WAL) that drain in ~34 s on 512 kbps. Score 90.1/100, plus a kill-the-app-offline test. |
| "Invoice a 10,000,000 job: 50% now, 50% in 60 days." | Invoice 5,000,000 now and 5,000,000 on delivery. | `stress_calc.py fx`: if the rate moves 10,000 to 12,500 per USD with a 2.5% spread, the second half is worth $390 instead of $500 (22% lost); billing 6,410,256 keeps its value. Suggests a USD-anchored clause or a +/- 5% FX corridor (Arabic/English clauses in `references/contract-clauses.md`). |

Full worked examples are in [`references/examples.md`](references/examples.md).

**What it is not:** a benchmarked fix. It is a structured workflow plus simple calculators, and the script figures are estimates from plain formulas (for example VRAM = weights x 1.12 + KV cache + 0.65 GB overhead).

## Quick Install

Install with a single command using the open [vercel-labs/skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add aminanwer11115212-afk/reality-anchor
```

Or clone directly into your agent skills directory:

```bash
git clone https://github.com/aminanwer11115212-afk/reality-anchor.git ~/.claude/skills/reality-anchor
```

## Package Architecture (7-File Progressive Disclosure)

```text
reality-anchor/ (repository root)
├── SKILL.md                          # Core trigger metadata, 4-step workflow & output contract
├── references/
│   ├── friction-playbooks.md         # SQLite WAL pragmas, ULID outbox SQL, VRAM math & atomic writes
│   ├── contract-clauses.md           # Bilingual (AR/EN) FX corridor & PPP indexing legal clauses
│   └── examples.md                   # Quantified Before vs. After engineering & pricing cases
├── assets/
│   └── resilience-checklist.json     # Machine-readable kill-switch thresholds & CI audit gates
├── scripts/
│   ├── stress_calc.py                # 4-mode CLI: fx, vram, sync-queue, and scorecard (0-100)
│   └── validate_skill.py             # Self-contained linter verifying 0 spec/security defects
├── LICENSE                           # Apache License 2.0
├── NOTICE                            # Copyright notice
└── README.md                         # Documentation & CLI guide
```

## Deterministic CLI Toolkit (`scripts/stress_calc.py`)

Agents and developers can run the zero-dependency toolkit directly:

```bash
# 1. FX Purchasing-Power Erosion & Indexed Payout
python3 scripts/stress_calc.py fx --amount 5000000 --rate-start 10000 --rate-end 12500 --fee-pct 2.5

# 2. Local LLM VRAM Footprint vs. 85% Hardware Safety Ceiling
python3 scripts/stress_calc.py vram --params-b 7 --bits 4 --ctx 4096 --vram-gb 8.0

# 3. Offline SQLite WAL Mutation Queue Growth & Drain Time
python3 scripts/stress_calc.py sync-queue --tx-per-hour 50 --outage-hours 48 --uplink-kbps 512

# 4. Weighted 0-100 Reality Resilience Scorecard
python3 scripts/stress_calc.py scorecard --conn 92 --compute 90 --econ 88 --day2 90

# 5. Validate SKILL.md Spec & Security Compliance
python3 scripts/validate_skill.py
```

## Author

Created by **Amin Anwar Ahmed Mohamed** ([@aminanwer11115212-afk](https://github.com/aminanwer11115212-afk)) - Software Engineer & System Architect specializing in Offline-First architectures (`React`, `Electron`, [PowerSync](https://github.com/powersync-ja/agent-skills), `Supabase`).

## License

Licensed under the [Apache License, Version 2.0](LICENSE). Copyright 2026 Amin Anwar Ahmed Mohamed. See [NOTICE](NOTICE).
