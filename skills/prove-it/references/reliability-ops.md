# Reliability and operations

## Day-one controls

These protect against the disasters that can happen on the first day of real traffic. Each must **refuse** traffic, not just alert. Check each one on the code that's actually deployed, not in an open pull request.

| Control | What "present" means |
|---|---|
| Hard spend brake | A shared, durable counter that stops the expensive path when a daily or monthly budget is reached. Alerts are extra, not the brake |
| Emergency kill switch | One setting turns off the expensive or risky path, without a deploy. It has been flipped at least once |
| Maximum input size | Oversized inputs are refused before any paid call |
| Revocation on deletion | Deleting an account kills every credential type, including ones added after the deletion code was written |
| Bounded outbound concurrency and connection pooling | Calls to providers and the database can't grow without limit |
| Readiness that fails | The service refuses to start, or reports not-ready, when critical configuration is missing. Logging the problem and carrying on doesn't count |
| Abort on disconnect | When the client goes away, the upstream work stops, so spending doesn't continue |
| Errors mapped for users | Raw provider or internal errors never reach users; a provider limit shows a clear message |

## Shared state

- Any counter that gates money or abuse lives in a shared, durable store from the first commit. A per-process limit multiplies by the number of workers and resets on every deploy.
- Rate limits held in memory per worker are a scaling bug: don't add workers before the state is shared.
- When something fails, ask whether continuing makes the damage bigger or smaller. Controls that protect money or stop abuse fail closed; supporting features degrade gracefully.

## Capacity

- Peak requests per second ≈ active users × actions per hour × burst factor ÷ 3,600.
- Concurrency ≈ requests per second × measured p95 duration, plus retries.
- Stress the hot spots (the last unit of a balance, a burst of payment events, a reconciliation backlog) on the real database and queues, with the external provider stubbed; check the provider's real quotas separately.
- Measure p50, p95 and p99, failed admissions, connection-pool use, queue age, rate-limit recovery and the spend cap.
- Find what breaks first, and what users see when it does. It's often your own business control.
- Set the launch cohort size from measured headroom, budget, restore time and on-call coverage.

## Recovery

- **A backup is proven only by a restore.** Restore to an isolated target and replay later facts; never restore an old balance snapshot over later financial movements.
- **A clean rebuild must keep the same protections.** Settings applied by hand in a dashboard and never recorded in source control are lost in a rebuild.
- **Every way back is rehearsed:** rollback, restore, switch-off, key rotation. Measure how long each takes.
- **Know every place code runs.** Retire stale deployments and old preview environments; an old personal deployment can serve a pre-fix build with production configuration.

## Release safety

- Who can publish each artifact (backend, website, each client, each package), and how fast can each be reversed? A store-reviewed client can take days to recall, so it gets more scrutiny before shipping.
- Can a broken change be **prevented**, or only noticed? A "manual approval" step with no protection rules behind it is a comment, not a control.
- Verify each deploy is live before starting the next: health version string, a probe with its expected result, the live bundle containing the new code. Record **change | merge | live check**.
- Paid jobs (evaluations, load tests against paid providers) run on a schedule or on explicit request, never on every push, and always state their cost first.

## Incidents

Minimum for a public launch:
- severity levels with examples;
- an incident lead, a communications owner and someone with rollback authority, each named, each with a backup;
- a monitored support inbox and a status page that doesn't depend on the product;
- runbooks written as executable steps, not prose, and checked against reality (one was wrong on 3 of 5 facts);
- alerts that reach a person, tested by triggering them;
- a log of every lever (switch, limit, setting): its default, what it controls, where it lives.

For money incidents, use the stop, repair, resume protocol in `money.md`.

## People and continuity

- Every system of record has a named owner and a backup owner, organisation-owned accounts, MFA and a recovery path. Check that recovery isn't circular (a domain's recovery email routed through that same domain).
- Keep an access register: who has access to what, and whether that matches their role.
- Ask: if the founder is unreachable for 72 hours, can the team still deploy, stop spending, refund a customer, publish a fix and tell users?
- Track the bus factor per function: deploy, rollback, stop spend, database access, refunds, DNS, publishing each client, security response, privacy response.
- Support is an operation, not a policy document: an inbox someone watches, response targets in an unambiguous time zone, and a route for security and privacy reports.
