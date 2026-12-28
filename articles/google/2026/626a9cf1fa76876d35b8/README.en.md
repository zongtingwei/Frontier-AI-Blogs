# Dedicated cryptanalysis safeguards for Gemini

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-27

Google DeepMind announced an update to its Generative AI Prohibited Use Policy banning use of models to degrade widely deployed cryptography, and began rolling out safeguards on its latest Gemini models (presently Carbon and Neon) to block attempts to break common cryptographic schemes, weaken hard cryptographic assumptions, or narrow complexity-class gaps relevant to cryptography. The move relates to a December 2 recommendation by NSA, CISA, and the Office of the National Cyber Director on accelerating post-quantum encryption migration, and a joint commitment by eight AI labs and internet companies. Legitimate uses remain largely unaffected: defenders can still use Gemini for post-quantum code migration, cryptographic library hardening, security reviews, and defensive security operations, while academic and educational uses such as textbook study of cryptography and cryptanalysis algorithms, generating and checking mathematical proofs (e.g., formal verification of the Signal protocol using AlphaProof Code), and broader math and science queries remain supported. Google acknowledges possible unnecessary refusals in dual-use scenarios, will continue to reduce false positives, and collaborates with cyber defenders through the Fairwind Program.

## Practical use

Helps developers and security researchers understand the allowed-versus-prohibited boundary for cryptography-related tasks in Gemini, so they can continue post-quantum migration, library hardening, security review, cryptography teaching, and math proof assistance without triggering the new safeguards, and know that false positives may occur and how to give feedback.

## Evidence and limitations

The safeguards apply only to Gemini's Carbon and Neon models and are in a gradual rollout; the specific interception scope and accuracy are undisclosed. Google's claim of limited impact on legitimate requests is self-reported without quantitative data, and unnecessary refusals in dual-use cases are an officially acknowledged known issue.

[Source](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini)
