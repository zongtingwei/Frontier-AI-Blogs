---
article_id: e258fe41ba82a7475f5f
source_content_hash: 076a592481e7e6dd75270bd223c4880ad4ba8eda3c55bf68903f6a697cbc2c5f
source_summary_hash: ea86e657d612bd2be1dabce817e465c6cb59ede55481575543d19a4a44c9bb17
generated_at: '2026-11-13T10:45:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the number of reasoning tokens extracted by distillers is consistently
  10 to 100 times lower
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:14+00:00'
  input_hash: a8db8c7fcc736c5771b948ffb651ef326ce92d772b90cecf02f30a9bf403f379
---

# Strengthening our defenses against distillation attacks

The article describes three categories of measures Anthropic uses against distillation activity that unauthorized parties use to extract Claude's capabilities: restricting the flow of reasoning content, using a two-stage classifier to block extraction, and raising the cost of repeated attempts through rate limits, bans, and charges. Anthropic estimates that after the new defenses, the number of reasoning tokens extracted from its own platform dropped roughly 90–99%. The article also reports reasoning summaries weaken distillation training effectiveness, and acknowledges the defenses required some legitimate integrations to change and still misblock some requests.

## Practical use

Gives model providers a defense reference spanning inference-content access control, behavioral detection, and account governance, plus an approach to measuring impact via extraction volume and downstream training effectiveness.

## Evidence and limitations

The effectiveness figures are vendor estimates for its own platform; durability is unknown and the defenses have not yet faced highly sophisticated, sustained bypass attempts. Allegations against other companies are Anthropic's claims and are not independently verified in the article.

[Source](https://www.anthropic.com/news/distillation-defenses)
