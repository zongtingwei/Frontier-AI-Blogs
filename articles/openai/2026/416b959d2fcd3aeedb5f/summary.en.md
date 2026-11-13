---
article_id: 416b959d2fcd3aeedb5f
source_content_hash: d1e05cf9f93b1d2dd729905f48dfd4d71dc4cf2779c32bbdb6d92a2516c0f23a
source_summary_hash: c2020d993dd4be1e65fb3e8754d734e422b3d6e62b2b0553e6de667016a12b08
generated_at: '2026-11-13T15:25:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: and the combined recall of prompt + image stack catches 658/685 (96.1%
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 3504a7c3446eaee5f7698df57921a8e812ae9aef68d68d5437c8acb5cea881ab
---

# ChatGPT Images 2.0 and Thinking Mode System Card

The report introduces ChatGPT Images 2.0 and its accompanying thinking mode, which adds reasoning and tool calls during generation, can incorporate web search, and can generate multiple images at once; its safety stack builds on Images 1.5 with stronger protections against more realistic deepfakes, using three layers: an upstream safety text classifier to block prohibited requests, a safety reasoning model to monitor and block prohibited inputs and output images, and a final review before display. In automated adversarial evaluations, 685 of 3,112 instant-mode generations (22.0%) were judged policy-violating, with image-layer detection of 87.3%, prompt-layer detection of 77.2%, combined recall of 96.1%, and a safe-output rate of 99.1%; among 6,944 thinking-mode generations, 6.7% were policy-violating, combined recall was 87.5%, and the safe-output rate was 99.2%. In biochemical risk assessments, experts judged that a small number of images could help novices produce dangerous substances, prompting mitigations appropriate to high biological capability, including an image-specific biosafety policy, a safety monitor validated on a 772-image evaluation set, offline conversation review, and account bans; provenance tools include C2PA metadata and imperceptible watermarks.

## Practical use

The report explains the layered safety architecture and the definitions and roles of prompt- and image-level blocking, the construction of adversarial metrics IT/PT/CT/RU/SO, and how thinking mode reduces policy-violating generations through Safe Completions. Its image-model biological risk assessment process and C2PA/watermark provenance approach can inform multimodal safety-stack and evaluation design.

## Evidence and limitations

The evaluations use purpose-built adversarial prompts rather than representative user traffic, violation labels and recall depend on agreement among evaluation graders and may contain judgment errors, and thinking mode required repeated runs to collect enough violating samples, making its statistical setup not fully comparable with instant mode. Biological risk conclusions rest on limited cases judged by individual experts, and this April 2026 deployment-time document does not cover long-term performance in live use.

[Source](https://deploymentsafety.openai.com/chatgpt-images-2-0/chatgpt-images-2-0.pdf)
