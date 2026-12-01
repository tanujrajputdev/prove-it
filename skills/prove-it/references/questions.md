# Question bank

Questions a demanding reviewer asks, by area. Use them to interview a builder, to structure a checklist, or to find what a plan forgot. Ask the ones that matter for the current stage; don't fire all of them.

## Release and identity
- Which exact build are we judging: commits, deploy IDs, client versions, schema version, price configuration?
- Does production match what's in source control? How do you know?
- Does this exact artifact behave correctly, and does what we're shipping match the artifact we tested?
- Which client version talked to which backend version when this happened?
- Is this protection on the main branch and deployed, or sitting in an open pull request?
- Is this old branch still right for today's architecture, or should it be rebuilt on current main?
- Would a clean rebuild from source control keep the same protections?
- If we say we support N surfaces, does the release pass its baseline on all N?
- Do a fresh install and an upgrade behave the same? Are old settings migrated or cleaned up?

## "Is it done?"
- Is it connected to the path people actually use?
- Would this test fail if the fixed code were deleted from the deployment?
- Is it merged, deployed, or observed in production? Which of those is proven?
- What did you not verify?
- Which sibling paths (a streaming twin, another client, an admin view, a background job) still use the old logic?
- Is this estimate raw coding time, or production-grade completion including tests, migration, review, copy and rollback?

## Product
- Who is this for, and what does a first-time user understand in the first few seconds?
- Are there real users yet? What do they actually do with it?
- Did anyone keep a result? How do we know?
- Is there any point sending traffic into a path that fails most of the time?
- Is this tier or feature needed for this launch, or are we filling a slot?
- What does the customer see when this fails halfway?

## Pricing and money
- What currency is this, recorded explicitly?
- Are these approved numbers, or illustrations carried over from an earlier draft?
- Can the backend enforce this pricing promise exactly? If not, it doesn't go public.
- What does one unit cost us at full use, including failures, retries, payment fees, platform fees and currency conversion? Does it match the supplier's invoice?
- Who already pays under the old offer, and what happens to them?
- Could the new offer be confused with an old one of the same name?
- Does the effective allowance, after every limit and cap, equal what was sold?
- Who is the seller of record? Does that change contracts, tax or settlement data?

## Payments
- What decides whether money or credits move: an explicit field, or text?
- What happens with two tabs, a timeout after the processor created the session, or a late callback?
- What happens if a duplicate event arrives during processing, or the worker dies after the effect, or the completion write fails?
- Do we acknowledge the processor only after the effect is committed?
- What does the customer see when they've paid but nothing is granted yet? How do we stop them paying again?
- Can a direct request or an old link still reach a retired or high-value offer?
- Does the server validate the offer again at checkout and at fulfilment?
- For each plan change: the money adjustment, the credit adjustment, the effective date, the confirmation?
- What happens on a failed upgrade, a repeated request, a change made in the billing portal?
- Do allowances reset on the customer's billing date or the calendar month?
- What happens if they pay after deleting the account?
- Does a reservation that crosses a period boundary get released to the right period?

## Data and security
- Field by field: collected where, sent where, stored where, kept how long, who can access it, how it's deleted, what the user is told?
- Is this verified by watching network traffic and storage, or inferred from the policy?
- Does deleting an account revoke every credential type, including ones added later?
- Are expired, forged and deleted-user tokens rejected live? Is an invalid token rejected, or quietly downgraded to anonymous?
- Can user B read or change user A's data?
- Does access control consider what a row means (an entitlement, a balance), not only who owns it?
- What can appear in a raw error shown to users: secrets, internal URLs, stack traces?
- Can this be verified from source, or does it need a look at production?

## Legal and claims
- Does every public claim match deployed behaviour? Who owns each one?
- Where else does this claim appear, in other words?
- Can a reader disprove this claim themselves in ten seconds?
- What evidence would move this claim from provisional to approved?
- When we retire it, are we accidentally making a new false claim?
- Are support promises backed by a real, tested support operation?
- Are the legal pages live before any personal data is collected?
- Has the tax and legal wording been checked by a professional?

## Reliability
- Does the spend control refuse traffic, or only alert?
- Is there a kill switch? Has it ever been flipped?
- Does the service refuse to start when critical configuration is missing?
- What happens to spending when the user disconnects?
- What breaks first at launch traffic, and what do paying users see when it does?
- Are limits and counters shared across workers, or per process?
- Has a backup ever been restored?
- Could the company recover from total failure?

## AI quality
- Does it beat what the user would do for free?
- Who labelled the test data? Is its agreement with the model suspiciously high?
- Whose data is the test set made of? Does it match real traffic?
- Were the pass rules fixed before the run?
- Does the verdict survive swapping the order?
- Did the output change the user's intent or invent anything?
- Is the intent check wired into the live path, or only into tests?
- Can we tell whether quality got worse this week?
- Are these metrics decision-grade yet?
- Did it keep what the person asked? Separately: did it help them get a better result with less effort?
- What did the output do to who does what, which condition applies to which ask, what is a preference and what is a requirement, and which instruction replaced an earlier one?
- Is the keyword or protected-sentence check the whole preservation mechanism, or only a first filter?
- Is the repaired version checked again with every check? Can an unvalidated draft ever reach the user?
- When a check can't complete, what does the user see, and are they charged?
- How often does the fallback fire, for which kinds of input? Is it becoming the normal experience for some users?
- Did you try it yourself, as a customer, with the kind of messy input real people bring?
- Who wrote the intent notes, and when? Did they see any output first? Can the system under test or its repair step see them?
- Is "neither useful" being counted as a tie? Are fallbacks reported apart from wins?
- Are these useful changes, or cosmetic ones made to meet the target?
- Was the candidate frozen before this set ran? Has this set already been used to tune it?
- Is this a release check or a success rate? How many cases is it?
- Does every failure we've seen have a regression test that checks the relationship, not the words?
- What is the actual size limit, read from the code, and what happens just above it?
- Does the checker catch the known bad cases every time, and is it independent of the model it checks?
- Were both arms run with the same model, settings, attachments and context, in fresh conversations?
- What does each case cost in total, across every model call, and what does the customer pay for it?

## Launch and operations
- Does this gate the current stage, or the next one?
- Does this decision unblock or delay, and what does it cost in days?
- Is the evidence there to sign? Who signs, and are they independent of the builder?
- Can the named first responder actually commit the time, starting now?
- If the founder is unreachable for 72 hours, can the team deploy, stop spending, refund, fix and tell users?
- Can we stop selling one offer without stopping refunds or service to people who already paid?
- What is the cohort cap, and who approves raising it?
- Is anything hard-coded that will go stale on a date?

## Process
- What is decided, what needs a commercial decision, and what is engineering work?
- Has this decision reached the plan, the tests, the customer-facing copy and the release criteria?
- Is this status derived from evidence, or from a board someone updates by hand?
- Is this item blocked by code, by a decision, by an account, or by time?
- What will this cost, and has anyone said yes before we spend it?
- Which judgement call should someone challenge, and how would it be reversed?
- Which of the builder's statements are correct, too broad, too absolute, unsupported or inconclusive?
- Did the requirement fail, or this way of building it? What does the evidence actually cover?
- Were the pass rules fixed before the run? Has anything about the evaluation changed since, and who reviewed it?
- If we switch this off, where does the traffic go instead?
