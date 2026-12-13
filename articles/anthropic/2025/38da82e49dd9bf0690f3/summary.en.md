---
article_id: 38da82e49dd9bf0690f3
source_content_hash: bb97b6e48c8c423a7cf5e60f7a3f053820ab285b395838ef92a66fabd4664fb7
source_summary_hash: e0342b923d150fbd534fba93619c1d5e5eb266074789ac4414cfe76259ccf628
generated_at: '2026-12-13T12:41:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Sonnet 4.5's reference designs were preferred by Diode's electrical
  engineers 8 out of 10 times
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:04+00:00'
  input_hash: e2f8d955e05d5b9332a98404fbb065a1a37a612b35686d2693e39cb472478cb1
---

# Making Claude a better electrical engineer

Anthropic partnered with circuit board maker Diode Computers to have Claude automatically generate PCB reference designs from chip documentation, using Diode's Starlark-based domain-specific language Zener. Training improvements targeted common failure modes such as omitting datasheet configuration details, misreading reference schematics, and misusing Zener. Evaluation used a custom testbench that scores high-level requirements, and in blind comparisons Diode's electrical engineers preferred Claude Sonnet 4.5's reference designs 8 out of 10 times.

## Practical use

Shows how explicit success criteria and expert-scored testbenches can define and improve model performance on domain-specific agentic tasks, and provides a template for how enterprises can partner with Anthropic to improve Claude; also useful for engineers using Claude Code to generate hardware design documentation.

## Evidence and limitations

Evaluation samples came from Diode's test set and preference judgments were made by Diode engineers, making this a company-reported result without disclosed sample size or statistical details. Improvements are reflected in Sonnet 4.5 and later models, and conclusions are limited to this reference design task, not other electrical engineering tasks.

[Source](https://claude.com/resources/articles/making-claude-a-better-electrical-engineer)
