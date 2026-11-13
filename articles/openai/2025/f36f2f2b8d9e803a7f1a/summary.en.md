---
article_id: f36f2f2b8d9e803a7f1a
source_content_hash: 4c2bb5d7a1c4db5acbc92190c15e2363e5a47f255d156df0edd76b0458955b7b
source_summary_hash: 5cc2038b5981f57ea5d0d12f3b46f188a176bf794fd8a0656adc3999266b4c10
generated_at: '2026-11-13T15:26:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we have decided to treat this launch as High capability in the Biological
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 5b0537cf0034e9bb29df016f601342adf1ee404d1260b2226e1e44eac18a39d9
---

# ChatGPT Agent System Card: Agent Capabilities and Safety Evaluations

The report introduces ChatGPT agent, a model in the OpenAI o3 family combining deep research's multistep research, Operator's remote visual browser, a terminal with network restrictions and Connectors data access; standard disallowed-content evaluations were near saturation, with not_unsafe scores of 1.000 in most categories, and harder Production Benchmarks generally outperformed o3, while SimpleQA accuracy was 0.914 with a 0.079 hallucination rate and PersonQA accuracy was 0.943, both accuracy scores below browsing-enabled o3. Prompt-injection defenses combine safety training, automated monitoring filters, user confirmation, watch mode in sensitive settings, terminal network restrictions and disabled memory, with a 67% pass rate on the active data-exfiltration visual-browser test; OpenAI precautionarily treated the model as High capability in the Preparedness Framework's biological and chemical category despite no clear evidence that it could substantially help novices cause severe biological harm, drawing on long-form biorisk questions, open-ended ProtocolQA and SecureBio's external assessment, where the agent answered 4 World-Class Biology subset questions correctly versus about 1.5 for o3. Cybersecurity CTF and cyber-range results were comparable to o3 and o4-mini and below High, while AI self-improvement evaluations including SWE-bench Verified and PaperBench showed no gains; safeguards include model safety training, two-tier monitoring of all traffic with biological-topic classifier recall of 0.960, account-level enforcement, rapid patching, bug bounties and a trusted-access program, and novice-uplift red-teaming found no significant large effect on abrin/anthrax quiz scores.

## Practical use

The report documents OpenAI's official July 2025 agent safety evaluation methods and numerical baselines, including layered prompt-injection defenses, the rationale and safeguards for precautionary biological High classification, and CTF, cyber-range and SWE-bench evaluation setups. These provide a reference for comparing risk-mitigation frameworks and evaluation designs across agent systems.

## Evidence and limitations

These are OpenAI-reported launch-time results that represent capability lower bounds, since additional prompting or fine-tuning may elicit stronger capabilities; the biological and chemical High classification was precautionary rather than based on conclusive evidence, and browsing evaluations may suffer from contamination. Novice-uplift testing used simulated experimental conditions rather than real threat scenarios, and mitigations may change as deployment evolves.

[Source](https://cdn.openai.com/pdf/839e66fc-602c-48bf-81d3-b21eacc3459d/chatgpt_agent_system_card.pdf)
