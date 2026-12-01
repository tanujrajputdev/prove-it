# Gates: what each stage needs

A stage opens only on evidence from the stage before. Some stages can't be opened by building more: they need real users and real time. Say so when that's the case.

## Contents
- The stage ladder
- Entry criteria by stage
- Gate sign-off record
- The controlled paid pilot
- Expansion
- When to say "good enough for this stage"

## The stage ladder

1. **Internal:** the team only.
2. **Trusted beta:** a small named group (often 25–50 people), one surface, about a week, then a decision to expand.
3. **Public beta:** anyone can sign up; no money yet.
4. **Paid pilot:** an allow-listed cohort can pay, with a maximum exposure and a time window.
5. **Paid launch:** open sales in approved markets.
6. **Scale:** each step up in traffic (10× and 100× the current load) is its own judgement.
7. **Teams and enterprise:** new obligations (admin, access control, contracts, data handling).

Each item in a review is either **gating** a named stage or **deferred** to one. Claims about deferred items stay provisional until that stage.

## Entry criteria by stage

### Trusted beta
- **Public claims are true.** Fix or remove any claim the product can't back.
- **Privacy is signed off.** What is collected, sent, stored and kept, confirmed by observation, with the policy matching.
- **Support is real.** A monitored inbox, a stated response target, and a known route for urgent issues.
- **A full journey works end to end** as a new external user on a clean account: install or sign-up, the core action, entitlement consumed, outcome events recorded, quota behaviour, observability, opt-out, and session recovery.
- **Day-one controls exist and refuse traffic** (`reliability-ops.md`).
- **Outcome capture exists**, so the beta teaches you something. Define what a success looks like and how you'll measure it.

### Public beta
Everything for trusted beta, plus:
- the first-run experience works for strangers, on every surface you claim to support;
- measured quality on real usage, with the metric's meaning proven (`ai-quality.md` for AI products);
- abuse and cost limits for anonymous or free users;
- backups proven by a restore; an incident process with named roles;
- a known-limitations page or equivalent honesty about what isn't supported.

### Paid pilot and paid launch
Everything before, plus the money foundation (`money.md`):
- the seller, offers, currency, prices, markets and buyer types explicitly authorised;
- one versioned catalog, re-validated by the server;
- every payment path run end to end, then broken on purpose (`acceptance-tests.md`);
- refund, cancellation, dispute, plan-change and deletion policies written, published and tested;
- reconciliation that ties payments, fees, tax, payouts and entitlements, with unknowns shown as exceptions;
- a stop-selling switch that keeps existing customers served;
- named signers for every gate below.

### Scale
- capacity arithmetic and a measured bottleneck;
- shared state for every limit and counter (no per-process money or abuse limits);
- incident rehearsal, alert routing and on-call;
- recovery tested against the real data size.

## Gate sign-off record

One record per scoped release. Columns: **Gate | Who signs | Minimum evidence | Status**.

| Gate | Signed by | Minimum evidence |
|---|---|---|
| A. Merchant and banking | The account holder authorised to sell, plus whoever owns treasury | Processor account status, payout destination, permissions, approved payment methods |
| B. Commercial and jurisdiction | Product owner, plus a tax or legal reviewer | Currency, prices, product, tax treatment, where buyers may be located, invoice, refund and cancellation wording, filing owner |
| C. Engineering and privacy | Engineering lead, plus **independent** QA | Pinned build and schema, every in-scope case passed, failure drills reconciled, data retention scoped, access checks |
| D. Accounting and support | Finance owner, plus support lead | Balanced records, tax and payout reports, refund access, incident rehearsal |
| E. Controlled paid pilot | A release owner **independent of the implementer** | A–D signed; allow-listed cohort, maximum exposure, time window, switch plan, staffed monitoring, named stop owner |
| F. Expansion | Release owner, finance and product | Evidence from the real pilot, including real payouts and a real renewal; no unexplained differences; capacity headroom |

Rules:
- Role names must become real people before any live sale.
- A developer can sign for engineering only, never for the merchant account or a legal reviewer who hasn't been appointed.
- Gate E authorises a limited pilot only. F is a separate decision.
- A new seller, market, product or payment method, or a material change in tax, billing or data retention, reopens the gates it affects.
- Staging evidence is never presented as live history.

Record fields: seller, environment, country or region, buyer type, product and price IDs, currency, payment method, release commit, schema version, terms and tax versions, named signers, time, evidence links, time-limited exceptions, cohort limit, expiry.

## The controlled paid pilot

A signed checklist before the first real customer pays:
- allow-listed cohort and how people get on it;
- maximum exposure (money and number of customers) and the time window;
- per-offer sales switches, and a rehearsed switch-off mid-checkout;
- staffed monitoring, alert routing and a named person who can stop sales;
- a restore drill result and a rollback duration;
- a daily reconciliation with zero unexplained differences before widening;
- abuse and spend limits;
- an owner for every exception.

Raising the cohort cap is a new decision, not an operational tweak.

## Expansion

Default deny. Approval doesn't transfer across markets, products or payment methods. "The payment processor accepts cards from there" is not approval to sell there. Each new market needs its own record: who sells, where buyers are, what tax applies, what the invoice and refund look like locally, and who monitors it.

## When to say "good enough for this stage"

A review that never ends is its own failure. Close it when:
- every criterion for **this** stage is PASS, or BLOCKED by a decision whose owner has accepted the risk in writing;
- deferred items each name the stage that will require them;
- the residual risks are listed with their owners.

Then say clearly: this is ready for this stage, and here is what the next stage will need.
