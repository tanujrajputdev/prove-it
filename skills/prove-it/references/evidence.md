# Evidence: how to grade any status

Use this vocabulary in every review, so "done" always means the same thing.

## The evidence ladder

Grade every claim of "works" or "fixed" by the strongest evidence behind it. Higher rungs beat lower ones.

| Grade | Meaning | Example |
|---|---|---|
| **Observed in production** | Seen working in the live system, with the build identity recorded | A real purchase on the live site granted the plan; checked in the database and on the receipt |
| **Real data** | Verified against real or production-shaped data | A query over last month's events confirms the metric's formula |
| **On the live path** | A test drives the real entry point and asserts what users see; it would fail if the fix were deleted | An end-to-end test through the actual endpoint, not the helper function |
| **Build artifact** | Verified in the built package or deployed bundle | The shipped bundle contains the new string; the build includes the migration |
| **Code or local only** | Read in source, or passed unit tests, or ran on a laptop | Unit tests on a module; a local load test |
| **Inferred** | Reasoned from source without running it | "This path should reject expired tokens" |
| **Team-reported** | Someone said so | A status board, a PR title, a chat message |
| **Unverified** | Not checked. An honest result | |
| **Contradicted** | Evidence shows the opposite | The policy says no analytics; the network trace shows an analytics call |
| **Not found** | Looked in the right place and it isn't there | Only valid if you searched the right repository and build |

Rules:
- **"Code or local only" never closes a fix** for a control, metric, entitlement, policy, security decision, privacy behaviour, financial calculation or anything a user reads as true. It needs at least "on the live path".
- **A claim that something is absent needs the right tree.** If the relevant repository, service or build wasn't included, the answer is "unverified", not "not found".
- **Some things only production can show**, such as live database access policies, real payouts or real renewals. Mark them unverified until then; don't let a source reading stand in.
- **Don't score operational controls highly from source reading alone.** Something that only shows itself under load, failure or a real incident needs observation.

## Test dispositions

Every acceptance case gets one of four results.

| Result | Meaning |
|---|---|
| **PASS** | Ran against the named build, met the stated invariant, evidence stored |
| **FAIL** | Ran and did not meet it |
| **BLOCKED** | Can't run yet: missing access, decision, environment or dependency (say which) |
| **NOT RUN** | Not attempted. "The runbook is ready" is NOT RUN |

A screenshot of a dashboard alone is not evidence for a change to money or entitlements. Compare the persisted effects, not just what a handler returned.

## Verdicts for a stage

- **GO:** every criterion for this stage passed, and the signers have signed.
- **CONDITIONAL GO:** named conditions, each with an owner and a deadline, and the residual risk accepted by a named person. A conditional pass never overrides an unapproved legal obligation, a missing merchant capability, an unknown money movement, a duplicate charge or an untested recovery path.
- **NO-GO:** say why, what is not wrong, and the shortest honest path to GO.

## Release identity

Before any review or test run, record what you are judging. A judgement without identity may be about the wrong thing.

- Source: repository, branch and commit for every component, including stacked or unmerged branches.
- Deployed: deploy ID and the commit it actually runs, per service, read from the running system where possible.
- Clients: each app or extension version live in each store, and whether it matches the tested build.
- Data: schema or migration version.
- Configuration: price and product IDs, feature switches, live or test mode.
- Time: when the review started and ended.

Any blank is written down with why it is blank and who can fill it. Re-check identity at kickoff and again before promotion.

Two acceptances are different:
- **Build acceptance:** does this exact artifact behave correctly?
- **Release acceptance:** does what we are shipping match the artifact we tested?

## The three kinds of truth

When a review matters, ask all three:

1. **Production truth:** what is actually running now? Ask production.
2. **Rebuild truth:** what would exist after rebuilding from source control? A clean rebuild must keep the same protections, so settings applied by hand are a risk.
3. **Reachability truth:** does the running system actually call the code believed to be correct? Ask the running system.

## Evidence records

For anything that gates a stage, keep a record:
- task or case ID, date, reviewer;
- environment and mode (test or live), with the build identity;
- what was done, in order, including the failure injected;
- expected versus actual, for every affected record (balances per account, per lot, per currency);
- what the customer saw;
- result (PASS, FAIL, BLOCKED or NOT RUN);
- what this evidence does **not** establish.

Never store secrets, payment credentials, raw user content or unredacted personal data in evidence.

## Severity

Severity comes from the worst plausible case, not from how the issue looks. An "ugly error message" may leak secrets or internal details; check before calling it polish. Tie every severity to the stage it blocks: "blocks paid launch", "fine for a trusted beta, blocks public", "matters at scale".

Finding IDs work well as `<AREA>-<SEVERITY>-<NN>` (for example `BILL-P0-03`), so findings can be tracked across reviews. Record strong areas as positive findings too. Mark fixed findings as closed only with deployed evidence; "merged, not deployed" is its own status.
