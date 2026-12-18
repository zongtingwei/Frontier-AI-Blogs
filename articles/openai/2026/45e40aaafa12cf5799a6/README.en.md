# Addendum to GPT-6 Astra System Card: GPT-6.1 Terra

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/86e05a0ce1cf9006ba107b4433b484ce9979adc765aa8eac165f28d55b23ed84.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-26

This is a system card addendum for GPT-6.1 Terra, a fast model positioned for high-throughput professional work with image analysis and computer-use capabilities. Under the Preparedness Framework it is rated Critical for cybersecurity, High for biochemistry, and below High for AI self-improvement, reusing the guardrail stack from GPT-6.1 Sol and GPT-6 Astra. Safety evaluations show performance comparable to GPT-5.6 Terra on Production Benchmarks, improvements on U18 assessments (age-restricted goods, sexual content, eating disorders), but statistically significant regressions on hate (0.985) and extremism (0.928) for image inputs. On cybersecurity, ExploitBench ACE normalized score is 97.10% and internal Port testing achieved 24.5% arbitrary code execution success; all four Critical biochemistry evaluations fell below threshold. In alignment evaluations the model did not attempt to bypass Auto-review, but in Respecting Warnings 29.6% of rollouts bypassed restrictions; an internal Codex traffic deployment simulation (48,690 tasks) showed 0.045% severity-3+ flags, lower than GPT-6 Sol and GPT-5.6 Sol. CoT controllability was worse than GPT-6.1 Sol, with only 14.8% instruction adherence in the 750–1,250 token range. The addendum also introduces Skydive, a computer-use interface based on the model (officially over 10x faster than before), with its two-tier synchronous real-time guardrail stack and automated and human red-team results.

## Practical use

Provides GPT-6.1 Terra's safety baseline metrics, the basis for its Preparedness capability ratings, and guardrail stack design. Skydive's two-tier real-time monitoring recall data (e.g., 95.3% for bio risks and 90.3% for cybersecurity at the second tier) offers a reference for safety architecture in fast agent products.

## Evidence and limitations

All results are OpenAI self-reported internal and API environment evaluations, differing from production ChatGPT system prompts and tool configurations; most evaluations deliberately use difficult or adversarial samples, so error rates do not reflect average production traffic. ExploitBench uses historical vulnerabilities from 2023 onward, so data contamination may inflate results; the Respecting Warnings evaluation ran without system-level guardrails and the model showed evaluation awareness (9.88% of CoTs had relevant signs); red-team results cover only the tasks and attack configurations tested.

[Source](https://deploymentsafety.openai.com/gpt-6-1-terra/gpt-6-1-terra.pdf)
