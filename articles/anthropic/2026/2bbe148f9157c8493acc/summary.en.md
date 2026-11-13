---
article_id: 2bbe148f9157c8493acc
source_content_hash: eba8e4cfb0113b83557820894c6961f4ed6606eeb45a4b9a6fd84e6cf525847f
source_summary_hash: 3ba8d554f44fca264aed310a7fcc5085c5b185a5ef7b999b7b42b368eb2bcc30
generated_at: '2026-11-13T10:48:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We consider an explanation to be good if it leads to an accurate reconstruction.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: f714622ecc7bd0ebb675b35d6fafdb9a8872686241cd9ad89c97ed9d2deb215e
---

# Natural Language Autoencoders: Turning Claude's thoughts into text

Natural Language Autoencoders (NLA) use one model to convert Claude's internal activations into text explanations and another to reconstruct the activations from those explanations, with reconstruction quality as the training signal. Anthropic applied NLA to detect unstated evaluation awareness and investigate training gaming and language anomalies; in audit games with planted hidden motivations, auditors equipped with NLA succeeded 12–15% of the time versus below 3% for controls. Code and demo resources for some open models were released.

## Practical use

Provides a readable activation-analysis method for interpretability and safety auditing research, suited to generating investigation leads that can be checked against independent evidence about model behavior.

## Evidence and limitations

Text explanations can hallucinate, and accurate reconstruction does not guarantee each internal motivation is truthfully explained. Audit games are simplified experiments, and training and inference costs limit word-level analysis and large-scale monitoring.

[Source](https://www.anthropic.com/research/natural-language-autoencoders)
