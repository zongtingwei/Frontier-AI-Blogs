---
article_id: 626a9cf1fa76876d35b8
source_content_hash: a7510168cbb2e66a97a6e3625966f4981f8e83f1e6d21fdf3089c80810df012c
source_summary_hash: 0027dacc63d4ba8ec45593c71970fd967d3b74679e806ccef067f8cc139182ff
generated_at: '2026-12-28T00:35:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we have started rolling out safeguards on our latest Gemini models
  (presently Carbon and Neon)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-28T00:36:47+00:00'
  input_hash: c8443f0904fe34f739a79acc45d9e98e8c4b1f5a5b9ecaf3fa95a7369934f07f
---

# Dedicated cryptanalysis safeguards for Gemini

Google DeepMind announced an update to its Generative AI Prohibited Use Policy banning use of models to degrade widely deployed cryptography, and began rolling out safeguards on its latest Gemini models (presently Carbon and Neon) to block attempts to break common cryptographic schemes, weaken hard cryptographic assumptions, or narrow complexity-class gaps relevant to cryptography. The move relates to a December 2 recommendation by NSA, CISA, and the Office of the National Cyber Director on accelerating post-quantum encryption migration, and a joint commitment by eight AI labs and internet companies. Legitimate uses remain largely unaffected: defenders can still use Gemini for post-quantum code migration, cryptographic library hardening, security reviews, and defensive security operations, while academic and educational uses such as textbook study of cryptography and cryptanalysis algorithms, generating and checking mathematical proofs (e.g., formal verification of the Signal protocol using AlphaProof Code), and broader math and science queries remain supported. Google acknowledges possible unnecessary refusals in dual-use scenarios, will continue to reduce false positives, and collaborates with cyber defenders through the Fairwind Program.

## Practical use

Helps developers and security researchers understand the allowed-versus-prohibited boundary for cryptography-related tasks in Gemini, so they can continue post-quantum migration, library hardening, security review, cryptography teaching, and math proof assistance without triggering the new safeguards, and know that false positives may occur and how to give feedback.

## Evidence and limitations

The safeguards apply only to Gemini's Carbon and Neon models and are in a gradual rollout; the specific interception scope and accuracy are undisclosed. Google's claim of limited impact on legitimate requests is self-reported without quantitative data, and unnecessary refusals in dual-use cases are an officially acknowledged known issue.

[Source](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini)
