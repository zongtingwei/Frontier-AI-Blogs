---
article_id: a8c40ae01de0ba3a754b
source_content_hash: 27000e07210d7f4323e721502b6cf838ca7d7394b72bb513d0c0cabe029ea38d
source_summary_hash: 8020652ed9db1785c9f5e8fa56f73d4bf2e9eeeaf641d1211ff3c6e3ce38841e
generated_at: '2026-11-13T10:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: You can directly edit text or code. There’s a menu of shortcuts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: fb3536e0d64633932111c4afc6cb9226e72417167308143a776dda761ba56a6c
---

# Introducing Canvas

The article introduces Canvas, an early beta built on GPT-4o, offering a separate window with direct editing, selection-based edits, inline feedback, and version restore, plus shortcuts for writing adjustments and code review. The team trained behaviors such as opening the canvas, targeted edits, and commenting using synthetic data; OpenAI reports improvements over a prompt-driven GPT-4o baseline in internal evaluations and human preference reviews, with access rolled out by user plan tier.

## Practical use

Shows the design shift from chat to editable workspaces for long-form writing and code collaboration, especially how selection, edit scope, and inline feedback work together.

## Evidence and limitations

Evaluation baselines are prompt-sensitive, and some opening policies were deliberately biased toward different error tradeoffs; internal metrics and human comment ratings do not directly equate to real production productivity, and features were in early beta.

[Source](https://openai.com/index/introducing-canvas)
