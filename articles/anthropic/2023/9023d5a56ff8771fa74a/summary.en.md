---
article_id: 9023d5a56ff8771fa74a
source_content_hash: 4f69cb1af0817cb4d61296d8788fd9ac5f4d52990e02ab41b41a265317363162
source_summary_hash: 910a03959651063a1eba92a616789afd2cdf829139f6faba4bd35367d52d0808
generated_at: '2026-11-13T10:50:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It generates longer, more structured responses and follows formatting
  instructions better.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:15+00:00'
  input_hash: 5e45ed7da8a09de65cc0fd71930d3eab079ae840abd358612e976a9f5fde105d
---

# Releasing Claude Instant 1.2

The article introduces Claude Instant 1.2, then available via API, positioned as a faster and cheaper model supporting conversation, text analysis, summarization, and document understanding. Anthropic says the new version improves structured responses, formatting adherence, citation extraction, multilingual ability, and Q&A; Codex scores rose from 52.8% to 58.7% and GSM8K from 80.9% to 86.7%. It also reports reduced hallucinations and stronger resistance to jailbreaks in automated red-team testing.

## Practical use

Useful for understanding comparison dimensions when lightweight model versions are upgraded, especially distinguishing math, code, formatting adherence, and safety testing.

## Evidence and limitations

The numbers come from official benchmark evaluations and do not directly translate to real-world task success rates; the text omits full test setups and does not quantify the hallucination reduction, and safety improvements do not mean jailbreaks cannot occur.

[Source](https://www.anthropic.com/news/releasing-claude-instant-1-2)
