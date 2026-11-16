---
article_id: 8379090b07aabdd2ddab
source_content_hash: 2847028c192445ff67e5b89464e1a2d6a852d3d5add72e633c4bc1a006cd9068
source_summary_hash: 0f889c9726d83f578da1998f11eeee94513cff2b08b445791bfc18576573c51a
generated_at: '2026-11-16T12:47:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Qwen2.5-Coder-32B-Instruct scored 73.7, performing comparably to GPT-4o
  on Aider
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:31+00:00'
  input_hash: 34edd3940210307e7e36af037d130e54c76f822f200d51f3478241b473540789
---

# Qwen2.5-Coder Series Release: Open Code Models from 0.5B to 32B

The blog introduces the open-source release of the Qwen2.5-Coder series, adding four sizes (0.5B/3B/14B/32B) to the previously released 1.5B/7B, covering six sizes total with both Base and Instruct models. According to the official report, Qwen2.5-Coder-32B-Instruct achieves the best open-source results on benchmarks including EvalPlus, LiveCodeBench, and BigCodeBench, scores 73.7 on Aider code repair, 65.9 on McEval, and 75.2 on MdEval, performing comparably to GPT-4o; the 32B pre-trained model reaches SOTA on five code completion benchmarks including Humaneval-Infilling. The blog also shows examples in Cursor code assistant and Open WebUI Artifacts scenarios.

## Practical use

Helps developers choose a code model size based on available resources: Base models can be fine-tuned, Instruct models are ready for chat; license information (most Apache 2.0, 3B under Qwen Research License) and code completion and multilingual evaluation data support selection comparisons.

## Evidence and limitations

Benchmark results are officially self-reported; comparisons with GPT-4o are based on the team's chosen benchmarks and settings (e.g., FIM mode, 8K sequence length); preference alignment uses an internal Code Arena with GPT-4o as judge, a subjective evaluation; the Cursor and Artifacts sections are demonstration examples only.

[Source](https://qwenlm.github.io/blog/qwen2.5-coder-family)
