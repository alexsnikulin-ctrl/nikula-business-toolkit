# Vibe coding: how to evaluate a prototype before launch

**Original article author:** [Alexander Nikulin](https://nikula.one/blog/author/aleksandr-nikulin) · [NIKULA](https://nikula.one)

**Source:** [Original Russian article](https://nikula.one/blog/vaibkoding-vozmoznosti-i-ograniceniia), 2026-12-19. Practical adaptation and English translation, version 2026-12-20.

[Русский](../../ru/web/vibe-coding.md) · [Index](../../README.md)

## Objective

Decide whether an internal tool built by a domain specialist with AI is ready to go live. In February 2025, Andrej Karpathy coined the term *vibe coding* for a workflow in which people describe tasks in everyday language and rarely read the code. Collins named it word of the year that November. AI-assisted development can retain engineering oversight of architecture, testing, security and documentation.

## Test the business logic with one report

A marketer knows which data to compare and what decision the manager needs to make. Start with that decision. Suppose the manager needs to know when to investigate a drop in leads. Here is a sample acceptance test.

1. Specify the sources, time zone, deduplication rule and alert threshold. Compare complete periods of equal length.
2. Prepare a report by hand using test data. Before generating code, record the expected lead count and whether an alert should fire.
3. Ask the AI to build a prototype. Compare its calculation with yours. Repeat with a duplicate lead, then with one source unavailable. The report should flag missing data so the manager can distinguish an outage from falling demand.
4. Give the developer the test cases, expected results and discrepancies. Keep the tests for the next version.

## Estimate the cost of going live

Track time spent clarifying requirements, designing the architecture, writing and reviewing code, testing and integrating changes. Measure elapsed time from request to release separately. For a small tool that previously lacked funding, compare development and support costs with the cost of preparing reports by hand.

The article cites three distinct findings.

- In an [October 2026 survey by Karat and The Harris Poll](https://karat.com/resource/ai-workforce-transformation-report/), 82% of US technology leaders surveyed reported shipping more products and features. Meanwhile, 67% reported longer lead times for new features and 44% reported more code defects.
- The authors of [Writing Code vs. Shipping Code](https://doi.org/10.3386/w35275) studied more than 500,000 GitHub developers. Across three generations of AI tools, commits rose by a cumulative 240% and releases by 30%.
- In six teams covered by [Microsoft’s December 17, 2026 report](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/12/New-Future-Of-Work2026.pdf), the median wait for the first review comment rose from 1.21 to 8.65 hours. The share of changes merged within 30 days barely moved. The authors did not establish that AI caused the delay.

The article’s chart gives the share of leaders reporting more time spent reviewing AI output (72%), refining requirements (60%), designing architecture (60%), testing (54%) and writing code (39%). The author attributes the breakdown to a secondary source on Medium. These percentages do not measure how teams divide their working hours.

## Make the release decision

The author recommends an independent technical review before deploying a commercial product. Pay particular attention to access to personal data, financial transactions, corporate integrations and server administration. Record who reviewed the implementation, which tests passed and who will support the service. Keep critical operations on test data until someone qualified can verify them.
