---
article_id: 78fb2d687aacc1781776
source_content_hash: 822da07e9b9e836178d96a5700880ff3304cc0361732086f9022254c2844ad41
source_summary_hash: 82787bf9dfdbe1c81ee91a754304c8cf2195dd4750e38e6cb028b1b560d10dda
generated_at: '2026-11-13T10:46:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A classifier reviews actions Claude is about to take, such as navigating
  to a new website
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:05+00:00'
  input_hash: b900afaaa3faed7b322f1f42f339a8c546386975a47e41114a050e1254b2c18f
---

# Claude in Chrome is generally available

The article announces that Claude in Chrome was then open to all paid plans, using existing logins to read pages, fill forms, and carry out tasks across pages, with a safety classifier checking actions against the user's request before execution. Protections combine model training, tool-result probes, and action review; in stronger attack evaluations, the company reports that with full protections some models saw no successful attacks, and Fable 5's success rate was 0.3%.

## Practical use

Helps understand the layered protection design for browser agents, and how enterprises can constrain automated actions through allowed domains and human approval.

## Evidence and limitations

Zero success rate in evaluations does not guarantee real-world safety, and attack methods will evolve; some statistics apply to attacks that actually reached the model. It supported only Chrome at the time, and local files and other apps still require the desktop version.

[Source](https://claude.com/resources/articles/claude-in-chrome-generally-available)
