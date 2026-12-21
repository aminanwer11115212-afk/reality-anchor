# 4-Axis Real-World Friction Playbooks & Production Snippets

Use these concrete engineering, database, and hardware patterns when executing Step 2 and Step 3 of `reality-anchor`.

## Axis 1: Connectivity & Offline-First State Sync

Standard AI architectures assume continuous low-latency REST or GraphQL connections. In environments with intermittent connectivity, high packet loss, or multi-day outages, apply these patterns:

### 1. Crash-Safe SQLite WAL Initialization

Always initialize local SQLite databases (in Electron, Node.js, Python, or Rust) with Write-Ahead Logging and full disk synchronization so sudden power loss never corrupts the database file:

```sql
PRAGMA journal_mode = WAL;
PRAGMA synchronous = FULL;
PRAGMA wal_autocheckpoint = 1000;
PRAGMA foreign_keys = ON;
PRAGMA busy_timeout = 5000;
```

### 2. Collision-Free Offline Primary Keys & Mutation Queue Schema

Never use server-dependent `SERIAL` or `AUTO_INCREMENT` IDs on offline clients. Use lexicographically sortable `ULID` strings prefixed by branch code (e.g., `AT-01J9Z...`) alongside an append-only local outbox table:

```sql
CREATE TABLE IF NOT EXISTS local_mutation_queue (
    mutation_id TEXT PRIMARY KEY,          -- Client-generated ULID
    branch_id TEXT NOT NULL,               -- e.g., 'ATBARA-01'
    entity_type TEXT NOT NULL,             -- e.g., 'invoice', 'stock_delta'
    entity_id TEXT NOT NULL,               -- Target record ULID
    operation TEXT NOT NULL CHECK (operation IN ('INSERT', 'UPDATE', 'DELTA')),
    payload_json TEXT NOT NULL,            -- Deterministic JSON payload
    idempotency_key TEXT NOT NULL UNIQUE,  -- Prevents duplicate replay on flaky reconnect
    created_at_ms INTEGER NOT NULL,
    sync_status TEXT NOT NULL DEFAULT 'PENDING' CHECK (sync_status IN ('PENDING', 'SYNCED', 'FAILED')),
    retry_count INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_mutation_pending
ON local_mutation_queue (sync_status, created_at_ms);
```

### 3. Commutative Inventory Deltas (Conflict-Free Merging)

When two offline branches update stock or account balances concurrently, never sync `UPDATE products SET stock = 42`. Instead, sync signed deltas (`delta_qty = -3`) so the backend PostgreSQL/Supabase server applies changes commutatively without lost updates.

## Axis 2: Hardware & Compute Ceiling

Standard AI advice often recommends models, Docker stacks, or video pipelines that exceed consumer or mid-range workstation limits (e.g., 8GB VRAM GPUs, 16GB system RAM, 230W power bricks).

### 1. Local LLM VRAM Budgeting Formula

Total GPU memory is bounded by:

$$\text{VRAM}_{\text{total}} = \text{Weights}_{\text{GB}} + \text{KV Cache}_{\text{GB}} + \text{Runtime Overhead}_{\text{GB}}$$

- **8GB VRAM Safety Rule (e.g., RTX 3070 Ti Laptop GPU):** Keep total VRAM at or below **6.8 GB (85%)**. Exceeding 85% triggers Windows WDDM shared-memory spillover into system DDR5 RAM, slashing token generation speed by 70% or more.
- **Optimal Local Configuration:** 7B to 8B parameter models at **Q4_K_M** quantization (`~4.4 GB` weights) with `num_ctx: 4096` and `keep_alive: "3m"` so VRAM is freed immediately when switching back to Electron, Docker, or After Effects.

### 2. Thermal & Power-Brick Protection

On high-TDP laptops running on a 230W adapter or battery/inverter backup, cap concurrent worker threads to `max(1, cpu_cores // 2)` and chunk batch jobs (video frame upscaling or embedding indexing) into 50-item checkpoints with disk state persistence.

## Axis 3: Economic & Settlement Reality

Standard AI financial calculations assume 0% inflation, instant settlement, and zero conversion friction.

1. **Purchasing-Power Parity (PPP) Normalization:**
   Always evaluate delayed payments in real purchasing power at the settlement date:

   $$\text{Real Value}_{\text{settled}} = \frac{\text{Nominal Amount}}{\text{FX Rate}_{\text{settlement}}} \times \left(1 - \frac{\text{P2P Spread \%}}{100}\right)$$

2. **Milestone Slicing:**
   Never leave 50%+ of a contract uncollected for 60+ days in a depreciating currency. Slice delivery into 15-day or 20-day verified milestones (e.g., `50% Upfront`, `25% Local Core Build`, `25% Final Handover`).

## Axis 4: Day-2 Operational & OS Resilience

### Atomic File Writes (Power-Cut Safe Configs & Exports)

Never overwrite a JSON config or local state file directly (`open('config.json', 'w')`), because a power cut mid-write truncates the file to 0 bytes. Always write to a temporary file, flush to hardware disk via `os.fsync()`, and atomically replace:

```python
import os
from pathlib import Path

def atomic_write_text(target_path: Path, content: str) -> None:
    tmp_path = target_path.with_suffix(target_path.suffix + ".tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, target_path)
```
