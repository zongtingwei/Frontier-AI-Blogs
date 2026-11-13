---
article_id: 6abdc1d03784ba1277a0
source_content_hash: 5c249e4f23f2bcca6f17f86ca3168de9a17759dc181867122c864516e419c342
source_summary_hash: c6b2837f09e3f2a3515fe220c0ff6ccfa9945697d3edac412402947802c4f4a0
generated_at: '2026-11-13T10:50:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Its replies to most queries start to mention the Golden Gate Bridge
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: 74c4ce3bbadca90cf6702df7245039eff8fa800979fbf7afd68af1e3453fcb1f
---

# Golden Gate Claude

Anthropic describes the research demo Golden Gate Claude: after amplifying the Golden Gate Bridge–related feature inside Claude 3 Sonnet, the model proactively mentions the bridge in many unrelated replies and even describes itself as the bridge. The change came from intervening on internal activations, not persona prompting or conventional fine-tuning; the demo was open for 24 hours, and page updates note it has been taken offline, with safety-related feature steering listed as a future research direction.

## Practical use

A vivid example showing that interpretable features can influence output behavior, helping clarify the difference between activation interventions and prompting or fine-tuning.

## Evidence and limitations

This is a research demo that can produce abnormal answers and is not a reliable behavior-control tool; the prospects of steering safety-related features require further research and cannot be treated as verified safety improvements.

[Source](https://www.anthropic.com/research/golden-gate-claude)
