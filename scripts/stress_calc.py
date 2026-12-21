#!/usr/bin/env python3
"""Deterministic stress-testing toolkit for the reality-anchor skill (v2.0).

Subcommands:
1. fx         - Calculate FX purchasing-power erosion and required indexed payout.
2. vram       - Calculate local LLM/rendering VRAM footprint vs. 85% hardware ceiling.
3. sync-queue - Estimate offline SQLite WAL queue size and drain time on reconnect.
4. scorecard  - Compute the weighted 0-100 Reality Anchor Resilience Score.
"""

import argparse
import json
import sys


def calc_fx_erosion(amount: float, rate_start: float, rate_end: float, fee_pct: float = 2.5) -> dict:
    """Calculate real purchasing-power erosion between invoicing and settlement."""
    if rate_start <= 0 or rate_end <= 0:
        raise ValueError("Exchange rates must be positive numbers.")
    usd_initial = amount / rate_start
    usd_settled_gross = amount / rate_end
    usd_settled_net = usd_settled_gross * (1.0 - fee_pct / 100.0)
    usd_loss = usd_initial - usd_settled_net
    loss_pct = (usd_loss / usd_initial) * 100.0 if usd_initial else 0.0
    nominal_needed = usd_initial * rate_end / (1.0 - fee_pct / 100.0)
    return {
        "nominal_amount": round(amount, 2),
        "rate_start": rate_start,
        "rate_end": rate_end,
        "p2p_fee_pct": fee_pct,
        "real_value_at_invoice_usd": round(usd_initial, 2),
        "real_value_at_settlement_net_usd": round(usd_settled_net, 2),
        "purchasing_power_loss_usd": round(usd_loss, 2),
        "purchasing_power_loss_pct": round(loss_pct, 2),
        "indexed_nominal_required": round(nominal_needed, 2),
        "kill_switch_triggered": loss_pct > 5.0,
    }


def calc_vram_budget(params_b: float, bits: int = 4, ctx_tokens: int = 4096, vram_gb: float = 8.0) -> dict:
    """Estimate local LLM VRAM usage and check against the 85% hardware ceiling."""
    weights_gb = params_b * (bits / 8.0) * 1.12
    kv_cache_gb = (ctx_tokens / 4096.0) * (params_b / 7.0) * 0.45
    runtime_overhead_gb = 0.65
    total_used_gb = weights_gb + kv_cache_gb + runtime_overhead_gb
    safe_ceiling_gb = vram_gb * 0.85
    utilization_pct = (total_used_gb / vram_gb) * 100.0
    return {
        "model_params_b": params_b,
        "quantization_bits": bits,
        "context_tokens": ctx_tokens,
        "hardware_vram_gb": vram_gb,
        "estimated_total_vram_gb": round(total_used_gb, 2),
        "safe_ceiling_85pct_gb": round(safe_ceiling_gb, 2),
        "vram_utilization_pct": round(utilization_pct, 1),
        "fits_safely": total_used_gb <= safe_ceiling_gb,
        "kill_switch_triggered": total_used_gb > safe_ceiling_gb,
    }


def calc_sync_queue(
    tx_per_hour: float,
    outage_hours: float,
    payload_kb: float = 2.4,
    uplink_kbps: float = 512.0,
) -> dict:
    """Estimate offline mutation queue size and reconnect drain time."""
    total_tx = int(round(tx_per_hour * outage_hours))
    raw_size_mb = (total_tx * payload_kb) / 1024.0
    wal_overhead_mb = raw_size_mb * 1.35
    compressed_batch_mb = raw_size_mb * 0.38
    uplink_mb_per_sec = (uplink_kbps / 8.0) / 1024.0
    drain_seconds = compressed_batch_mb / uplink_mb_per_sec if uplink_mb_per_sec > 0 else 0.0
    recommended_batch_size = 100 if uplink_kbps < 1024 else 250
    return {
        "outage_hours": outage_hours,
        "total_queued_transactions": total_tx,
        "raw_queue_size_mb": round(raw_size_mb, 2),
        "sqlite_wal_footprint_mb": round(wal_overhead_mb, 2),
        "compressed_sync_payload_mb": round(compressed_batch_mb, 2),
        "estimated_drain_time_seconds": round(drain_seconds, 1),
        "recommended_batch_size_rows": recommended_batch_size,
        "kill_switch_triggered": wal_overhead_mb > 512.0 or drain_seconds > 300.0,
    }


def calc_scorecard(conn: float, compute: float, econ: float, day2: float) -> dict:
    """Calculate weighted 0-100 Reality Anchor Resilience Score."""
    weighted = (conn * 0.30) + (compute * 0.25) + (econ * 0.25) + (day2 * 0.20)
    weak_axes = []
    if conn < 75:
        weak_axes.append("connectivity_sync")
    if compute < 75:
        weak_axes.append("hardware_ceiling")
    if econ < 75:
        weak_axes.append("economic_fx")
    if day2 < 75:
        weak_axes.append("day2_os_recovery")
    grade = "A" if weighted >= 85 else ("B" if weighted >= 75 else ("C" if weighted >= 60 else "F"))
    return {
        "axis_scores": {
            "connectivity_sync_30pct": conn,
            "hardware_ceiling_25pct": compute,
            "economic_fx_25pct": econ,
            "day2_os_recovery_20pct": day2,
        },
        "reality_resilience_score": round(weighted, 1),
        "grade": grade,
        "production_approved": weighted >= 80.0 and len(weak_axes) == 0,
        "weak_axes_flagged": weak_axes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Reality Anchor Stress Toolkit v2.0")
    sub = parser.add_subparsers(dest="mode", required=True)

    fx_p = sub.add_parser("fx", help="Calculate FX purchasing-power erosion")
    fx_p.add_argument("--amount", type=float, required=True, help="Nominal local currency amount")
    fx_p.add_argument("--rate-start", type=float, required=True, help="FX rate at invoice date")
    fx_p.add_argument("--rate-end", type=float, required=True, help="FX rate at settlement date")
    fx_p.add_argument("--fee-pct", type=float, default=2.5, help="Payment rail / P2P spread percentage")

    hw_p = sub.add_parser("vram", help="Calculate local LLM VRAM budget")
    hw_p.add_argument("--params-b", type=float, required=True, help="Model size in billions of parameters")
    hw_p.add_argument("--bits", type=int, default=4, help="Quantization bits (e.g., 4, 8, 16)")
    hw_p.add_argument("--ctx", type=int, default=4096, help="Context window in tokens")
    hw_p.add_argument("--vram-gb", type=float, default=8.0, help="Available GPU VRAM in GB")

    sq_p = sub.add_parser("sync-queue", help="Estimate offline SQLite queue growth and drain time")
    sq_p.add_argument("--tx-per-hour", type=float, required=True, help="Transactions per hour per branch")
    sq_p.add_argument("--outage-hours", type=float, required=True, help="Duration of internet outage in hours")
    sq_p.add_argument("--payload-kb", type=float, default=2.4, help="Average JSON payload size in KB")
    sq_p.add_argument("--uplink-kbps", type=float, default=512.0, help="Reconnect upload speed in kbps")

    sc_p = sub.add_parser("scorecard", help="Compute weighted 0-100 Reality Resilience Score")
    sc_p.add_argument("--conn", type=float, required=True, help="Connectivity & Sync score (0-100)")
    sc_p.add_argument("--compute", type=float, required=True, help="Hardware Ceiling score (0-100)")
    sc_p.add_argument("--econ", type=float, required=True, help="Economic & FX score (0-100)")
    sc_p.add_argument("--day2", type=float, required=True, help="Day-2 OS Recovery score (0-100)")

    args = parser.parse_args()
    if args.mode == "fx":
        res = calc_fx_erosion(args.amount, args.rate_start, args.rate_end, args.fee_pct)
    elif args.mode == "vram":
        res = calc_vram_budget(args.params_b, args.bits, args.ctx, args.vram_gb)
    elif args.mode == "sync-queue":
        res = calc_sync_queue(args.tx_per_hour, args.outage_hours, args.payload_kb, args.uplink_kbps)
    else:
        res = calc_scorecard(args.conn, args.compute, args.econ, args.day2)

    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
