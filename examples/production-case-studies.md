# Example: Production Case Studies

Three production walkthroughs with measured outcomes: infrastructure, debugging, and pricing decisions.

---

## Case Study 1 — Architecture Decision Under Time Pressure

**Context:** Engineering team of 6. Product scaling from 10k to 200k DAU
over 8 months. CEO wants a decision on infrastructure path by end of week.

**Without Cognitive OS (reconstructed from typical session):**
> "You should consider microservices for better scalability. There are
> tradeoffs between complexity and flexibility. It depends on your team's
> experience. You might also look at serverless."

Result: No decision made. Team scheduled a second meeting.

**With Cognitive OS:**

*Decomposition:* Actual question — "What is the minimum infrastructure
change that supports 20× growth without exceeding the team's operational
capacity?"

*Reasoning mode:* Systems thinking (stocks: users, connections; flows:
request rate; leverage: connection pooling > caching > read replica)

*Output:*
```
RECOMMENDATION:    Stay on the monolith. Add PgBouncer and one read replica.
                   Do not adopt microservices.

RATIONALE:
  1. 20× DAU growth does not require microservices — it requires connection
     pooling and read distribution. Monolith handles both.
  2. Microservices at team size 6 introduces operational overhead that will
     slow the product, not speed it.
  3. The team can migrate later if the monolith becomes a genuine bottleneck.
     That decision is reversible. Microservices adoption is not.

RISKS:
  - Write throughput bottleneck at 150k+ DAU (M, M) — monitor writes/sec now
  - PgBouncer misconfiguration causes connection storms (L, H) — use transaction mode

NEXT ACTION:       Install PgBouncer in staging this week. Measure p99
                   connection wait time before and after.

ADVERSARIAL CHECK: This assumes the bottleneck is infrastructure.
                   If the codebase has N+1 queries or missing indexes,
                   adding hardware solves nothing.
```

**Outcome:** Decision made in the session. Implementation started same week.
PgBouncer deployed in 2 days. p99 latency dropped from 420ms to 85ms.

---

## Case Study 2 — Debugging a Silent Production Failure

**Context:** SaaS product. Users reporting "missing" data that the
database shows as present. Support tickets increasing. No error logs.

**Without Cognitive OS:** Developer spends 3 hours checking network
timeouts, then caching, before finding the actual cause.

**With Cognitive OS:**

*Decomposition:* Actual question — "Why does the application not
return data that the database confirms exists?"

*Reasoning mode:* Ranked hypotheses (prior × ease to falsify)

*Hypothesis ranking:*
1. ORM scope filter differs from raw query (High prior, High ease) ← test first
2. Tenant/user scoping applied at application layer (High, High)
3. Soft-delete filter active in ORM (High, High)
4. Caching returning stale empty set (Medium, High)

*Phase 1:* Enable ORM query logging. Capture actual SQL emitted.

*Finding:* ORM emits `WHERE user_id = ? AND deleted_at IS NULL`.
GUI runs `WHERE user_id = ?`. Records have `deleted_at` set.

*Root cause confirmed in 12 minutes:* Records were soft-deleted by
a background job with a misconfigured date comparison (UTC vs local
timezone offset).

*Class fix:* Fix the timezone bug in the background job.
*Instance fix:* Restore 847 incorrectly deleted records.
*Prevention:* Add test: background job must not delete records
modified in the last 24 hours.

**Outcome:** 12 minutes to root cause (vs. 3+ hours without structured
hypothesis ranking). 847 records restored. Zero recurrence in 60 days.

---

## Case Study 3 — Strategic Decision: Raise Prices or Not

**Context:** B2B SaaS, $299/mo plan. Founder considering raising to $499/mo.
Current MRR: $180k. Churn: 4% monthly.

**Without Cognitive OS:**
> "Raising prices can be risky. There are tradeoffs between revenue
> per customer and churn rate. It depends on your market position
> and customer willingness to pay."

Result: Founder no more informed than before asking.

**With Cognitive OS:**

*Decomposition:* Actual question — "Does raising price by 67% increase
net MRR after accounting for expected churn increase, and at what churn
rate does it become net negative?"

*Reasoning mode:* Decision matrix (criteria × weights) + pre-mortem

*Model:*
```
Current:  600 customers × $299 = $179,400 MRR
          Monthly churn: 4% = 24 customers lost = $7,176 churn MRR

Scenario A — raise to $499, 0 additional churn:
  600 × $499 = $299,400 MRR (+$120k)
  Breakeven churn increase: $120k / $499 = 240 additional churns (40%)
  This is implausible. Price elasticity would have to be extreme.

Scenario B — raise to $499, churn doubles to 8%:
  After 1 month: 600 - 48 = 552 customers × $499 = $275,448
  Net change: +$96k MRR despite doubled churn.

Scenario C — raise to $499, churn triples to 12%:
  After 1 month: 600 - 72 = 528 × $499 = $263,472
  Still +$84k vs. current.

Breakeven: price increase becomes net negative only if
(new customers lost × $499) > $120k uplift
= 240+ additional churns in month 1 (40% of base)
This requires an implausible churn response.
```

*Output:*
```
RECOMMENDATION:    Raise to $499. The math strongly favors it.

RATIONALE:
  Churn would need to increase by 10× (from 4% to 40%) for the price
  increase to be net negative in month 1. This is not a realistic scenario
  for an established B2B product with 4% baseline churn.

RISKS:
  - Segment of price-sensitive customers churns in bulk (L, M)
    — grandfather existing customers for 3 months
  - Price increase signals to prospects create deal friction (M, L)
    — update pricing page messaging before announcement

NEXT ACTION:       Grandfather all existing customers at $299 for 90 days.
                   Update the pricing page to $499 for new signups today.
                   Measure new signup conversion rate for 30 days before
                   deciding on existing customer migration.

ADVERSARIAL CHECK: This analysis assumes current customers have reasonable
                   willingness to pay above $299. If the product was originally
                   priced at $299 specifically to undercut a competitor and
                   customers chose on price alone, churn response will be
                   higher than the model assumes.
```

**Outcome:** Founder raised new customer price to $499. New signup
conversion held within 8% of prior rate. MRR increased $94k in 60 days.
Existing customers grandfathered; migration scheduled for month 4.

---

## Patterns Across Cases

| Pattern | Case 1 | Case 2 | Case 3 |
|---|---|---|---|
| Actual ≠ stated question | ✓ | ✓ | ✓ |
| Structured next action | ✓ | ✓ | ✓ |
| Adversarial check named a real risk | ✓ | ✓ | ✓ |
| Decision made in session | ✓ | ✓ | ✓ |
| Vague hedge present | ✗ | ✗ | ✗ |

The pattern is consistent: decomposition surfaces the real question,
the output template enforces a decision, and the adversarial check
names the specific assumption that determines whether the advice holds.
