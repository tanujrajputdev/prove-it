# Claims and privacy

A false public claim is the cheapest launch risk to prevent and one of the most expensive to suffer: legal exposure, store rejection, and a reader who can disprove you in ten seconds.

## Claims

### Inventory every claim, everywhere
Claims hide in places humans don't review. Check:
- headline, hero, feature lists, pricing cards, comparison tables, FAQs;
- the privacy policy, terms, refund policy, support page;
- app-store and extension-store listings, including their privacy questionnaires;
- structured data (JSON-LD), page metadata, social cards;
- files AI search engines read (`llms.txt`, markdown pricing pages);
- blog posts, docs, emails, onboarding copy, error messages;
- unmounted components and old pages still reachable by URL.

### Classify each claim
Keep a claims register: **claim | where it appears | evidence source | owner | status**.

- **Approved:** true today, backed by deployed behaviour or a measurement.
- **Approved once X:** true when a named change ships.
- **Hold for evidence:** plausible, but nothing proves it yet.
- **Provisional / coming soon:** clearly labelled as not yet available.
- **Retired:** removed everywhere.

### Rules
- **No claim that isn't already true in the deployed product.** "Truth in pricing copy is non-negotiable." No pricing promise goes public unless the backend can enforce it exactly.
- **Measure what the user experiences.** A latency claim measured on one component, sold as end to end, is false. Split numbers by path when they differ.
- **Never claim a number you haven't measured.** No invented metrics, testimonials, user counts or ratings. A decimal rating from a single client reads as invented.
- **Public numbers are generated from the same constants the system runs on**, and docs change in the same commit as the code.
- **Retiring a claim:** stop making it. Don't overcorrect into a new false statement. A load-bearing claim needs real repositioning, not find-and-replace.
- **Enforce it in the build.** A claims check that fails the build on banned phrasings stops fixed claims from coming back. Widen it when a paraphrase slips through.
- **One approved wording, versioned and signed, used verbatim everywhere.** Contradictions between surfaces (a support page promising refunds "typically" while the terms deny them) become disputes.
- **Promise only what you can keep in a normal working week.** Publish response times as targets unless you can honour them as commitments.
- **Demos never fabricate.** Don't show the product knowing information the user never supplied, or working faster than it does.
- **Claims about winning** need a blind comparison against the user's free alternative, with rules fixed before the run, and a human review before anything goes public (`ai-quality.md`).

## Privacy

### Verify by observation
Build a data-flow table, field by field: **data | collected where | sent where | stored where | how long | who can access | how it's deleted | what the user is told**.

Fill it by inspecting real network traffic and storage, not by reading the policy. Include retries, background requests, persistent device or install IDs, analytics events and error payloads.

### Rules
- **Disclose before collecting.** Legal pages exist before any personal data or analytics is collected.
- **Disclosure ships with the behaviour.** A change in what's collected updates the privacy page, terms and store answers in the same release, behind a switch that starts off. Count who is affected before changing it.
- **Research the applicable rules first** (the store's policies and the privacy laws where your users are) and cite them in the change.
- **Opt-in for anything sensitive**, never ticked for the user; accepting the terms doesn't switch it on.
- **Don't collect data without a consumer**, and don't promise uses you don't perform (consent for "training" with no training pipeline is a false claim).
- **Minimal payloads.** Review queues and analytics carry metadata, not raw user content or secrets.
- **Deletion means deletion of access**: every credential type revoked, billing cancelled, open checkouts expired, and the stated data removed or the stated retention honoured. Report partial failure honestly; never answer "deleted" when part of it failed.
- **Anything installed in a user's environment** is opt-in, uses the host's supported extension points, has a clean uninstall, and ignores input that isn't the user's own.
- **Privileged writes go through the server.** A browser writing straight to the database lets bots insert rows and can leak who has signed up through "already registered" messages.

## Legal basics before launch

- The legal entity, its address and governing law appear where law and payment processors require them.
- Terms, privacy and refund policies have a version, an effective date and a named approver.
- When a third party sells on your behalf (a merchant of record), the terms, privacy and refund wording say so, and say where refund requests go.
- Tax and legal wording is checked by a qualified professional before it's published.
- Store identity: check that your product name isn't already used by another listing.
