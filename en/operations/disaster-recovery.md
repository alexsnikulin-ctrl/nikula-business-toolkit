# Website disaster recovery runbook

**Original article author:** [Alexander Nikulin](https://nikula.one/blog/author/aleksandr-nikulin) · [NIKULA](https://nikula.one)

**Source:** [Original Russian article](https://nikula.one/blog/cboi-beget-kak-my-vosstanavlivali-saity), 2026-11-18. Practical adaptation and English translation, version 2026-12-15.

[Русский](../../ru/operations/disaster-recovery.md) · [Index](../../README.md)

## Preparation
Assign owners and critical business functions. Define recovery time objective (RTO) and recovery point objective (RPO). Keep independent off-provider backups and a separate offline copy. Test restoration regularly.

## Incident response
1. Record outage time, affected functions and provider status. If compromise is suspected, isolate affected systems and preserve evidence.
2. Compare provider recovery expectations with RTO and activate alternative infrastructure if required.
3. Restore verified files, database and configuration. Validate backup integrity and rotate compromised secrets where appropriate.
4. Test DNS, TLS, forms, integrations, payments, booking and background jobs before redirecting traffic.
5. If full restoration is delayed, provide a temporary page with working contacts and verified business functions.
6. Reconcile data, monitor errors and document the root cause.

The published Beget incident describes restoring Baden Development from an independently stored backup and setting up temporary pages for eight resorts. This is a case lesson, not a recovery-time guarantee.
