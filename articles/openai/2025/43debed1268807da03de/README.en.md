# Operator System Card: Safety Evaluations and Layered Mitigations for a Computer-Using Agent

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/72c5d16df18fe90a0b76ad4839aecbd2ebd945360e14b161fcaceb3d6b17e07d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-01-23

The report introduces Operator, a research preview powered by a GPT-4o-based Computer-Using Agent (CUA) that reads screenshots and simulates cursor and keyboard actions to complete browser tasks such as ordering food, booking tickets, and shopping; supervised learning teaches screen perception and click control, followed by reinforcement learning for reasoning, error correction, and adaptation. Risk assessment included internal and external red teaming across 20 countries and 24 languages and Preparedness Framework evaluations, with a 1% success rate on tool-enabled biorisk tasks and no more than 10% success on each main autonomous-replication task, both rated Low; layered mitigations achieved 97% harmful-task refusal on an internal dataset, 92% average recall for confirmation before high-risk actions across 607 tasks, 94% recall for proactive refusal of high-risk tasks, a reduction in susceptibility across 31 prompt-injection scenarios from 62% without mitigation to 23%, and prompt-injection-monitor performance of 99% recall and 90% precision across 77 attacks. The unmitigated model made 13 errors across 100 tasks, confirmation mechanisms could reduce risk by approximately 90%, and watch mode required users to supervise activity on sensitive sites; a March 11, 2025 update opened the computer-use-preview API to Tier 3–5 developers, reported an OSWorld score of 38.1%, and recommended human supervision and sandbox isolation.

## Practical use

The report offers a reference for systematically evaluating and deploying agents that operate graphical interfaces, including concrete biorisk and model-autonomy tasks, prompt-injection monitor design and metrics, and layered confirmation, refusal, and supervision mechanisms. It also covers the API release's incremental risk analysis and recommended developer safety practices.

## Evidence and limitations

At the time, CUA was a research preview best suited to short, repetitive browser tasks, with weaker performance in complex environments such as slides and calendars and in non-browser settings, while OCR was prone to errors on random strings such as DNA sequences and API keys. Red teaming used simulations to avoid real-world harm and may have missed worst-case scenarios, high evaluation refusal rates do not guarantee equivalent deployment performance, and adversarial defenses against prompt injection remain an open research problem.

[Source](https://cdn.openai.com/operator_system_card.pdf)
