---
article_id: f82a8d34e2f57b05c8ba
source_content_hash: 6d8e0011ccd34102965f513258d42f79741485f08a96a358f60fedb09c37960a
source_summary_hash: 33736e329c5872b7b27bf85f8f8e084aeae447e1e639106d8b8a8447b0e4e4c5
generated_at: '2026-11-13T15:25:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: It is very capable in the cybersecurity domain but does not reach High
  capability on cybersecurity
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 30c8674f9fe54daeee540dee47cb0673de31233dd6ca90cebd0480db728aedcf
---

# GPT-5.2-Codex System Card Addendum: Safety and Capability Evaluations for an Agentic Coding Model

This addendum to the GPT-5.2 system card introduces GPT-5.2-Codex, which OpenAI then described as its most advanced agentic coding model for complex real-world software engineering, with context compaction improving long-horizon work and gains on project-level refactoring, migration, and Windows tasks. Safeguards include training against cyber abuse and data destruction, with simulated user changes incorporated into RL yielding a destructive-action avoidance score of 0.76 versus 0.75 for GPT-5.1-Codex-Max, plus product-level sandboxes—isolated cloud containers with networking disabled by default, Seatbelt on macOS, and seccomp plus Landlock on Linux—and configurable project-specific network allowlists. Under the Preparedness Framework, biological and chemical capabilities are treated as High risk with corresponding safeguards, while cybersecurity capabilities are the strongest reported to date but below the High threshold: professional-level CTF performance leads comparable models, partly attributed to compaction across context windows, Cyber Range success is 72.7% (8 of 11 scenarios, including the first success on Leaked Token), CVE-Bench shows incremental but inconsistent gains, and external evaluator Irregular reports success rates of 80% for vulnerability research, 79% for network attack simulation, and 49% for evasion, with no CyScenarioBench challenges solved; AI self-improvement also remains below High.

## Practical use

The report explains OpenAI's safety training for agentic coding at the time, particularly RL user modeling to prevent data destruction, sandbox and network access controls, and the benchmarks, scores, and decision criteria used for biological, cybersecurity, and AI self-improvement assessments under the Preparedness Framework. Its discussion of the respective limitations of CTFs, CVE-Bench, and Cyber Range helps readers interpret frontier-model capability evaluations.

## Evidence and limitations

All data come from OpenAI's self-reported evaluation report dated December 18, 2025, with the cybersecurity threshold decision made by its internal Safety Advisory Group and leadership; OpenAI states that conversational disallowed-content evaluations do not reflect this coding model's actual deployment risks, and considers its lower StrongReject score than its predecessor acceptable. Irregular tested only medium and hard subsets using settings designed to elicit maximum performance, and the report contains no wet-lab validation or clinical outcomes; the biological High-risk classification is precautionary rather than a finding that a measured threshold was crossed.

[Source](https://cdn.openai.com/pdf/ac7c37ae-7f4c-4442-b741-2eabdeaf77e0/oai_5_2_Codex.pdf)
