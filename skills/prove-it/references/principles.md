# Principles

Each principle has the rule, why it matters, how to check it, and an example drawn from a real launch. Most came out of reviews of one product that went from a solo build to taking money. They recurred because they kept catching real problems.

## Contents

- Truth and evidence: 1–9
- Decisions and ownership: 10–16
- Money and entitlements: 17–24
- Claims and privacy: 25–28
- Reliability and operations: 29–34
- Quality and measurement: 35–44
- Process: 45–53

---

## Truth and evidence

### 1. Built is not passed
- **Rule:** report "implemented" and "passed acceptance" as separate facts. Only an acceptance check run against the exact release users get, with stored evidence, counts as passed.
- **Why:** builders' labels drift optimistic. A status board showed close to half the payment items done, but measured against a reviewer's standard (passed with evidence), none was. The plan behind it grew from about a week to about two months once status was told truthfully.
- **Check:** for every "done", ask what evidence exists, from which build, and who reviewed it.

### 2. A fix is closed only when the live path runs it ("orphaned correctness")
- **Rule:** correct code that nothing on the authoritative path calls is not a fix. A fix closes only when a test drives the real entry point and shows the corrected logic produces what people see.
- **Why:** a corrected metric module passed 23 unit tests, but no code imported it. The founder's go/no-go number kept coming from the old, wrong logic while CI stayed green. The reviewer named the class "orphaned correctness" and made it a standing rule.
- **Check:** "would this test fail if the fixed module were deleted from the deployment?" If not, the test proves nothing about the product.
- **Covers:** controls, metrics, entitlements, policies, classifiers, security decisions, privacy behaviour, financial calculations, anything a user reads as true.

### 3. Merged is not deployed, and deployed is not observed
- **Rule:** track merged, deployed and observed-in-production as separate states. Close a fix only with evidence from the running artifact.
- **Why:** a security fix merged and the deploy log said "success", but production served a commit two merges behind. Elsewhere, a merged fix sat behind eight undeployed commits for days while docs said "merged".
- **Check:** read the running version (a health or version endpoint, the store listing version, the deployed bundle) and compare it to the commit you think you shipped.

### 4. Pin the exact release before judging anything
- **Rule:** every review, test run and piece of evidence names the exact build it ran on: commits, deploy IDs, client versions, schema version, price configuration.
- **Why:** two security reviews ran on a stale local copy, reported "clean", and missed a high-severity flaw that a review of the current main branch found. An audit of the wrong website repository "found" two P0 problems that didn't exist.
- **Check:** before reviewing, record the identity. If it changes mid-review, re-check what you concluded.

### 5. Unknown is not zero
- **Rule:** an unknown value stays visibly unknown. It never defaults to zero, "free plan", "$0 cost" or any other flattering answer.
- **Why:** plausible defaults are the most dangerous wrong numbers because nobody questions them. A popup showed "0 of 30 used · Free plan" to a paying customer whenever the usage call hadn't answered yet.
- **Check:** for each computed figure, what does the system show when an input is missing, late or failed?

### 6. Say what the evidence does not show
- **Rule:** every finding and every result carries how it was established and its limit.
- **Why:** evidence without stated limits gets read as proof, and nobody re-checks it. A local load test is evidence about a laptop, not production, "no matter how good the numbers look".
- **Check:** each claim of "verified" names the method (read the code, ran a test, observed production, real data) and what it does not cover.

### 7. Status comes from evidence, not a board
- **Rule:** derive readiness from evidence, not from a list someone updates by hand. Treat the team's self-reported status as hypotheses, and treat contradictions between their own documents as findings.
- **Why:** boards go stale in both directions. One showed a handful of tasks complete while several more had already shipped. An incident runbook was wrong on most of its key facts, and that is what an on-call engineer would read at 3 a.m.

### 8. Revise your own verdict out loud
- **Rule:** when evidence changes, say "this changes my earlier conclusion" and say why.
- **Why:** a reviewer who quietly updates loses trust; one who corrects in the open shows the standard applies to them too.

### 9. Grade each claim on its own
- **Rule:** when a builder explains a result, take the statements one at a time and grade each: correct, too broad, too absolute, unsupported or inconclusive. Say what you have not verified yourself.
- **Why:** an explanation that is half right gets accepted or rejected whole. "It no longer drops things" is too absolute: at most, it wasn't observed in that test set. "One better, one worse, one tie" is inconclusive, not a result.

## Decisions and ownership

### 10. Separate decisions from tasks
- **Rule:** keep commercial, legal, policy and product decisions in their own list, each with a named owner and a recommendation. Engineering prepares evidence; it doesn't close these questions.
- **Why:** an unowned decision blocks launch forever, or gets made silently by whoever is at the keyboard. A reviewer's paid-launch reply was written specifically to separate "remaining commercial inputs" from engineering work.
- **Check:** is each open item blocked by code, by a decision, by an account someone must set up, or by time?

### 11. Never invent a value to fill a gap
- **Rule:** a missing price, currency, allowance, date or owner is an open decision. Don't fill it with an illustration, an older proposal's number or a plausible guess.
- **Why:** placeholders turn silently into live prices and contracts that nobody decided but everyone assumes someone did. "A dollar sign alone is not enough" to record a currency, and an older plan's currency doesn't decide the new one.

### 12. Propose, get the decision, then implement
- **Rule:** bring proposals (such as a full pricing table) back for a decision, then build the approved version. When a decision lands, update the plan, the tests, the customer-facing copy and the release criteria together.
- **Why:** engineering that runs ahead of an open decision gets redone. An entitlement rule (credits resetting on the calendar month) was built and shipped, then reversed a week later in favour of billing-date periods, which meant rework across backend, dashboard and client copy.

### 13. Every gate has a named signer, and builders don't certify their own work
- **Rule:** a gate is signed by named people, after the evidence exists. The person who built or requested something can't be its only approver, especially for money.
- **Why:** without a named owner nobody accepts the risk; without independence a gate is a self-assessment. "Sign-off is the last step, not an available one" while criteria are only "runbook ready, not yet run".

### 14. Flag judgement calls so they can be challenged
- **Rule:** when you make a judgement call, mark it, say how it would be reversed, and ask for explicit agreement where you depart from a literal request.
- **Why:** a buried judgement becomes a hidden decision.

### 15. Separate the requirement, the implementation and the evidence
- **Rule:** when a feature fails, ask what failed: the product requirement, this way of building it, or the evidence about it. A failing implementation blocks that implementation. It doesn't retire the requirement.
- **Why:** a builder measured meaning changes in an AI rewrite of long inputs and concluded long inputs should never be rewritten. The reviewer agreed the failures blocked that implementation, and reopened the requirement with an acceptance contract instead.

### 16. A safety fallback is not the product
- **Rule:** failing closed (returning the input, switching a path off) is right while an implementation is unsafe. Letting the fallback become the normal experience for a class of users is a product failure. Measure how often it fires, and keep the requirement open.
- **Why:** the reviewer used the product as a customer, got his messy input back untouched with a message that made no sense to him, and asked what the tool was for. Safe and useless is still useless.
- **Check:** for each fallback, what share of real traffic hits it, by kind of input, and what does the user see?

## Money and entitlements

### 17. Money moves only on explicit machine state
- **Rule:** charges, credits and entitlements follow an explicit field (`billable`, `delivered`, paid status), never text parsing, a client's claim or a success-page parameter.
- **Why:** billing success was once inferred from whether an error string contained a particular word. Several fallback paths didn't use that word, so customers were charged for results they never got, on two sibling endpoints at once.

### 18. Failed or rejected output costs the customer nothing
- **Rule:** charge only for validated, delivered outcomes. Release a reservation exactly once on any failure, including a failure after partial output.
- **Why:** charging for failures erodes trust and invites disputes. If a free failure path could be abused, close the abuse another way (for example, stop streaming partial output to an account that keeps triggering failures) rather than charging honest users.

### 19. Acknowledge only what is durably recorded
- **Rule:** acknowledge a payment event to the processor only after its effect is committed. While the event can still be retried, answer with a retryable error. Exactly-once is keyed by the business effect, not just the delivery ID.
- **Why:** an event marked "seen" before processing, with handler failures returning 200, meant a transient database outage during a cancellation left a customer on a paid plan forever: the retry came back as "duplicate". A test had even locked that bug in.

### 20. One versioned catalog, checked by the server twice
- **Rule:** every offer has a stable identity, price version, explicit currency, interval or purchase type, allowance, eligibility, tax handling, effective date and enabled state. Every surface reads that catalog; the server re-validates the offer at checkout and at fulfilment.
- **Why:** surfaces drift, and clients, old links and direct API calls bypass any rule that lives only in the interface.

### 21. A sold offer keeps its terms; a new offer gets a new identity
- **Rule:** retire an old offer on every path (checkout, site, apps, billing portal, direct API, old links). Keep what existing customers bought; never change their contract silently. Never match a new offer to an old one by name.
- **Why:** a "Pro" plan at one price and a new "Pro" at another are different contracts.

### 22. The customer can always tell truthfully what happened
- **Rule:** distinguish "paid, we're adding it now, don't pay again", "nothing was charged" and "active" on every receipt and success screen. Never claim success early.
- **Why:** an ambiguous receipt causes double payments, support load and disputes. In one sandbox run of every payment path, the success page errored for every buyer even though the plan was granted.

### 23. Every customer-triggerable state change has a written policy
- **Rule:** for every plan change, refund, dispute, cancellation and deletion, write down the money adjustment, the entitlement adjustment, the effective date and what the customer is told. Include the failed and repeated cases.
- **Why:** plan changes and retries are where double grants and lost payments happen. When the safe version of a feature can't be proven, ship the conservative default (for example, changes take effect at renewal) and explain it.

### 24. Know the unit economics at full use, after every cost
- **Rule:** compute contribution assuming every allowance is fully used, including failed and retried attempts, payment fees, platform fees, currency conversion and refunds. Check estimates against real invoices.
- **Why:** the obvious cost is often not the big one. In one product, payment and platform fees cost several times more per subscription than the AI model did.

## Claims and privacy

### 25. Every public claim matches deployed behaviour
- **Rule:** every claim on the site, pricing page, privacy policy, store listing and marketing has an owner and an evidence source, and is approved, provisional or retired on evidence. Enforce banned claims in the build.
- **Why:** false claims are legal and trust exposure, and they hide in places humans never review. A "sub-second end to end" claim measured only the model's time (the real end-to-end figure was over a second) and appeared in several places, including structured data and llms.txt.

### 26. Retire a false claim without inventing a new one
- **Rule:** stop making the claim; don't overcorrect into a new false statement. A load-bearing claim needs real repositioning, not find-and-replace.

### 27. Verify privacy by observation
- **Rule:** check what the product sends and stores, field by field, by inspecting network traffic and storage. Don't infer it from the policy.
- **Why:** policy and product drift in both directions. A privacy page named an analytics vendor the product didn't ship, and another said "a single request, only when you click" after a retry queue began sending requests with no click behind them.

### 28. Disclosure ships with the behaviour
- **Rule:** a change to data collection updates the privacy page, terms and store answers in the same release, behind a switch that starts off. Research the applicable rules first and cite them.
- **Why:** otherwise there is always a window in which the policy is false.

## Reliability and operations

### 29. Controls refuse; alerts only inform
- **Rule:** day-one disasters need controls that stop traffic: a hard spend brake, a kill switch for the expensive path, a maximum input size, bounded concurrency, credential revocation on deletion, and a service that refuses to start without critical config.
- **Why:** a daily spend ceiling that only logged and alerted, and reset on every restart, is an unbounded bill. A provider's account limit was hit in production and the raw provider error reached users.

### 30. Counters that guard money or abuse live in a shared, durable store
- **Rule:** never keep a money or abuse limit in one process's memory.
- **Why:** a daily spend cap kept per worker admitted the full amount once per worker and reset on every deploy.

### 31. Every way back is rehearsed
- **Rule:** a backup is proven only by a restore; a kill switch only by flipping it mid-flight; a rollback only by doing it.
- **Why:** one launch review found no database backup existed at all, and nobody had ever restored anything.

### 32. Stop selling without stopping service
- **Rule:** switches cut new exposure while refunds, cancellations, support and already-paid fulfilment keep working.
- **Why:** a blunt shutdown strands paying customers and turns an incident into a trust crisis.

### 33. The human operating system ships with the product
- **Rule:** support, incident roles (severity levels, incident lead, comms owner, rollback authority), an access register, backup owners and a monitored inbox are launch requirements, not paperwork. Test it as "what if the founder is unreachable for 72 hours?"
- **Why:** a promise you can't operate is a claim you can't keep. One review scored a support policy 8/10 on design and 4.5/10 on operation.

### 34. Capacity is arithmetic, not hope
- **Rule:** estimate peak requests per second (active users × actions per hour × burst factor ÷ 3,600), concurrency (requests per second × p95 duration), and find what breaks first. Set the cohort cap from measured headroom.
- **Why:** sign-ups are not concurrency, and the first limit hit is often your own business control. In one product, the first thing launch traffic would break was the team's own daily spend cap, which would also have locked out paying users.

## Quality and measurement

### 35. Feature-complete is not measurement-valid
- **Rule:** prove a metric means what its label says before you make a decision on it.
- **Why:** outcome tracking inferred "accepted" from an empty text box. Most real sends read as abandoned, so the go/no-go dataset was poisoned.

### 36. Metrics must see what never arrived
- **Rule:** count events that were expected but never delivered, and exclude internal and test traffic by default.
- **Why:** outcome events were silently dropped on expired sessions while every coverage metric read healthy.

### 37. One label, one meaning
- **Rule:** give each concept its own state or event type. A refund doesn't cancel by itself; a cancellation doesn't refund by itself.
- **Why:** one "failure" label covered mostly deliberate pass-throughs and a no-op, with only a few real failures, so dashboards overstated failures many times over.

### 38. Evaluate blind, on held-out data you didn't label with the system under test
- **Rule:** compare against the user's free alternative. Fix pass rules before the run and check them on fake results. Judge in both orders, and count a verdict only if it survives the swap. Hold a set back from tuning, and freeze the candidate before the judging set runs; a set used for tuning becomes a regression set.
- **Why:** a fixture labelled by the classifier it tests agrees 100% and can never catch a bad default. One team scored perfectly on its own cases and far lower on a sealed holdout.

### 39. A fallback is not a success
- **Rule:** never label a failure path as a good outcome in metrics or in the interface.

### 40. One contract at every size
- **Rule:** different input sizes may take different paths, but they get the same protection. Size controls resources (time, tokens, cost), not whether the product works. Over the supported limit, say so before processing.
- **Why:** a product that silently changes behaviour at a word count breaks its promise to exactly the users with the most to say.

### 41. Preserve meaning, not words
- **Rule:** judge an AI transformation by what it does to relationships: who does what, which condition governs which ask, preference versus requirement, which instruction replaces an earlier one. Keyword checks are a first filter, never the mechanism.
- **Why:** a question rewritten as an instruction can keep every key word. "Maybe five, actually three" rewritten as "three to five" keeps both numbers and loses the correction.

### 42. Nothing unvalidated replaces the user's work
- **Rule:** a candidate is checked before it reaches the user. A repaired candidate is checked again from scratch. If any check fails or can't complete, the original comes back, the user is told plainly, and nothing is charged.
- **Why:** a repair is a new, unchecked output. Failing open at the last step undoes every check before it.

### 43. Intent is firsthand
- **Rule:** in an evaluation, each input's author writes what they wanted before seeing any output. Nobody fills in another author's intent, including an assistant drafting from the text. The notes never reach the system under test.
- **Why:** intent written by someone else measures their reading, not the author's need. Notes that reach the model under test leak the answer.

### 44. Count useful outcomes, and report each kind separately
- **Rule:** count only changes the author finds useful, not cosmetic changes made to hit a target. Report wins, losses, useful ties, "neither useful" and fallbacks separately. Two bad results are not a tie.
- **Why:** "7 of 10 transformed" can be met by moving commas, and a tie that includes two failures hides them.

## Process

### 45. Cheap repair first, never hostage to the rebuild
- **Rule:** ship the deterministic, conservative fix first. Don't make it wait for the ambitious architecture, and don't claim it delivered the bigger outcomes.

### 46. Turn a bug into a named class and a standing rule
- **Rule:** when a bug reveals a pattern, name the class, define it in one sentence, find it in other domains, and write it into the team's standards with the incident that created it.
- **Why:** a named class finds the next instance; a patched bug finds nothing. Recording the incident stops the rule being mistaken for taste.

### 47. Re-audit current main; rebuild stale branches
- **Rule:** after the architecture moves, rebuild an old remediation branch on current main and re-run its evidence. Every new credential type re-opens every lifecycle path.
- **Why:** an old fix for account deletion merged cleanly but didn't revoke a token type added later, so deleted accounts kept working credentials.

### 48. Freeze features while hardening, and write down what you won't do
- **Rule:** before a launch gate, stop adding surface area, visible polish included. Keep an explicit "not doing" list.
- **Why:** new surface reopens risk faster than hardening closes it.

### 49. Estimate production-grade completion, not code time
- **Rule:** estimates include migrations, tests, QA, privacy review, copy, rollback and verification.
- **Why:** a "two and a half hours" estimate was raw code time and misled everyone about the real date.

### 50. Evaluation rules change only by review
- **Rule:** fix pass rules, regression expectations and test definitions before the run. Changing them afterwards is a reviewed change with a stated reason, never a quiet relaxation to get green.
- **Why:** a gate that moves when the candidate misses it measures nothing.

### 51. Turning something off is a route change
- **Rule:** before using a switch as containment, check where the traffic goes instead. Containment is a deliberate, tested fallback with an honest status and correct billing.
- **Why:** the off-switch for a faulty text organiser would have sent long inputs back to an older rewriting path with its own known risks.

### 52. Ceremony where it protects, none where it doesn't
- **Rule:** routine, reversible preparation doesn't need repeated sign-off. Spend, merges, releases, customer-facing changes and anything touching money do.
- **Why:** asking permission for everything slows the work and dilutes the approvals that matter.

### 53. Prove it with users, not with readiness volume
- **Rule:** count progress by what is proven and used, not by tests added or documents written. When there are no users, the next step is often to fix the first impression, capture outcomes and onboard a handful of people personally.
- **Why:** a team can pile up dozens of process documents and thousands of tests while real user events stay in the dozens. Rigour is only worth what it protects.
