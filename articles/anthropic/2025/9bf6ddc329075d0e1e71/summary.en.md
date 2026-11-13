---
article_id: 9bf6ddc329075d0e1e71
source_content_hash: befe1dc14596d58098c23de78b91c2eab4388105d9a08adda3c5a6315e0e9838
source_summary_hash: 39a82a3ae478e6b34b1855a87974ec19a59d97d4160594ff35228188105f50e2
generated_at: '2026-11-13T10:49:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our experiments suggest that models possess some genuine capacity to
  monitor and control
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 7751c5afe670d2761965ef071d80c7a3fb3cef5ae1a54d474f2ad883c2fe98e9
---

# Signs of introspection in large language models

The research injects known concepts into models' internal activations and compares self-reports against internal states, finding that some Claude models can detect anomalies before a concept is mentioned and can judge whether output matches their prior intentions based on earlier activations. Experiments also show instructions and incentives can modulate internal representations of the relevant concepts; however, even under the best injection setup, Opus 4.1 showed this awareness in only about 20% of trials, supporting limited, conditional introspective ability.

## Practical use

Provides an interventional experimental method for testing model self-explanations, useful for research on transparency, behavior debugging, and the trustworthiness of self-reports.

## Evidence and limitations

The experiments rely on artificial injections and specific prompts, so they do not demonstrate reliable introspection in natural settings, let alone consciousness. The meaning of the concept vectors and the underlying mechanisms remain uncertain.

[Source](https://www.anthropic.com/research/introspection)
