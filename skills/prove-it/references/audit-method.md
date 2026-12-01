# Audit method: a full multi-domain review

Use this for "audit everything" requests. It scales from a solo app to a multi-repository product with billing, clients, AI and user data.

## Order by risk and dependency

Close what could invalidate everything downstream first. Polishing a dashboard is worthless if the code it reports on isn't what's deployed.

1. **Source identity:** which repositories, commits and deployments are real (`evidence.md`).
2. **Catastrophic controls:** spend brake, kill switch, input limits, revocation, readiness (`reliability-ops.md`).
3. **Correctness of authentication, data and billing.**
4. **Runtime reliability.**
5. **Client surfaces.**
6. **Product and AI quality.**
7. **Analytics and metric validity.**
8. **Operational evidence:** backups, incidents, people.
9. **The launch gate itself.**

## Phase 0: reconnaissance

Before judging any domain, write a context document that every later step uses unchanged:
- **Artifact identity:** source head versus deployed identity, per channel.
- **Surfaces:** every place the product runs or publishes, who can publish it, and how fast each can be reversed (minutes, hours, days, irreversible).
- **Cross-boundary contracts:** contract, producer, consumers, what enforces it, and what happens on drift. "Nothing enforces it" is a finding.
- **Control inventory:** control, where it lives, its scope (per process or shared), whether it is enforced (technically, by policy, advisory, or impossible).
- **People and access:** who has access to what, against their documented role.
- **Systems of record:** owner, backup owner, MFA, recovery path, criticality tier.
- **The team's own status, as hypotheses** to verify, never to repeat.
- **Contradictions** between the team's documents, each turned into a finding.
- **Evidence boundaries:** what you can and can't observe, and what would close each gap.
- **What you already suspect is wrong**, named early so the domain reviews test it.
- **What is already genuinely strong.**

## Domain sequences

Split the audit into domains, each with:
- a **one-line question** it answers. For example: "Can every payment, credit, refund and dispute be reconstructed?";
- what's in scope and out of scope (and which sequence owns each excluded item);
- an **overlap rule**: one sequence owns each fact, and the others cite its finding ID;
- what must be read completely;
- which live, read-only probes are allowed.

Typical domains: governance and release identity · backend runtime · data integrity and backups · authentication and identity lifecycle · AI quality · billing mechanics · analytics and metric integrity · observability and incident response · security and privacy engineering · each client surface · website, dashboard and admin truth · testing and certification · infrastructure, capacity and recovery · commercial and unit economics · legal, privacy and claims · organisation, access and continuity.

Each domain report has:
- an opening verdict;
- scores per area, with reasons. Don't score operational controls above about 7 of 10 from source reading alone;
- gate judgements per stage (trusted beta, public, paid, 10× scale, 100× scale, enterprise);
- a findings register (`<AREA>-<SEVERITY>-<NN>`, severity tied to its gate);
- what is genuinely strong;
- phased remediation;
- the invariants the domain must keep;
- a definition of done;
- a table closing earlier findings, each closed only with deployed evidence.

## Synthesis

- Reconcile all registers into a few programmes of work.
- Resolve contradictions between domains.
- Give a verdict per stage.
- Set **one dependency-ordered critical path**, labelling every item as needing **code**, a **decision**, an **account or access**, or **time**.

## Conduct

- Read-only. Audit exact commits in clean, detached checkouts.
- No spending, and no changes to production.
- Production readings are cheap, public, read-only requests, each timestamped.
- Unknown is a finding, not a blank.
- Check an auditor's claims against the code before acting on them: auditors are sometimes partly wrong. Mark each claim confirmed, confirmed with changes, or partly correct, and record what they missed.
- Tie each requirement to the stage it gates, and say what skipping it costs, or builders will read the audit as busywork.
- Credit what is well built. A balanced audit recommends targeted hardening, not a rebuild, when that is what the evidence supports.

## Review a review

When someone hands you their own audit or test guide to judge, grade it by dimension: ease of use, coverage of visible behaviour, privacy inspection, functional testing, failure paths, authentication and sessions, coverage across surfaces, evidence discipline, release reproducibility, security depth, sign-off quality. Then say what it is and what it isn't. "A strong manual test guide, but not yet a release certification" is a useful verdict.
