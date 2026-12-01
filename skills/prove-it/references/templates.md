# Templates

Documents a demanding reviewer asks for, with the sections each needs. Fill them with facts; leave unknowns visibly unknown.

## Contents
1. Readiness review
2. Consolidated launch plan
3. Status against requirements
4. Decision memo
5. Release manual (for a release that touches money)
6. Ticket with acceptance case
7. Release decision record
8. Evidence record
9. Developer's first review request
10. Change brief (scoped work for a builder or agent)
11. Hand-off note
12. Findings register
13. Incident record
14. Gate run report (pre-registered evaluation)
15. AI release check results (per case)
16. Claim assessment

---

## 1. Readiness review

- **Verdict** for the named stage: GO, CONDITIONAL GO or NO-GO, plus the one thing that blocks the most.
- **Checked against:** the exact build identity, and whether this review is already behind the repository.
- **What is genuinely strong.**
- **Assessment table**, *Dimension | Current assessment*, in plain words (very strong · strong · much improved · incomplete · not yet proven · unresolved · weak). Typical dimensions:
  - core engineering, testing discipline, data and access-control integrity, client reliability;
  - release evidence, production truth, payment verification, privacy and data truth;
  - product-quality measurement, recovery, organisational redundancy, support and refund policy.
- **The most important finding**, generalised into a named class if it is one.
- **Findings**, by severity and the stage each blocks (template 12).
- **What remains, and why it is finite**, as a short list of verbs ("connect, certify, reconcile, prove").
- **Decisions needed**, with owners.
- **What this review did not check.**

## 2. Consolidated launch plan

Use when a reviewer asks for "one plan".
- **Header:** who it's for (and what each owns), from, date, what it replaces, and a status line ("draft; nothing here authorises a release").
- **§0 Corrections:** what earlier documents got wrong, and the build each existing piece of evidence ran on.
- **§1 The offer:** the catalog and proposals, with economics: planning assumptions, then measured figures, then remaining uncertainty.
- **§2 Decisions (not code):** *# | Decision | Owner | Recommendation*.
- **§3 Status per requirement:** *Item | Acceptance case | In this release? | Built today | Needed for this scope*. Open with "nothing has passed against a release candidate yet" if that's true.
- **§4 Ordered work plan:** *# | Work | Days | Depends on*, then total, calendar and dependency order. Decisions come first.
- **§5 Evidence required for release:** exact release candidate, test environments, dispositions, named tests, reconciliation columns.
- **§6 Versions:** *Component | Today | Release candidate*.
- **§7 Rollback, customer remedy, support:** stop selling without stopping service, a remedy per failure type, a named support owner, response window, refund authority, alert routing.
- **Appendices:** changed assumptions, and the queries behind every number, with their results.

## 3. Status against requirements

Use to answer a reviewer's checklist or manual honestly.
- **Header:** for, from, date, **checked against** (exact versions and test runs).
- **In short**, then a **correction** paragraph if earlier statements overstated progress.
- **Table:** *Requirement | What it asks | Where we are | Gap → proposal*. Legend: built and tested · partly built · not built · moved to a third party.
- Out of scope for this release; what's outside the code (legal, merchant, finance, signers); the proposal (done now / bigger than first thought / pilot / after the pilot).
- **Questions for the reviewer**, each one a decision only they can make.

## 4. Decision memo

- **Header:** for, from, **why now** (which gate it blocks), **what's needed** ("a yes, a no or an amendment; nothing here needs code").
- **Per decision:**
  - the problem, with a contradiction table where surfaces disagree;
  - the recommended option or wording, verbatim;
  - the risk of leaving it, and whether it unblocks or delays (with the cost in days);
  - ☐ Approve · ☐ Approve with amendments · ☐ Reject, with a date and a signer.
- **Close with:** what was found while checking, and what happens after sign-off (one change per decision).
- **Acceptance:** the document loses "draft" and gains a version, an effective date and a named approver.

## 5. Release manual (for a release that touches money)

One reading copy for every role: developer, coding agent, product owner, finance, tax, support, release manager.
- **Decision verdict** at the top (for example, "not yet authorised for live sales"), and a note that required items are build instructions, not statements that they exist.
1. **The decision this system must support.** One sentence naming the seller, offers, currency, payment method, eligible customers, market and tested release. Split it into independent determinations, each with who may sign it. Record the baseline identity and the first deliverable: one vertical slice.
2. **Accounts and authority:** *Resource | Setup and restrictions | Acceptance evidence*, for the seller and treasury, the payment processor, the bank and tax setup, hosting and backups, providers, support and alerts, source control and releases. Record IDs and vault references, never secrets.
3. **Commercial contract and customer experience:** the catalog, then each screen with the states and words it must show.
4. **Implementation contracts:**
   - which system is authoritative for which facts;
   - entities and their minimum fields;
   - API and event contracts (*action | input → result | failure behaviour*);
   - transaction recipes;
   - deploy, observe, scale and recover;
   - capacity.
5. **Finance:** records per event, reports with their cadence and their response when a control fails, and the period-close order.
6. **Markets:** default deny, the record per market, re-evaluation triggers.
7. **Tickets and acceptance cases** (template 6).
8. **Expected results for test fixtures**, labelled "not evidence that staging passed".
9. **First-slice coding instructions.**
10. **Acceptance procedure, incidents and the release decision record** (template 7).
11. **Sources and evidence boundaries:** what each source can and can't establish.

## 6. Ticket with acceptance case

- `ID · title`
- **Stage** (foundation → first release → later options → expansion)
- **Accountable:** roles that must become named people before going live
- **Depends on:** ticket IDs
- **Build:** what to implement, including what to reject
- **Acceptance:** 3–5 hostile permutations and one invariant (see `acceptance-tests.md`)
- **Required evidence**
- **Status:** starts at NOT VERIFIED

## 7. Release decision record

- The scope sentence: seller, offers, currency, payment method, market, buyer type, cohort.
- Gate table, *Gate | Who signs | Minimum evidence | Status*, for gates A–F (`gates.md`).
- Record fields: environment, price IDs, release commit, schema version, terms and tax versions, signers, time, evidence links.
- Time-limited exceptions, cohort limit and expiry.
- What reopens which gate.

## 8. Evidence record

- ID, date, reviewer; environment, mode and build identity.
- Steps in order, including any failure injected.
- Expected versus actual for every affected record.
- What the customer saw.
- Result: PASS, FAIL, BLOCKED or NOT RUN.
- **What this does not establish.**

## 9. Developer's first review request

Before building the rest, a developer brings:
- the diff, plus evidence for one closed vertical slice, with the client disconnected mid-flow;
- the effect happening exactly once;
- a hold released correctly on a rejected result;
- supplier cost recorded independently;
- a statement: **implemented / simulated / tested against real services / blocked by owner decisions**.

## 10. Change brief

For handing scoped work to a builder or a coding agent.
- **Decision and intended outcome:** what success means, what may legitimately stay the same, and the honest limit of what tests can prove.
- **Scope:** included · excluded · **existing controls that must be preserved** (changing those needs its own reviewed change).
- **Stages:** the cheap repair first, then refinement; the first is never held hostage to the second.
- **Evidence baseline:** the commit inspected, what to capture before changing anything, and before blaming production.
- **Evidence register:** *ID | Finding | Evidence | Limit*.
- **Acceptance tests,** labelled "requirements, not passing results".
- **Don't list:** what not to do, and what to flag rather than act on.
- **On completion:** every file touched, and every deviation found.

## 11. Hand-off note

- TL;DR: the change, and what's needed from the reader.
- How to get it (commands).
- Why it came up: the trigger and the root cause.
- Changes: *# | Area | Was | Now*.
- New enforcement rules.
- Deliberately not changed, and why (including retractions).
- Verified versus not verified.
- Risks when merging.
- Remaining work toward the milestone.
- Open items, phrased neutrally for agreement.

For an ownership hand-over, start with "Start here: your first moves", say who confirms what, list the standing rules (privacy, money, secrets, branches), and record decisions where the next builder's tools will read them.

## 12. Findings register

*ID | Severity and the stage it blocks | Finding | Where | How established | Limit | Fix | Closed when | Status*

- Status values: open · fix merged, not deployed · verify · closed (with deployed evidence) · deferred to stage X · closed as false.
- Keep positive findings too.
- Retire closed findings explicitly in later reviews.

## 13. Incident record

- Preserved IDs and the cutoff time.
- Affected population.
- Incident lead and support owner.
- Customer remedy.
- Compensating entries.
- Notification.
- Replay and re-reconciliation.
- Evidence to reopen: customers made whole, a regression test, independent approval.

## 14. Gate run report (pre-registered evaluation)

- **Header:** tasks × repeats, models, estimated cost (approved before running).
- **Rules,** fixed before the run and checked on fake results.
- **One row per item:** each run's verdict, and the result.
- **A decision line** against the pre-set rule, and a **next step** line.
- **The judge's reasons for every loss.**
- **What this run does not establish.**

## 15. AI release check results (per case)

**Header:** the exact build (commits, model versions, instruction versions), the date the candidate was frozen, the pass rules fixed before the run, and the estimated and actual cost.

*Case | Author | Transformed or fallback (and why) | Repair attempts | Check findings | Fidelity review (by the author) | Useful change? | Blind answer outcome (win, loss, useful tie, neither, n/a) | Total latency | Total supplier cost (every call) | Customer charge | Notes and uncertainties*

- Intent notes come from each case's own author, written before any output was seen.
- Totals give wins, losses, useful ties, "neither useful" and fallbacks on separate lines. Fallbacks never count toward usefulness.
- Regression cases (every known failure) get their own table, run on the same build.
- End with what this run does not establish: sample size, kinds of input not covered, judge limits.

## 16. Claim assessment

For answering a builder's explanation of a result, one statement at a time.

*Statement | Assessment (correct, too broad, too absolute, unsupported, inconclusive) | Why, in one line | What would settle it*

- Quote each statement as the builder made it.
- Close with what you agree with, what you don't, and what you haven't verified yourself.
