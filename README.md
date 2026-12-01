# Prove it

**A review skill for Claude Code that refuses to call anything done without evidence.**

Before real users, real money or a public claim depend on your work, `prove-it` reviews it the way a demanding senior reviewer would. It separates what is true from what is believed, grades every status by the evidence behind it, and tells you plainly what has to happen before the next stage.

```
Built is not passed.  Merged is not deployed.  A fallback is not a success.
```

---

## Why this exists

Most launch problems aren't hard bugs. They're things everyone believed were finished:

- A fix that passed its tests, but nothing on the live path ever called it.
- A "merged" security patch that production wasn't running.
- Billing that charged customers for failed results because success was guessed from an error message.
- A status board showing half the payment work done when none of it had passed acceptance.
- An AI feature that played it safe by handing back the user's input unchanged, and stopped doing the job people came for.

`prove-it` was distilled from six months of reviews, audits and release manuals written for a real product as it went from a solo build to taking money. Every rule in it caught a real problem at least once. The examples are anonymised and generalised; the lessons are not softened.

It is also built to avoid the opposite failure: endless rigour. Every check it asks for names the stage it protects and what skipping it would cost. A product with no users needs users more than another governance document.

## What it reviews

| Mode | Use it when you ask |
|---|---|
| **A. Plan or spec** | "Review my plan before I build it" |
| **B. "Is this done?"** | "I fixed it, can I close the ticket?" · "Review this PR" |
| **C. Readiness / go-no-go** | "Can we launch?" · "Are we ready for beta?" · "What's left?" |
| **D. Money** | Pricing, catalogs, Stripe or any billing, credits, subscriptions, refunds, disputes, webhooks |
| **E. Claims and privacy** | "Does our website match the product?" · privacy policy, terms, store listings |
| **F. Full audit** | "Audit this codebase" · "Find everything that could hurt us" |
| **G. AI quality** | An AI feature's output quality, a model change, or an evaluation plan |
| **H. Write it up** | Launch plans, release manuals, decision memos, readiness reviews, status reports |

You don't have to say "review". It's meant to step in whenever you're about to merge, deploy, open sales, publish a claim or tell someone "it's done".

## The eleven rules

1. **Built is not passed.** "Implemented" and "passed acceptance" are reported separately.
2. **A fix is closed only when the live path runs it.** The test that counts would fail if the fix were deleted.
3. **Merged is not deployed.** What's running in production, at which version, and how do you know?
4. **Never invent a value to fill a gap.** Unknown prices, dates, owners and costs stay visibly unknown.
5. **Separate decisions from tasks.** Engineering can't close a commercial, legal or policy question.
6. **Every public claim must match what is deployed.** A false claim blocks launch like a bug does.
7. **Money and entitlements move only on explicit state.** Failed output costs the customer nothing.
8. **Controls must refuse, not just alert.** A spend limit that only logs is not a limit.
9. **Ship the cheap, safe repair first.** Never hold it hostage to the ambitious rebuild.
10. **Say what your evidence does not show.** "Not verified" is an honest result.
11. **A safety fallback is not the product.** Fail closed while it's unsafe; don't let the fallback become the normal experience.

The full set of 53 principles, each with the reason and a check, is in [`skills/prove-it/references/principles.md`](skills/prove-it/references/principles.md).

## What a review looks like

Every review keeps the same shape, so a busy reader gets the truth in the first ten lines:

1. **Verdict first**, with the stage it applies to, and the one thing that blocks the most.
2. **What is genuinely strong**: specific, not polite.
3. **Your own claims, graded** one by one: correct, too broad, too absolute, unsupported or inconclusive.
4. **Findings**, most severe first. Each has an ID, a severity tied to the stage it blocks, where it is, how it was established and what that does *not* show, the fix, and how the fix will be proven.
5. **Decisions needed**, kept apart from tasks, each with an owner and a recommendation.
6. **Next steps in order**, cheapest high-value repair first.
7. **What was not checked**, and why.
8. **The standard, in one sentence.**

Statuses use one vocabulary throughout: an evidence ladder from *team-reported* up to *observed in production*, and four test results: **PASS**, **FAIL**, **BLOCKED** and **NOT RUN**. "The runbook is ready" is NOT RUN.

## Install

### As a Claude Code plugin

```
/plugin marketplace add tanujrajputdev/prove-it
/plugin install prove-it@prove-it
```

### As a standalone skill

Copy the skill folder into your personal or project skills directory:

```bash
git clone https://github.com/tanujrajputdev/prove-it.git
cp -R prove-it/skills/prove-it ~/.claude/skills/        # every project
# or
cp -R prove-it/skills/prove-it .claude/skills/          # this project only
```

The folder follows the standard `SKILL.md` layout, so other agents that read Agent Skills can load it too.

## Use it

Ask in plain words. Claude loads the skill when the request fits:

- *"We're opening paid plans next week. Here's our status. Are we good to go?"*
- *"I fixed the conversion-rate bug and the PR is merged. Can I close the ticket?"*
- *"Set up our new pricing tiers and credit packs in Stripe."*
- *"Here's our test plan for the new AI rewrite feature. Is it good to run?"*
- *"Audit our privacy policy against what the app actually sends."*

To call it explicitly, name it: *"Use prove-it to review this release."*

When it has access to your repository, it reads the code paths, runs read-only commands and checks the deployed version before judging. It doesn't change production, spend money or handle secrets while reviewing.

## What's inside

```
skills/prove-it/
├── SKILL.md                      the reviewer: rules, modes, review shape, tone
├── references/                   loaded only when a mode needs them
│   ├── principles.md             53 principles with reasons and checks
│   ├── evidence.md               evidence ladder, test results, release identity
│   ├── gates.md                  what each stage needs, from trusted beta to scale
│   ├── money.md                  catalogs, payments, credits, refunds, reconciliation
│   ├── acceptance-tests.md       hostile permutations for stateful flows
│   ├── claims-privacy.md         public claims, privacy by observation, legal basics
│   ├── reliability-ops.md        day-one controls, recovery, incidents, on-call
│   ├── ai-quality.md             fidelity contract, check-repair-fallback, evaluation design
│   ├── audit-method.md           running a full multi-domain audit
│   ├── questions.md              a bank of probing questions by area
│   ├── failure-patterns.md       52 real failure patterns and the rule each taught
│   └── templates.md              16 document templates, from launch plan to claim assessment
└── evals/                        7 test cases with the outcome a good review must reach
```

## Test cases

`skills/prove-it/evals/` holds seven cases, each a realistic request plus the outcome a good review must reach:

| Case | What it checks |
|---|---|
| `fix-not-on-live-path` | A "fixed" metric that the dashboard never calls |
| `credit-billing-by-text` | Billing decided by searching an error message |
| `paid-launch-status-overclaim` | "Ready to launch" from a task tracker and a green CI |
| `pricing-plan-gaps` | A catalog with invented prices and existing customers forgotten |
| `users-before-more-audits` | More audits planned for a product with almost no users |
| `ai-fallback-as-product` | An AI feature that hands long inputs back unchanged and calls it done |
| `ai-eval-plan-gaps` | An AI evaluation plan with leaky, unblinded, gameable rules |

**Status:** the cases are written but haven't been benchmarked against a no-skill baseline yet. Results will be published here once they exist, with their sample sizes. A review skill that says "built is not passed" shouldn't claim otherwise about itself.

## Limits

- It's a reviewer, not a certifier. A review is evidence within what it checked, and it says what it didn't check.
- It can only verify what it can see. Without access to production, production behaviour stays *unverified*.
- It doesn't give legal, tax or financial advice. It flags where you need a qualified person and keeps those as decisions with owners.

## Contributing

Issues and pull requests are welcome, especially:

- a real failure pattern, generalised, with the rule it taught;
- a test case where the skill missed something a good reviewer would catch;
- a place where it asks for ceremony that doesn't protect anything.

Please keep examples anonymised: no customer data, internal identifiers or secrets.

## License

[MIT](LICENSE)
