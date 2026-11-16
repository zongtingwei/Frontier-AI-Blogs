---
article_id: 335ebbfbac3dfd4165fb
source_content_hash: f09e3a40d76ef6d18a320fa996030111acb6ee9a2c679b91fe49b30a1f61e11b
source_summary_hash: c00da9cfdb42c8e57fb1c3dd28f16f8c35a11426ee05891dde47e5b06813ea2f
generated_at: '2026-11-16T07:28:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It is a 295B-parameter Mixture-of-Experts (MoE) model, with 21B active
  parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:34+00:00'
  input_hash: 3c02f9454a3bf16c19b325db6bc7a8e8007450db53d3e2bf1b1869af58aa64c0
---

# Hy3 Preview: Tencent Releases Open 295B-Parameter MoE Model

Tencent released and open-sourced Hy3 preview, a 295B-parameter MoE model with 21B active parameters, supporting three inference modes and a 256K context window. It is the first model trained after Tencent rebuilt its pretraining and reinforcement learning infrastructure in February 2026. Officially reported gains cover STEM reasoning, in-context learning, instruction following, coding, and Agent benchmarks (e.g., SWE-bench Verified, BrowseComp), with conversation quality improved via URM (user feedback modeling) and RLHF; it is already integrated into Tencent products including Yuanbao, CodeBuddy, and Tencent Docs.

## Practical use

Readers can learn the model's architecture, benchmark coverage, deployment toolchain (open weights supporting vLLM and SGLang), and pricing (Tencent Cloud API plus personal token plans from 28 yuan/month), and developers can download the weights to independently verify its performance on coding agents and long-context tasks.

## Evidence and limitations

Benchmark scores, A/B tests, and company-reported efficiency figures (e.g., 54% lower first-token latency in CodeBuddy) are self-reported and not independently reproduced; the blog acknowledges known weaknesses such as poor recovery from tool-call errors and sensitivity to inference hyperparameters.

[Source](https://hunyuan.tencent.com/hy3-preview)
