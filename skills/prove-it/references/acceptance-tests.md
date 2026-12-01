# Acceptance tests for stateful flows

Launch failures live in retries, races and partial failures, not in the first clean run. Prove the happy path once, then break it on purpose.

## How to write an acceptance case

Each case has:
- an ID and the ticket it accepts;
- three to five hostile permutations (below);
- **one invariant**: the outcome that must hold whatever happened, stated about persisted effects, not about a function's return value;
- the evidence to store;
- a result: PASS, FAIL, BLOCKED or NOT RUN (`evidence.md`).

Good invariants read like:
- "One charge per intended purchase."
- "Replay converges with no duplicate effect."
- "Only a funded, entitled period is granted."
- "Units are conserved: granted = available + reserved + consumed + revoked + expired."
- "Rejected output costs zero."
- "Same final entitlement, whatever the event order."
- "Ready only after the grant is durable."
- "No renewal or resurrection after deletion completes."
- "Unknown is visible; no false zero."
- "A failed evidence query blocks; it never passes."

## Hostile permutations

Pick the ones that apply to the flow.

**Concurrency**
- Two tabs or two devices start the same purchase.
- Two requests race for the last unit, on separate database connections.
- A double click.

**Time and ordering**
- A timeout after the external system created its object (recover by a stable key before creating another).
- Callbacks delayed, duplicated or out of order, including same-second events in both orders.
- Replay of old events.
- Calendar edges: the 31st, a leap day, midnight in the relevant time zone, daylight-saving changes, year end, a reservation that crosses a period boundary.

**Partial failure**
- The worker is killed before, and after, each commit boundary.
- The completion write fails with a server error.
- The client disconnects before, and after, the result.
- Partial output followed by a failure.
- Delivery succeeded but the response was lost.

**Configuration and versions**
- A deliberately wrong configuration (price, mode, portal option) must block.
- Old clients on every surface during a switch change.
- Mixed policy versions during a rollout.
- A direct API call that bypasses the interface.

**Lifecycle**
- Cancellation, deletion or a plan change in the middle of the flow.
- A payment arriving after account deletion, in an old tab.
- A duplicate or revoked approval.

**Recovery**
- A switch turned off mid-flight.
- Restore a backup to an isolated target and replay later events: no resurrected customer, no second charge, measured recovery time and data gap.

**Market and money edge cases** (when they apply)
- A buyer in an unsupported region, or one who changes location at checkout.
- A zero-decimal currency.
- A failed extra-authentication step.

## The engineering test sequence

1. **Rebuild an empty database** from the tracked migrations, and separately upgrade a copy of the previous schema. Missing schema must disable purchases, not break them silently.
2. **Pin configuration** in a test environment, test every enabled offer, and deliberately supply a disabled or wrong-mode price. Prove nothing crosses environments or tenants.
3. **Run one realistic lifecycle** on the processor's test clock, then each failure path separately. Deliver duplicates and permutations, and compare persisted effects.
4. **Race on independent connections.** Kill workers before and after each boundary, disconnect clients, then restart and reconcile.
5. **Rehearse rollout skew:** stale clients, mixed policy versions, attempts to buy forbidden offers or from forbidden places.
6. **Restore and replay** (above).
7. **Reconcile:** import the processor's statement fixtures, and have someone independent trace individual items. A failed import counts as incomplete, never as zero.

## Rules for tests themselves

- **A guard that has never failed is not known to work.** A regression test must fail on the code before the fix.
- **Build the regression test from the exact input that failed** in production or review.
- **Check what the test drives.** It must go through the real entry point, or it proves nothing about the product.
- **A stub is a claim about the real system.** Verify stubs against the real system's behaviour, not against what the client expects.
- **Verification tools need their own tests**, and must not depend on the thing they verify (a migration that records its own application can't detect later edits).
- **Test suites that exit successfully on an empty run** hide missing tests. Assert that tests actually ran.
- **Use dedicated test accounts**, plan any temporary limit changes and their reversal, and make clean-up count-first and transactional.
