# Failure patterns

Real failures from one product's road to launch, generalised. Each gives what happened, the risk, and the rule it taught. Use them as concrete examples when explaining why a finding matters.

## Truth and status

1. **Green tests over code nothing called.** A corrected metric passed its unit tests, but nothing imported it; the dashboard kept computing the founder's decision number from the old logic. → Close a fix only when a test through the real entry point would fail if the fix vanished.
2. **Status counted the builder's labels.** A board showing close to half the payment items done turned out to have none done, measured by passed acceptance with evidence. → Report status in the reviewer's units, and name the build behind every result.
3. **Merged, recorded as deployed, not running.** A fix merged and the deploy log said success, but production ran an older commit. → Read the running artifact's identity; trust neither the merge nor the log.
4. **Reviews of a stale copy.** A security review of an old local checkout reported "clean"; a review of current main found a high-severity flaw. → Pin the source identity before any review.
5. **The audit of the wrong repository** "found" two critical problems in code that wasn't deployed. → Establish what's actually deployed before auditing.
6. **Controls that existed only in comments.** A "manual approval" gate had no protection rules behind it. → Verify a control where it's enforced; a documented control is a hypothesis.
7. **A version string that lied.** Three hard-coded copies of the version meant production reported the same version for weeks. → One version constant, bumped on every behaviour change.
8. **Shipped but idle.** Aggregation code was merged but did nothing until a scheduled job existed. → Confirm each step separately: merged, applied, scheduled, observed.

## Money

9. **Billing decided by text.** Success was inferred from whether an error string contained a particular word, so several fallback paths charged customers for nothing, on two sibling endpoints. → Billing reads an explicit field, with a regression test per failure mode and per sibling path.
10. **Paid credits that were never spendable.** Purchased credits were written to a ledger that quota enforcement never read. → Test a paid feature from purchase all the way to use. Code that's correct isn't revenue that's correct.
11. **A frontend reading the wrong field.** Checkout returned one key name and the website read another, so the preferred upgrade path failed. → Contract tests across every client–server boundary.
12. **Webhook marked "seen" before processing.** Failures returned success, so a transient outage during a cancellation left a customer on a paid plan forever, and a test enforced the bug. → Acknowledge only after the effect commits; audit tests for encoded bugs.
13. **Every buyer's success page errored** while the plan was in fact granted. It was found only by running every payment path through the real hosted checkout in a sandbox. → Run every money path end to end before any live sale.
14. **Paying after deletion.** Someone could pay in an old tab and be billed monthly for an account they couldn't use. → Deletion expires open checkouts, and a late payment triggers a remedy.
15. **Two allowances in four days.** Credits reset on the 1st, so a subscriber who joined on the 28th got a full allowance, then another. The wording was hard-coded in a client that needs store review to change. → Anchor paid periods to the billing date, and keep policy text on the server.
16. **Charged for failed output.** A result that streamed text and then failed was charged by design. → Bill validated, delivered outcomes only; close abuse paths without charging honest users.
17. **A plan built on a superseded catalog.** The implementation, tests and copy were proceeding on an old price list when the decision owner confirmed a different catalog. → Get the catalog confirmed in writing before building payment flows.
18. **A per-process money cap.** A daily spend cap in process memory admitted the full amount per worker and reset on deploy. → Money and abuse counters live in a shared store.
19. **An abuse limit capping paying customers.** An address-based daily limit meant a top-tier customer could use only part of their plan, and a team behind one office address shared a single quota. → Compute effective entitlement under every limiter.

## Claims and privacy

20. **A latency claim that measured one component.** "Sub-second end to end" measured only the model call; the real figure was about 1.2 s, and the claim lived in seven places including structured data. → Claim what the user experiences, and inventory every surface.
21. **A false headline claim.** "Open source" was in the headline, metadata, pricing and FAQ, but the code was private and the link returned 404. → Retire fully, reposition, and don't overcorrect.
22. **A privacy policy that drifted.** A retry queue began sending requests with no click behind them, with a persistent device ID, while the policy said "a single request, only when you click". → When behaviour changes, re-read every claim against the code, and enforce claims in the build.
23. **Consent for something that didn't exist.** Users were asked to consent to "training" with no training pipeline. → Don't promise uses you don't perform.
24. **Surfaces that contradicted each other.** A support page promised refunds "typically" while the terms denied them. → One approved wording, used verbatim everywhere.
25. **Legal pages missing while data was collected.** Analytics and lead forms ran while the privacy and terms pages returned 404. → Legal basics before collection.

## Reliability and operations

26. **An alert pretending to be a brake.** The daily spend ceiling only logged, and reset on restart. → A brake refuses traffic.
27. **A provider limit leaking to users.** The provider's account spend limit was hit and its raw error reached users. → Map provider errors, and keep your own brake below theirs.
28. **No backup.** The database kept none, and nobody had ever restored. → A backup counts only after a restore.
29. **A stale runbook.** The incident runbook was wrong on 3 of 5 lever facts. → Out-of-date operating docs are reliability defects.
30. **A silent sign-up outage.** A dead email-provider key broke every sign-up for days; the page showed "{}". → Monitor the funnel end to end; vendor configuration fails silently.
31. **A healthy-looking frozen server.** Blocking calls inside an async loop kept returning 200 while throughput collapsed. → When a defect is structural, test the structure.
32. **A stale branch merged on trust.** An old fix for account deletion predated a new token type and would have left it unrevoked. → Rebuild on current main and re-run the evidence.

## Measurement and AI quality

33. **A metric measuring the wrong thing.** "Accepted" was inferred from an empty text box; most real sends read as abandoned. → Prove a metric's meaning before deciding on it.
34. **Healthy metrics while events were missing.** Outcome events dropped on expired sessions; every coverage metric still read healthy. → Count what never arrived.
35. **One label, three meanings.** A "failure" event mostly covered deliberate pass-throughs and a no-op, with only a few real failures. → One event type per meaning.
36. **A self-labelled test set.** Labels from the model under test would have produced a fixture that could never catch a bad default. → Human labels; alarm on suspiciously high agreement.
37. **A test set unlike real traffic.** Forty short prompts passed while six of six long real ones lost the user's asks or invented facts. → Evaluate on the real input distribution against stated intent.
38. **A gate pass that didn't hold.** A candidate passed 10 of 10 after two failures; a later candidate on the same set scored 0 better and 4 worse. → Re-gate every candidate, confirm on fresh inputs, never tune on the judging set.
39. **A guard that ran only in tests.** An intent check existed but the live path skipped it, and a rewrite replaced the user's task with their example. → Wire guards into the live path; fall back to the original when intent is lost.
40. **A safe fallback that became the product.** Long inputs were returned unchanged by policy, with a message explaining the policy. The reviewer tried it as a customer, got his messy input back untouched, and asked what the tool was for. → A fallback protects users from a bad implementation; it doesn't meet the requirement. Track its rate by kind of input.
41. **Key words survived; the meaning didn't.** A question ("ask whether it's X or Y") became an instruction to do X, and a correction ("maybe five, actually three") became a range. Every key word was still there. → Check relationships and what words do, not whether they're present.
42. **A checker that flickered.** The same model caught a split-off qualifier in one run and missed it in the next. → Test the checker on known-bad cases more than once, and prefer one independent of the model it checks.
43. **A target met cosmetically.** Under "most inputs must be transformed", several outputs were near-copies of the input; the builder himself said they looked the same. → Count only useful change, judged by the author.
44. **Intent notes written by an assistant.** To save time, the builder had an AI draft his own "what I wanted" notes from the test inputs. → The author writes intent firsthand, before seeing any output.
45. **A tie made of two failures.** An early rule counted "neither answer usable" as a tie, which would have let two bad results through the gate. → Report "neither useful" on its own line; it is a failure.
46. **Three comparisons read as a verdict.** "One better, one worse, one tie" was used to set a product direction. → Small samples are checks, not conclusions; say what they can't show.
47. **An interface that claimed improvement from length.** The client told users a result was "more specific" whenever it came out 20% longer. → Interface claims need the same evidence as public claims.

## Process

48. **Readiness instead of users.** Dozens of process documents and thousands of tests sat against a few dozen real user events. → Count progress by what is proven and used.
49. **Unapproved spend.** An agent re-ran an expensive live evaluation several times without sign-off. → State the cost and get a yes before any paid run.
50. **A default chosen because the alternative "would need a redesign".** It was reversed a week later. → Entitlement and pricing semantics are product decisions; settle them before building.
51. **A paid run lost to a shutdown.** A long evaluation that saved nothing until the end lost its spend when the machine switched off halfway. → Save results per case and resume.
52. **An off-switch that rerouted.** Disabling a faulty text organiser would have sent long inputs back to an older rewriting path with its own known risks. → Containment is a deliberate, tested fallback, not whatever the switch happens to do.
