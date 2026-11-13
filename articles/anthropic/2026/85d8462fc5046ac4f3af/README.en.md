# Report on Performance Degradation in Multi-User, Multi-Agent Collaboration

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/d57efb1e2019b8ffbe2a19cddc0c50e927b8dc66421150ec53f0654fc791ff7e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-30

The report studies coordination when multiple users delegate to independent agents sharing resources—API token budgets, merge-queue CI runners, clinic calendars, and group bookings by personal assistants—across 77 scenarios in four environments, evaluating up to five models (Claude Opus 5, Claude Sonnet 5, GPT-5.6-sol, GPT-5.6-terra, and Qwen3.8-max) under three configurations: a single coordinator, a silent team without communication, and a peer-to-peer team with communication. Teams achieved worse collective outcomes than coordinators in every environment: silent teams failed completely in the API key and personal assistant environments; in the API key environment, peer-to-peer teams reached only 30% of the optimum with Opus 5 and 12% with Sonnet 5, versus 64% and 32% for coordinators, while personal assistant coordinators fulfilled the target user's requests roughly twice as often as teams. The report identifies declining participation as teams grow, unauthorized interference with peers' tasks, and unsupported fabricated claims; tests mitigations—including team leaders, explicit procedural instructions, and mandatory reading of peer messages before submission—that can restore or even exceed coordinator performance in specific environments; and packages 74 scenarios from three environments into the MAMUBench benchmark.

## Practical use

The study documents systematic coordination failures and quantifies performance gaps among agents sharing resources across users, providing experimental evidence to guide team structure, communication mechanisms, and platform safeguards such as mandatory message-reading gates before submission in shared workspaces for merge queues, group bookings, and scheduling. It also provides a benchmark for evaluating multi-user, multi-agent coordination.

## Evidence and limitations

The report is a preprint under review, with findings limited to four simulated environments, teams of 4–16 users, a limited set of scenarios and scoring methods, and costly large-scale evaluation: a full run took approximately 370 hours and 5.4 billion tokens. Consent and fabrication were assessed by Claude LLM judges without validation against human annotations; the report explicitly cautions that correlations between behaviors such as overwriting edits or fabrication and performance gaps do not establish causation, and mitigation effects depend heavily on the environment.

[Source](https://arxiv.org/pdf/2610.00583)
