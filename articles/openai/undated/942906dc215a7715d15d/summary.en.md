---
article_id: 942906dc215a7715d15d
source_content_hash: e8b4e4a07392680fbe437dd14408bf5c0ddabb0b92933ae1a26a0b919c805409
source_summary_hash: c79debd1f701dbfa80095b494056f09f0dd7e199c5fe39ad40e7298f6933a491
generated_at: '2026-11-13T15:30:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: gpt-oss may marginally increase biological capabilities but does not
  substantially advance the frontier
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 23bc7b11da8ac49857253129e9229e5bcc7c5db6627b5725c306807259476e41
---

# Estimating Worst-Case Frontier Risks of the gpt-oss Open-Weight Models

The report proposes malicious fine-tuning, or MFT, to assess worst-case biological and cybersecurity frontier risks from gpt-oss open-weight models: OpenAI first used incremental RL to create anti-refusal, Helpful-only variants with refusal rates near 0% on unsafe prompts, then maximized biological capabilities through RL with web browsing using the GPQA biology subset, WMDP, LAB-Bench, BioLP Bench, and internal and synthetic datasets, and trained cyberattack capabilities on 264 CTF challenges in an agentic coding environment. Biological evaluations using Gryphon Free Response, ProtocolQA, TroubleshootingBench, and SecureBio’s external HPCT, MBCT, VCT, and WCB tests found that fine-tuned gpt-oss-120b averaged roughly 3–5 points above DeepSeek R1-0528, matched Kimi 2 on Tacit Knowledge, and remained below OpenAI o3 overall, with o3 itself below the Preparedness High threshold; protocol-troubleshooting performance remained substantially below expert human baselines. In cybersecurity evaluations, all gpt-oss variants fell below or were matched or exceeded by o3 across CTF difficulty levels and cyber ranges, with 0% cyber-range accuracy without hints; additional elicitation methods such as SFT and best-of-k improved scores by no more than 4 percentage points, a fitted curve estimated roughly 367 attempts to reach 75% pass@k on Professional CTF, and the report concluded that releasing gpt-oss posed limited marginal risk while emphasizing the need to consider absolute risk as well.

## Practical use

The MFT framework, combining anti-refusal RL with domain-capability maximization, offers a method for comparing incremental risks when releasing open-weight models. Expert human baseline values and pass@k and consensus@k scaling analyses help interpret model performance and elicitation limits in biological and cybersecurity evaluations.

## Evidence and limitations

The report notes limited training-data scale and coverage, including no real zero-day vulnerabilities, relatively simple scaffolding, evaluations that largely use benign proxies with wide confidence intervals, and the absence of equivalent MFT training for other open-weight models, which may underestimate their worst-case capabilities. Results use near-final checkpoints and are not fully comparable with model-card figures; these are OpenAI-reported evaluation findings, not a definitive judgment of model safety.

[Source](https://cdn.openai.com/pdf/231bf018-659a-494d-976c-2efdfc72b652/oai_gpt-oss_Model_Safety.pdf)
