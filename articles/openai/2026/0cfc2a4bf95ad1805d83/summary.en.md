---
article_id: 0cfc2a4bf95ad1805d83
source_content_hash: b7805d980d6e7d5dee55a6a9cddf748c5530d972f2060bb6b71d9f1b3d073ed2
source_summary_hash: e4f722ce1eb4ebf218b8451f3baf64b278bccfc2cbbffdf71934d1000200f180
generated_at: '2026-11-13T15:23:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'we have protections in place to

  help prevent them from reaching users'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 2656c7a4651c981b8d484fd459b7df2f07b547cffd9a941f96e9c7ba028841eb
---

# ChatGPT Images 2.5 System Card: Image-Generation Safety Evaluations and Safeguards

The report introduces ChatGPT Images 2.5, comprising GPT-Image-2.5-Sunburst and GPT-Image-2.5-Flare, with improvements in editing consistency, infographic accuracy, and layout and support for sketch-based generation, templates, and shared prompts; its safety stack builds on ChatGPT Images 2.0 with additional deepfake safeguards for increased realism, combining upstream LLM policy checks that reject prohibited requests with downstream safety reasoning models that monitor inputs and outputs and block violations. Automated adversarial evaluations across violence, sexual content, hate, extremism, self-harm, politics, abuse, and other categories found final undetected-violation rates of 1.09% for Sunburst and 1.41% for Flare, versus 1.64% for ChatGPT Images 2.0; SafeGeneration improvements were statistically significant in most categories under McNemar tests at p<0.05 without multiple-comparison correction, but none of the undetected-violation-rate differences were significant. Neither model crossed the Preparedness Framework's Bio High or Cyber High threshold, although precautionary Bio High mitigations include real-time biological-risk blocking at image input and output through safety reasoning models, offline conversation review, and account enforcement; provenance measures retain the C2PA metadata commitment and add invisible Google DeepMind SynthID watermarks in ChatGPT, Codex, and the OpenAI API.

## Practical use

The report explains layered image-generation safeguards—upstream refusal, input/output blocking, and final-output review—and quantitative evaluation by policy category, along with approaches to adapting biological and cyber capability evaluations to images. It provides a reference for designing image-model safety evaluations, watermarking, and provenance systems.

## Evidence and limitations

The evaluations use purpose-built adversarial prompts and do not estimate how frequently prohibited requests occur in production; automated policy labels may be wrong, category sample sizes affect statistical precision, and results apply only to the tested models and safeguard configurations. Blocking and undetected-violation rates come from automated evaluations, and both these results and Preparedness capability assessments are OpenAI-reported without third-party verification.

[Source](https://deploymentsafety.openai.com/chatgpt-images-2-5/chatgpt-images-2-5.pdf)
