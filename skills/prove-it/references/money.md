# Money: pricing, catalog, payments, credits, refunds

Money is where a small bug becomes a refund, a dispute, a tax problem or a lost customer. Hold the highest bar here, at every stage that takes money.

## Contents
- Before anything is built: the offer
- The catalog
- The purchase flow
- Webhooks and events
- Entitlements, credits and usage
- Plan changes
- Refunds, disputes, cancellation, deletion
- Retiring an offer
- Unit economics
- Reconciliation
- Incidents: stop, repair, resume
- The first vertical slice

## Before anything is built: the offer

The commercial decision comes first. Check that it names:
- **who sells**: the legal entity, or a merchant of record that sells on your behalf (which changes contracts, tax liability and settlement data);
- **what is sold**: each offer with its allowance, interval or one-time purchase, and eligibility;
- **the currency, recorded explicitly.** A "$" sign doesn't say which dollar, and an older proposal's currency doesn't decide a new catalog's;
- **prices before tax**, and how totals are shown in each market (tax added on top, or included);
- **where buyers may be**, and which buyer types (consumers, businesses);
- **policies**: refund, cancellation, dispute, expiry, what happens after downgrade or cancellation.

Anything missing is an open decision for its owner. Never fill it with an illustration, a guess or a number from an earlier draft. Don't invent a tier or a price to fill a slot in a table.

## The catalog

One authoritative, versioned, server-side catalog. Each offer has:
- a stable internal identity (never matched to another offer by name);
- a price version and the processor's price ID;
- currency, base price, interval or purchase type;
- allowance or units granted;
- eligibility rules (which plans or accounts may buy it);
- tax configuration;
- effective date and enabled state.

Rules:
- Every surface (website, apps, extensions, billing portal, emails, AI-readable files) reads this catalog or is generated from it.
- The server re-validates the offer **at checkout creation and again at fulfilment**. Client-supplied prices, quantities, plan names or success-page parameters never decide what a customer gets.
- Reject unsupported offers, currencies, intervals and retired price IDs, at the API, not only in the interface.
- A catalog change never rewrites past receipts or existing entitlements.
- The billing portal exposes only approved plans and intervals.
- Anything not yet approved and tested stays disabled, and is hidden and rejected.

## The purchase flow

Follow one order through every record: account → order → checkout session → payment → invoice → event → entitlement → what the customer sees → the processor's statement. Then interrupt and replay it.

Check:
- **One charge per intended purchase.** Two tabs, a double click, a timeout after the processor created the session, a late callback: none creates a second subscription or charge. An intent key per purchase, with the same key returning the existing order.
- **Two distinct purchases stay possible** where they should (two separate top-ups, for example).
- **Customer identity maps consistently** to the processor's customer.
- **"Paid, not yet fulfilled" is a visible state**, shown as "payment received, adding it now, don't pay again", never as "please pay".
- **An abandoned or expired session never claims a payment.**
- **The success page reads the truth** from the server, owner-checked, with distinct states: requires action, expired, pending, paid and being added, active.
- **Every money path has been run end to end through the real hosted pages** in a sandbox before any live sale: purchase, renewal, upgrade, downgrade, failed payment and recovery, failed payment and cancellation, cancel, refund, dispute, declined card, extra authentication.

## Webhooks and events

- **Record receipt durably before processing**, then move through states: received → processing → completed, or failed (retryable) → dead-lettered after N attempts.
- **Acknowledge (2xx) only after the effect is committed.** While retry is possible, return a retryable error. A claim on an event is a lease, so a redelivery during processing doesn't run the handler twice.
- **Exactly-once by business effect.** A unique event ID only stops one delivery being processed twice; the same commercial effect can arrive through different events. Key each effect (a grant per paid period, per pack payment, per refund, per dispute).
- **Arrival order is not chronology.** Apply events by the processor's own ordering of the object's state; an older event never overwrites a newer state. Test same-second events in both orders.
- **Side effects (emails) are idempotent** and keyed, or sent from an outbox after commit.
- **Never let a test lock in a bug.** A test asserting "a handler that raises must not return 5xx" encoded exactly the wrong behaviour.

## Entitlements, credits and usage

- **Allowances follow the paid period.** Anchor a subscriber's allowance to their billing date, not the calendar month, or a subscriber on the 28th gets two allowances in four days. The server returns the current period and reset time; every surface shows those values instead of hard-coded wording.
- **Reserve before the expensive work, settle after.** One atomic transaction reserves units and records an operation. After the work, consume it if the outcome is valid; release it otherwise, exactly once.
- **Durable operation identity.** A retry with the same operation key returns the same operation, never a second debit.
- **Recovery.** A crashed worker must not lose a customer's units forever. Release stuck reservations after a time longer than any request may take.
- **Failed or rejected output costs the customer nothing**, including failures after partial output. Record the provider's cost separately even when the customer pays zero.
- **Record separately:** the period allowance and its service period; purchased lots with their terms; units reserved for in-progress work; units consumed; and every release, expiry, refund, revocation and support adjustment.
- **Choose and document the order of use** (for example: the allowance that expires soonest first, then purchased lots by earliest expiry). Never change it silently between clients.
- **The customer can read their own account:** available balance, what expires when, what was used, and what came from a purchase.
- **Effective entitlement equals what was sold.** Check every limiter (rate limits, abuse caps, IP limits) against the paid allowance. An anonymous-user cap applied to paying users is a broken promise.

## Plan changes

For every supported transition, write down and test: the money adjustment, the entitlement adjustment, the effective date and the customer confirmation. Include failed upgrade payments, repeated requests and changes made in the processor's portal.

A safe default when immediate changes can't be proven yet: downgrades and upgrades take effect at the next renewal, explained clearly. Never issue a second full allowance just because the plan changed. Define what happens to unused allowance and to purchased units.

## Refunds, disputes, cancellation, deletion

- **A refund doesn't cancel by itself, and a cancellation doesn't refund by itself.** Model them separately.
- **Partial refunds can arrive in any order and more than once.** The revocation target is the cumulative refunded share, minus what has already been revoked.
- **Refund before grant, and grant before refund**, both converge to the same final state.
- **Consumed units are never clawed from unrelated purchases** to hide a shortfall. A shortfall becomes a support case.
- **Disputes:** opened, hold the affected units; won, release; lost, revoke what was held.
- **Refund notifications and credit notes are not separate cash refunds.** Don't double-count.
- **Cancellation:** keep intent ("cancel at period end") separate from payment state. Past-due access has a bounded grace period that really ends.
- **Account deletion** cancels billing first and stops if that fails; revokes every credential type; expires open checkouts. A payment that still arrives afterwards grants nothing and triggers a documented remedy (for example, an automatic refund), plus a reconciliation entry. Cancelling future renewals and raising an alert doesn't resolve money already collected.

## Retiring an offer

1. Remove it from new-purchase eligibility on every path: checkout, website, apps, portal, direct API, old links and cached pages.
2. Find who actually pays for it today.
3. Propose an explicit migration or grandfathering policy for them; never change their contract silently.
4. Keep their records on the original terms.
5. Check for name collisions with new offers.

## Unit economics

For each offer, compute the contribution at full use:
- price, minus payment fees (percentage and fixed), platform or merchant-of-record fees, currency conversion, and refunds and disputes;
- minus the supplier cost of delivering the full allowance, including retries, failed attempts and validation calls;
- minus variable infrastructure and support.

Show measured costs, assumptions and remaining uncertainty separately. Check estimates against real supplier invoices. Don't publish or commit to a margin until the finance owner signs it.

## Reconciliation

A reviewed daily export or spreadsheet is acceptable for a first release. Missing reconciliation is not.

Reconcile: customer payments and refunds, tax, fees, settlement and bank deposits, subscription periods, unit grants, usage, reservations and supplier costs. Keep transaction currency and settlement currency separate. **Unknown values appear as exceptions, never as zero.** Records are immutable; corrections are linked reversals; there is never a balancing "plug".

## Incidents: stop, repair, resume

- **Triggers that stop promotion, and suspend new orders in production:** a duplicate charge, an effect on the wrong account, an unauthorised market or tax sale, an unexplained balance difference, a misleading receipt.
- **Never turn off:** refunds, cancellations, evidence intake, completion of already-paid orders.
- **Steps:** preserve IDs and the cutoff time → list everyone affected → name an incident lead and a support owner → decide the customer remedy → post compensating entries → notify through approved channels → replay → re-reconcile.
- **Reopen only with** evidence the customers were made whole, a regression test, and independent approval.

## The first vertical slice

Before building everything, build one path that touches every record, and prove it:
- one paid period granted exactly once, with the client disconnected mid-flow;
- a hold released correctly on a rejected result;
- supplier cost recorded independently;
- a statement of what is implemented, what is simulated, what was tested against the processor's real test environment, and which owner decisions still block live sales.
