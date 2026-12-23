---
article_id: 1b667a11f9a62c748253
source_content_hash: 990bf570e1d56d83c6c7d019bb027fa233061c0b55fcbade3f39d93938660b32
source_summary_hash: 0ebb0a135aa6c016b37b689049cbc24b33a74bb9c19ba31ded29730d75ae60e5
generated_at: '2026-12-23T01:40:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we introduce malicious fine-tuning (MFT), where we attempt to elicit
  maximum capabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:41+00:00'
  input_hash: 70407e9ca1e8b4656663a8ea1cf0924971593f4232175a45e9cb0de49951ead8
---

# Estimating worst case frontier risks of open weight LLMs

OpenAI's paper introduces malicious fine-tuning (MFT), attempting to elicit maximum capabilities from the open-weight gpt-oss model in two domains: biological risk (RL environments with web browsing trained on threat-creation-related tasks) and cybersecurity (agentic coding environments trained on CTF challenges), then comparing frontier risk evaluations against open and closed models. Results show MFT gpt-oss is weaker than OpenAI o3, which itself falls below the Preparedness High capability level in both bio and cyber; compared with open-source models, gpt-oss may marginally improve biological capabilities but does not meaningfully advance the frontier.

## Practical use

Shows how the MFT evaluation framework is built (RL environments, CTF training), serving as a reference approach for assessing potential harms of future open-weight models; the findings supported OpenAI's decision to release the model at the time.

## Evidence and limitations

Results depend on the paper's evaluation setup and the model versions at the time. The "may marginally improve bio capabilities" claim is the authors' wording, and conclusions cover only bio and cyber domains, not other risk types.

[Source](https://openai.com/index/estimating-worst-case-frontier-risks-of-open-weight-llms)
