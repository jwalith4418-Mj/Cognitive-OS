# Example: Debugging Session

Full pipeline walkthrough applied to a silent data loss bug caused by ORM scope filtering.

---

**Prompt:**
> Our API endpoint is returning 200 OK with an empty array instead of
> the expected results. The same query works fine in our database GUI.

---

## Stage 1 — Decomposition

**Actual question:** Why does the same logical query return data in
the database GUI but not through the API?

**Unstated constraints:**
- Is this intermittent or consistent?
- What is "the same query" — identical SQL, or equivalent application code?
- Is there an ORM involved?
- Is there multi-tenancy or request-scoped filtering?

**Reversibility:** Diagnostic only. All changes are reversible.

---

## Stage 2 — Reasoning

**Mode:** Ranked hypotheses: prior probability × ease to falsify.

This is not a novel problem. Enumerate the known causes of this symptom,
ranked by how often they appear and how cheaply they can be tested.

| Hypothesis | Prior | Ease to Falsify | Test First? |
|---|---|---|---|
| ORM filters differ from raw SQL (tenant ID, soft-delete, scope) | High | High | Yes |
| Query uses different connection / database / schema | Medium | High | Yes |
| Request-level caching returning stale empty result | Medium | High | Yes |
| Async timing — query runs before data is committed | Medium | Medium | Yes |
| ORM N+1 returning correct count but empty relations | Medium | Medium | Next |
| Bug in serialization — data exists but maps to empty | Low | Medium | Next |
| Index not covering the query path used by ORM | Low | Low | Later |

**Start with the highest-prior, highest-ease hypotheses.**

---

## Stage 3 — Planning

1. Log the exact SQL emitted by the ORM (not the application query — the
   actual SQL with bound parameters). Most ORMs have a debug/log mode.
2. Run that exact SQL, with those exact parameters, directly against the
   database. Does it return data?
3. If yes: the application layer transforms or filters the result.
4. If no: the ORM is generating different SQL than you expect.

**Do not proceed to hypothesis 5-7 until hypotheses 1-4 are falsified.**

---

## Stage 4 — Execution (4 phases)

**Phase 1 — Root Cause: Reproduce and instrument**

```javascript
// Enable ORM query logging (example: Sequelize)
const sequelize = new Sequelize(config, {
  logging: (sql, timing) => console.log(sql, timing)
});
```

Run the failing request. Capture the SQL.

**Phase 2 — Pattern: Compare working vs. failing**

```sql
-- What the GUI runs:
SELECT * FROM orders WHERE user_id = 42;

-- What the ORM emits (captured from logs):
SELECT * FROM orders WHERE user_id = 42 AND deleted_at IS NULL AND tenant_id = 7;
```

Difference identified: ORM applies soft-delete scope and tenant filter.
The GUI does not apply these filters. The data exists but is soft-deleted
or belongs to a different tenant.

**Phase 3 — Hypothesis: Confirm**

```sql
-- Verify: does the record have deleted_at set?
SELECT id, deleted_at, tenant_id FROM orders WHERE user_id = 42;
```

Result: `deleted_at = '2024-03-15 14:22:00'`

Hypothesis confirmed. Data is soft-deleted.

**Phase 4 — Implement: Fix the class, not the instance**

The instance fix: undelete the specific record.
The class fix: determine why the record was soft-deleted. Was it
intentional? Is the delete path correct? Is the UI showing users
data they believe exists but has been deleted?

**Do not only fix the instance. The class is the actual bug.**

---

## Stage 5 — Verification

```sql
-- After fix: confirm the API now returns data
-- AND confirm the deleted_at behavior is intentional for this record
SELECT id, deleted_at FROM orders WHERE user_id = 42;
-- Expected: deleted_at IS NULL (or intentionally set)
```

Run the original failing request. Confirm 200 OK with data.

---

## Output Template

```
SITUATION:          API returns empty array; same logical query returns
                    data in database GUI

CORE TENSION:       Fix the specific record vs. fix the class of bug
                    (soft-delete scoping applied inconsistently)

RECOMMENDATION:     Restore the record if deletion was unintentional.
                    Audit all endpoints that query this table to confirm
                    soft-delete scoping is applied consistently.

RATIONALE:
  1. Root cause is confirmed: ORM applies deleted_at IS NULL scope
     that the GUI does not apply
  2. The immediate symptom is one record; the class is inconsistent
     scope application across query surfaces
  3. Fixing only the record leaves the class unfixed — it will recur

RISKS:
  - Other records with same condition (H, H) — run count query now
  - Soft-delete is intentional and this is a permissions bug instead (M, H)
    — confirm with product/data owner before restoring
  - Restoring without audit trail (L, M) — log the restoration

NEXT ACTION:        Run: SELECT COUNT(*) FROM orders WHERE deleted_at IS NOT NULL
                    to determine scope of affected records before any restoration.

ADVERSARIAL CHECK:  This assumes the deleted_at scoping is a bug. If the record
                    was correctly soft-deleted and the user should not see it,
                    then the real bug is in the GUI, which is showing data that
                    should be hidden.
```
