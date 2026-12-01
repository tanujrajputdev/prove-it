# AI quality: products where a model produces the output

An AI feature can be live, instrumented and still unproven. The question is not "does it run?" but "does it help real users without changing what they meant, and can we show it?"

## Contents
- What "proven" means
- Requirement, implementation, evidence: keep them apart
- The fidelity contract (products that transform what a user wrote)
- Runtime: validate before replacing the user's work
- Outcomes the user, the interface and the ledger must agree on
- Evaluation
- A release gate for an AI behaviour change
- Metrics
- Order of work for a stalled AI product

## What "proven" means

A useful frame has seven parts. The feature is defensible only when all of them have evidence:
1. **Route correctness:** it takes the right action for each kind of input (including doing nothing).
2. **Improvement:** the output is better than the input, or than the user's alternative.
3. **Intent preservation:** it keeps what the user asked, their conditions, constraints, tone and requested outputs, and invents nothing.
4. **User acceptance:** people keep the result.
5. **Safety:** it refuses or protects where it should.
6. **Retention impact:** people come back because of it.
7. **Cost-efficient quality:** the quality holds at a cost the price can carry.

Under all seven sit two separate questions. **Did the output keep what the person asked? Did it help them get a better result with less effort?** An output can pass the first and fail the second. Report them separately.

## Requirement, implementation, evidence: keep them apart

When an AI feature disappoints, three things get blurred: what the product must do, how this version tries to do it, and what the tests actually show. Separate them before judging.

- **A failing implementation blocks that implementation.** It is not evidence the requirement is impossible, and it doesn't retire the requirement. Reopen the requirement with an acceptance contract instead.
- **A safety fallback is not the product.** Returning the input unchanged, or switching the feature off for some kind of input, is a sound temporary answer to an unsafe implementation. If it becomes the normal experience for a class of input (long, messy, another language), those users get nothing from the product, however safe it looks. Measure how often the fallback fires, by input class, and keep the requirement open.
- **Use it from the user's seat.** A reviewer who tries the feature as a customer catches what tests don't: a messy input handed back untouched, or a message that only makes sense to the builder. People bring rough, run-on, misspelt input because that is the job they hired the tool for.
- **Reject both extremes.** Neither unrestricted transformation nor permanently returning the input is the answer. The defensible target is: change the input where it helps, keep the full request intact, and show the benefit.

### Grade the builder's explanation claim by claim

When a builder explains a result, don't accept or reject it whole. Grade each statement. Generic examples:

| Claim | Grade |
|---|---|
| "Short inputs are easy to improve." | **Too broad.** Less information makes invented assumptions more likely. |
| "This input is missing almost everything, so there's a lot to add." | **Wrong premise.** Missing information is not permission to invent it. Clarify, ask, or name the unknown. |
| "A long input already holds everything the person wants." | **Unsupported.** Length doesn't establish completeness, clarity or complexity. |
| "It no longer drops or invents things." | **Too absolute.** At most, those failures weren't observed in this test set. |
| "Meaning changes in about one in five." | **Serious, but uninterpretable** without the sample size, the examples, the judging rules and the exact build. |
| "One better, one worse, one tie." | **Inconclusive.** Three comparisons establish nothing general. |
| "So these inputs stay unchanged." | **Fine as a temporary fallback; inadequate as the permanent answer.** |

Then say what you haven't verified yourself ("I have not checked the test results or the current code").

## The fidelity contract

For any product that transforms what a user wrote: rewriting, organising, summarising, translating, editing.

**One contract for every input and every path.** Short, medium and long inputs may use different algorithms, numbers of model calls and formatting. They may not get different protection. Input size controls resources (time, tokens, cost), not whether the product works. Measure size the way each purpose needs: characters for user-facing limits, tokens for model capacity and cost, structural complexity (how many asks, relationships, corrections, quoted sources) for how much checking an input needs. A short input can be more complex than a long one.

### What the output must preserve
1. The primary task and intended outcome: an evaluation doesn't become a plan, an analysis doesn't become an implementation.
2. Every meaningful ask, with its object.
3. Negations and prohibitions.
4. Permissions and conditions: "only after I approve" stays conditional.
5. Alternatives and optionality: "A or B, not both" stays exclusive; "maybe" stays maybe.
6. Order, where order means something.
7. Scope: an instruction about the title doesn't spread to the body; a rule for one person or scenario doesn't move to another.
8. Attribution and uncertainty: a guess doesn't become a fact; a quoted person's attitude doesn't become the user's.
9. Quantities, units, ranges, and exact text: names, code, commands, quotations, identifiers.
10. Output counts, and whether outputs are separate or combined.
11. The voice and tone the author intended.
12. Positive and negative assessments: "looks good but busy" keeps both halves.
13. Unresolved references, without inventing what they point to.
14. Corrections: "maybe five, actually three" means three. A correction doesn't become a range.

It must also **add nothing unsupported**: no facts, audience, tools, length, commitments, deliverables, or requirements added because they're common in similar tasks.

### Meaning, not words
- **The function matters, not the word.** "Actually" isn't mandatory; what it did (replace the earlier ask) is. A faithful rewrite can change most of the words.
- **Keyword checks can bless a changed meaning.** "Ask whether the quote includes tax" rewritten as "Ask them to include tax" keeps every key word and turns a question into an instruction and an open question into an assumed answer.
- **An untouched sentence can change meaning** through what changed around it.
- Checks that protected words or sentences survived are a cheap first filter, never the whole mechanism. The real check reads the whole input against the whole output and compares relationships: who does what, which condition applies to which request, what is a preference and what is a requirement, which instruction replaces an earlier one.

### What good transformation looks like on messy input
It may split a tangled sentence; group asks scattered across paragraphs; lead with the main objective; surface a buried constraint; resolve an explicit self-correction; drop repetition that carries no emphasis; separate background, examples and requested outputs; and keep a conversational voice instead of forcing a formal spec.

It must not turn a question into a decision, a preference into a requirement, uncertainty into certainty, or an example into a rule. It must not assume the last sentence overrides everything (a closing joke is not an instruction), or drop a qualification to save words.

More headings, more words or a more formal tone are not improvements on their own. Neither is the original with a checklist appended. Add structure only when its benefit beats the risk of fragmenting or reordering connected ideas.

**Hard failures can't be averaged away.** One changed meaning fails the case, whatever the fluency score.

**Over the limit, say so before processing.** Never silently truncate, summarise or append. Don't rewrite independent chunks: a constraint at the end can govern the beginning. Chunking needs its own design that keeps cross-document relationships.

## Runtime: validate before replacing the user's work

The flow to look for, and to confirm in code:
1. Produce a candidate within a time and cost bound.
2. Check it against the original: cheap deterministic checks first (exact text, names, counts, length bounds), then an independent meaning check that reads the whole original and the whole candidate.
3. If a material problem is found and there is time left, make one targeted repair.
4. **Check the repaired candidate again, with every check.** A repair is a new candidate, not a fixed one.
5. If it still fails, or any check can't complete (timeout, unreadable verdict, provider error), return the original, say plainly that no verified result was produced, and charge nothing.

Rules:
- **An unvalidated draft never replaces the user's content.** Text streamed into an editable field before validation needs a way to stop it being submitted.
- **Fail closed.** An error, a timeout or an unreadable verdict is a failure, never a pass.
- **Intermediate model output is advice, not authority.** A model's labels, requirement map or inferred relationships can be wrong. They must never authorise deleting or strengthening content. The checker keeps access to the original, not just the map.
- **Check the checker.** Run it on known-bad cases, more than once. A checker that catches a failure in one run and misses it in the next isn't a control. Prefer a checker independent of the model that produced the output.
- **A runtime judge is a product change.** It needs measured latency, cost, false-positive and false-negative rates, timeout behaviour and an explicit decision to switch it on. Start it in shadow.
- **Guards run on the live path**, not only in tests. An intent check that only tests call protects nobody.
- **Turning a feature off is a route change.** A switch that sends traffic to an older, unqualified path isn't containment. Containment is a deliberate, tested "return the original", with an honest status and correct billing.
- **Filter input that isn't the user's** (system notifications, tool output) before any paid call.
- **Never promise perfection.** No finite test suite proves semantic perfection; prefer conservative behaviour when uncertain.

## Outcomes the user, the interface and the ledger must agree on

| Outcome | User sees | Charge | Message |
|---|---|---|---|
| Accepted result | The validated output | The normal charge | What was done |
| Assessed, no change needed | The original | None | Only when it was actually assessed |
| Candidate rejected by a check | The original | None | No safe result could be produced |
| Provider or spend cap unavailable | The original | None | Temporarily unavailable |
| Malformed, timed out, cancelled | The original, or the user's newer edit | None for the failure | Failed; never "already fine" |

- **"Assessed unchanged" and "failure returned the original" are different outcomes.** Count them separately.
- **Messages describe what the user got, in their terms.** A message that explains internal policy reads as the product not working.
- **Interface claims need evidence too.** Don't say "more specific" because the output got longer, or "your words, unchanged" when they changed.
- **Undo restores the exact original.** A late result never overwrites an edit the user made in the meantime, or lands in a different conversation.
- Define the point at which a result counts as delivered for billing, and test the races around it: no double charge, no double release, no lost reservation. Supplier cost is recorded even when the customer pays nothing.

## Evaluation

- **Compare against the user's free alternative**, not only against the raw input. For a rewriting tool, that's asking the same chatbot to rewrite it.
- **Use real inputs from the real distribution.** A test set of short, clean examples tells you nothing about long, messy real ones.
- **Design test inputs to be hard on purpose:** buried priorities, changes of mind, side comments, several asks, quoted messages, hypothetical examples, several people with different obligations, a closing joke, exact text, an input that is already clear, and one near the size limit.
- **Know whose data it is.** A set typed by one person measures that person's habits.
- **Don't label with the system under test.** A fixture labelled by the model it evaluates agrees 100% and can never catch a bad default. Alarm when agreement is suspiciously high. Automate the mechanics; keep the judgement human.
- **Intent is firsthand.** The author of each test input writes what they wanted, what must be kept and what must not happen, before seeing any output. Nobody fills in another author's intent: not the builder, not the reviewer, not an assistant drafting from the text. Keep those notes away from the system under test and its repair step; they are for judging only.
- **Two separate reviews.** A fidelity review puts the original beside the output; it can't be blind. A usefulness review compares downstream results blind: same model, settings, attachments and context, separate fresh conversations, randomised labels, judged in both orders. A verdict counts only if it survives the swap.
- **Report every outcome separately:** wins, losses, useful ties, "neither useful" and fallbacks. **"Neither useful" is not a tie.** Two bad results are a failure. A fallback case is never evidence the feature helps. Record the edits and review time each result needed before it was usable.
- **Count only useful change.** Under a target like "7 of 10 transformed", cosmetic edits made to hit the number don't count; the author judges whether the change helped. Include enough inputs that genuinely need improvement, plus a control that is already good.
- **Freeze the candidate before the judging set runs.** Once a set has been used to adjust the system, it becomes a regression set, and the next independent check needs fresh inputs. Don't retune on the set you judge with.
- **Every known failure becomes a permanent regression case** that tests the relationship (the question stays a question; the correction replaces), not the presence of words.
- **Fix the pass rules before the run**, and check them on fake results first. Changing them afterwards is a reviewed change, never a quiet relaxation to get a pass.
- **Score dimensions separately:** task, coverage, conditions, relationships, scope, voice, organisation. Use pass, concern, fail or not assessable, with the evidence. Severe failures (a lost prohibition, a changed permission, a wrong quantity, an invented fact, a missing output, the wrong task) can't be offset by style. Don't compress unknowns into a flattering overall score.
- **Calibrate automated judges** against human labels, and test them for preferring longer answers or their own model family. Record disagreements and how they were settled; don't silently pick the verdict you like.
- **A diagnostic set isn't a sample.** Hand-picked cases find failures; they don't give a rate. Duplicates aren't new trials, incomplete pairs stay unscored, and missing originals are never reconstructed from memory.
- **Sample-size honesty.** Small samples are go/no-go checks, not proof. Ten inputs are a release check, not a success rate. Zero severe failures in a small set doesn't mean a zero failure rate. Label every number with its confidence: low sample, directional, early signal, stronger, production-grade. A "4 of 6" rule passes a system that is no better about a third of the time.
- **Record operational results per case:** transformed or fallback, repair attempts, check findings, answer outcome, total latency, total supplier cost across every model call (produce, check, repair, re-check), what the customer was charged, and the exact build.
- **Judge usefulness and economics together.** Never quietly lower quality to meet a cost target. Never quietly introduce variable charging to make an expensive path pay; if a request costs more, show the customer before they authorise it.
- **Don't reward length.** A longer output isn't a better one.
- **Keep every output, including the disappointing ones**, and state what the evaluation does not establish.
- **State the cost of a paid evaluation run before running it**, get a yes, and save results per case so an interruption doesn't throw the spend away.

## A release gate for an AI behaviour change

- No unresolved critical meaning change in the agreed release set.
- Every known failure covered by a regression test.
- Demonstrated usefulness on the inputs the feature claims to improve.
- A transparent fallback, with its rate measured.
- Measured latency and cost inside the budget the price can carry.
- The candidate frozen, its build recorded, and the rules fixed before the run.

Passing is evidence of readiness within the tested scope, not a guarantee of zero future failures. Stage it: ship the cheap deterministic repair first, then the refinement, then the deployment checks (version recorded, old and new clients tested, rollback rehearsed). A confirmed lost prohibition or permission, a double charge, a result landing in the wrong place, or a secret exposure pauses the feature: return the original with an honest status, find the scope, then fix.

## Metrics

- **Prove a metric's meaning before deciding on it.** One product inferred "accepted" from an empty text box, and most accepted sends read as abandoned.
- **Pick a primary outcome metric that can't be gamed**, with written rules: what counts, the time window, the denominator (internal and test traffic excluded), and edge cases ("an edit is not a reject", "a revert cancels an accept"). Show the raw rate beside it.
- **Make every denominator explicit:** accepted results over eligible attempts; rejected candidates over candidates produced; severe violations over independently reviewed cases; assessed-unchanged and failure-returned-original separately; latency and cost by path, input size, surface and outcome.
- **Don't over-read signals.** No outcome event is not acceptance. A user keeping text doesn't prove it kept their meaning. More characters is not more value.
- **Pair metrics.** A quality score shown alone can rise while intent is lost; always show it next to the revert or reject rate.
- **Count what never arrived.** Track the share of outcome events that link back to the request they came from, by type, version, surface and date. The target is full linkage.
- **Stamp versions on every event** (model, prompt, classifier, client, backend), or "did it get worse this week?" can't be answered.
- **Collect reasons.** A fixed taxonomy of reject reasons, each with a code, definition, owner and response, is one of the most valuable datasets an AI product has.
- **Keep a review queue of failures** so they don't disappear, with metadata only. No raw user content or secrets in ordinary logs; request IDs are linkable, and content hashes are not anonymous.
- **A fallback is not a success.** When processing fails and the input is returned unchanged, don't label it as a positive judgement.
- **Watch for health signals:** a route that never fires on real traffic, an expensive path taking most of the volume, an active subscriber with zero revenue, a fallback rate creeping up for one kind of input.

## Order of work for a stalled AI product

When an AI product has few users and unclear quality:
1. Fix the failure that ruins the first impression (a timeout that hits most requests is the bug, not a detail).
2. Ship outcome capture.
3. Get about ten real users, onboarded and watched personally.
4. Only then diagnose quality from their data.

Stop adding features and audits until those are done.
