# Example: Architecture Decision

Full pipeline walkthrough applied to an infrastructure scaling decision (10k → 500k DAU).

---

**Prompt:**
> We're scaling from 10k to 500k daily active users over the next 12 months.
> Our current stack is a single PostgreSQL instance and a Node.js monolith
> on a single server. What should we do?

---

## Stage 1 — Decomposition

**Actual question:** Given a 50× growth target, which components of the
current architecture will become bottlenecks first, and what is the
minimum intervention that addresses those bottlenecks without introducing
excessive operational complexity?

**Unstated constraints:**
- Engineering team size and operational capability are unknown
- Read/write ratio and query patterns are unknown
- Timeline for changes is known (12 months) but migration risk budget is not
- Cost constraints are unstated

**Reversibility:** Architectural changes are partially irreversible — the
data model and primary persistence layer are one-way doors. Infrastructure
additions are reversible.

---

## Stage 2 — Reasoning

**Mode selected:** Systems thinking overlay + first principles.

Rationale: This is a scaling problem with multiple interacting components.
Systems thinking maps stocks (users, data volume), flows (request rate,
write rate), feedback loops (cache hit rates, connection pool saturation),
and delays (replication lag, connection queue buildup).

**System map:**

```
Stocks:    active users, data volume, connections in use
Flows:     requests/second, writes/second, connection acquire/release rate
Feedback:  cache hit rate → read load on DB (balancing)
           connection pool saturation → request latency → user drop-off (balancing)
Delays:    cold cache after deploy, replication lag under high write load
Leverage:  connection pool sizing, read replica addition, cache layer
```

**Back-of-envelope:**
- 500k DAU × 50 actions/day / 86400 = ~290 QPS average, ~1000 QPS peak
- PostgreSQL single instance: comfortable to ~500 QPS reads with proper indexing
- Connection pool: default pg pool (10) is inadequate at 1000 QPS; need PgBouncer

**Bottleneck sequence** (order of failure as load increases):
1. Connection pool exhaustion (hits first, ~100-200k DAU)
2. Read replica saturation (next, ~300-400k DAU)
3. Write throughput (last, depends heavily on write ratio)

---

## Stage 3 — Planning

Sequence (each step reversible except where noted):

1. **Instrument now** — add query latency metrics and connection pool
   monitoring before any changes. Cannot optimize what is not measured.
   Reversible.

2. **Add PgBouncer** (connection pooling) — addresses bottleneck 1.
   Low risk, high impact. Reversible.

3. **Add read replica** — addresses bottleneck 2. Requires application
   changes to route reads. Partially reversible (replica removal is easy;
   application routing code change is small).

4. **Add Redis caching layer** for hot read paths — reduces replica load.
   Reversible.

5. **Evaluate write bottleneck** only after steps 1-4 — do not
   prematurely shard. Sharding is partially irreversible and expensive
   to undo.

**Dependency:** Step 1 must precede all others. Cannot validate that
steps 2-4 are working without metrics.

---

## Stage 4 — Execution

*Abbreviated for example purposes. In a live session, each step would
include the implementation detail and a verification step.*

---

## Stage 5 — Verification

Before claiming any step is complete:
- Connection pool: measure p99 latency before and after PgBouncer
- Read replica: confirm read queries are routing to replica (query logs)
- Cache: confirm hit rate > 80% for targeted hot paths
- Load test at projected peak (1000 QPS) before declaring readiness

---

## Output Template

```
SITUATION:          50× DAU growth in 12 months; single Postgres + Node.js monolith

CORE TENSION:       Premature optimization (adds complexity before needed) vs.
                    under-preparation (fails under load with no runway to fix)

RECOMMENDATION:     Instrument first. Then: PgBouncer → read replica → cache.
                    Do not shard preemptively.

RATIONALE:
  1. Instrumentation is free and cannot be skipped; all other decisions depend on data
  2. Connection pooling addresses the first failure point at lowest risk
  3. Read replica addresses the second failure point; most reads are cacheable
     which reduces replica pressure further

RISKS:
  - Replication lag under write bursts (M, H) — monitor and alert on lag > 1s
  - Cache invalidation errors on write paths (M, M) — use cache-aside pattern,
    not write-through, to avoid stale reads
  - Team lacks operational familiarity with PgBouncer (L, M) — well-documented,
    low operational surface

NEXT ACTION:        Add pg_stat_statements and connection count monitoring
                    to the current production instance this week.

ADVERSARIAL CHECK:  This advice assumes the bottleneck is the database layer.
                    If the monolith itself has CPU-bound processing or memory
                    leaks, database scaling solves nothing. Instrument both
                    application and database before concluding the DB is the
                    constraint.
```
