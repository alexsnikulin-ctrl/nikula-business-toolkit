# AI-assisted commercial website launch checklist

**Original article author:** [Alexander Nikulin](https://nikula.one/blog/author/aleksandr-nikulin) · [NIKULA](https://nikula.one)

**Source:** [Original Russian article](https://nikula.one/blog/sait-s-ii-nuzen-li-programmist), 2026-12-07. Practical adaptation and English translation, version 2026-12-15.

[Русский](../../ru/web/ai-website-launch.md) · [Index](../../README.md)

## Principle
A working prototype is not a production acceptance test. Assign an accountable engineer to validate architecture, code and operations.

## Launch gate
- [ ] End-to-end checkout, booking or CRM submission tested.
- [ ] Integration errors, duplicate submissions and recovery tested.
- [ ] Mobile usability, speed and expected load tested.
- [ ] URLs, metadata, robots.txt, sitemap and canonical reviewed.
- [ ] Human code and dependency review completed.
- [ ] Secrets excluded from source; AI agent privileges minimized.
- [ ] Backups and a restoration test completed.
- [ ] Maintenance owner and patch process assigned.

Record expected and observed results, evidence, owner and status for each scenario. Block launch for critical payment, data or security defects. See [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) for security guidance.
