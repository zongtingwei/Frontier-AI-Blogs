---
article_id: 43debed1268807da03de
source_content_hash: f7e1aad35ea14ec25eca2fd2068c0216a213489de5c154e196d78b1c26d9673b
source_summary_hash: 02e66984a0ff20d10f49f362337972d51b82f6f2d62b7f4ee5a5682150aff7f2
generated_at: '2026-11-13T15:27:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: combines GPT-4o’s vision capabilities with advanced reasoning through
  reinforcement learning
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 7752be120be286702c84f6241d965560bc378388940fa019641172d07564ad3b
---

# Operator System Card: Safety Evaluations and Layered Mitigations for a Computer-Using Agent

The report introduces Operator, a research preview powered by a GPT-4o-based Computer-Using Agent (CUA) that reads screenshots and simulates cursor and keyboard actions to complete browser tasks such as ordering food, booking tickets, and shopping; supervised learning teaches screen perception and click control, followed by reinforcement learning for reasoning, error correction, and adaptation. Risk assessment included internal and external red teaming across 20 countries and 24 languages and Preparedness Framework evaluations, with a 1% success rate on tool-enabled biorisk tasks and no more than 10% success on each main autonomous-replication task, both rated Low; layered mitigations achieved 97% harmful-task refusal on an internal dataset, 92% average recall for confirmation before high-risk actions across 607 tasks, 94% recall for proactive refusal of high-risk tasks, a reduction in susceptibility across 31 prompt-injection scenarios from 62% without mitigation to 23%, and prompt-injection-monitor performance of 99% recall and 90% precision across 77 attacks. The unmitigated model made 13 errors across 100 tasks, confirmation mechanisms could reduce risk by approximately 90%, and watch mode required users to supervise activity on sensitive sites; a March 11, 2025 update opened the computer-use-preview API to Tier 3–5 developers, reported an OSWorld score of 38.1%, and recommended human supervision and sandbox isolation.

## Practical use

The report offers a reference for systematically evaluating and deploying agents that operate graphical interfaces, including concrete biorisk and model-autonomy tasks, prompt-injection monitor design and metrics, and layered confirmation, refusal, and supervision mechanisms. It also covers the API release's incremental risk analysis and recommended developer safety practices.

## Evidence and limitations

At the time, CUA was a research preview best suited to short, repetitive browser tasks, with weaker performance in complex environments such as slides and calendars and in non-browser settings, while OCR was prone to errors on random strings such as DNA sequences and API keys. Red teaming used simulations to avoid real-world harm and may have missed worst-case scenarios, high evaluation refusal rates do not guarantee equivalent deployment performance, and adversarial defenses against prompt injection remain an open research problem.

[Source](https://cdn.openai.com/operator_system_card.pdf)
