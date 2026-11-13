# Estimating Worst-Case Frontier Risks of the gpt-oss Open-Weight Models

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/dbd97a15deaa6c37976ef809c10879213b39115c51b98f1cf645fd33129e66d7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes malicious fine-tuning, or MFT, to assess worst-case biological and cybersecurity frontier risks from gpt-oss open-weight models: OpenAI first used incremental RL to create anti-refusal, Helpful-only variants with refusal rates near 0% on unsafe prompts, then maximized biological capabilities through RL with web browsing using the GPQA biology subset, WMDP, LAB-Bench, BioLP Bench, and internal and synthetic datasets, and trained cyberattack capabilities on 264 CTF challenges in an agentic coding environment. Biological evaluations using Gryphon Free Response, ProtocolQA, TroubleshootingBench, and SecureBio’s external HPCT, MBCT, VCT, and WCB tests found that fine-tuned gpt-oss-120b averaged roughly 3–5 points above DeepSeek R1-0528, matched Kimi 2 on Tacit Knowledge, and remained below OpenAI o3 overall, with o3 itself below the Preparedness High threshold; protocol-troubleshooting performance remained substantially below expert human baselines. In cybersecurity evaluations, all gpt-oss variants fell below or were matched or exceeded by o3 across CTF difficulty levels and cyber ranges, with 0% cyber-range accuracy without hints; additional elicitation methods such as SFT and best-of-k improved scores by no more than 4 percentage points, a fitted curve estimated roughly 367 attempts to reach 75% pass@k on Professional CTF, and the report concluded that releasing gpt-oss posed limited marginal risk while emphasizing the need to consider absolute risk as well.

## Practical use

The MFT framework, combining anti-refusal RL with domain-capability maximization, offers a method for comparing incremental risks when releasing open-weight models. Expert human baseline values and pass@k and consensus@k scaling analyses help interpret model performance and elicitation limits in biological and cybersecurity evaluations.

## Evidence and limitations

The report notes limited training-data scale and coverage, including no real zero-day vulnerabilities, relatively simple scaffolding, evaluations that largely use benign proxies with wide confidence intervals, and the absence of equivalent MFT training for other open-weight models, which may underestimate their worst-case capabilities. Results use near-final checkpoints and are not fully comparable with model-card figures; these are OpenAI-reported evaluation findings, not a definitive judgment of model safety.

[Source](https://cdn.openai.com/pdf/231bf018-659a-494d-976c-2efdfc72b652/oai_gpt-oss_Model_Safety.pdf)
