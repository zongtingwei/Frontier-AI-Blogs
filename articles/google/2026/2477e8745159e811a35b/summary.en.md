---
article_id: 2477e8745159e811a35b
source_content_hash: 85c28e95a29321db603e33f4c7ee209658e6539c82fc76fc92a988b70bc739d8
source_summary_hash: b44dd6c3bd0d277b23c92439564b42895b39189725bc0b9090aa5dc6501d4cf1
generated_at: '2026-11-16T15:49:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Spoken language understanding technologies have been deployed for decades,
  enabling features such
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: a68aad75fb61a3b828a56a8f412fcd16ff2d31e19f886d3749584cedd5af511f
---

# AISLAC Joint Impact Report for SL2T 1.0 (Google DeepMind sign language-to-text model)

The report describes Google DeepMind's SL2T 1.0, a model translating American Sign Language (ASL) to English text, deployed in Gboard and Live Transcribe on Android. It uses a transformer architecture with 130 2D keypoints per frame (face, body, hands) extracted via MediaPipe Holistic, plus geometric augmentation like one-hand masking and mirroring; video is processed on-device and discarded, with only keypoints uploaded and no input/output logs retained by Google unless users opt into evaluation. Benchmarks: FLEURS-ASL zero-shot BLEU 25/BLEURT 70 (one-hand variant 32/74), PRESTO-ASL 67/85, FSboard 64% exact match. Testing included internal deaf employees, external diary studies, and AISLAC committee trials across search, social, messaging, and low-risk face-to-face scenarios; feedback was broadly positive (efficient short tasks, less typing fatigue, dual interface aids turn-taking, handles ASL/PSE/SEE and one- or two-handed signing). Key limitations include low sensitivity to non-hand cues (facial expressions, nodding), errors on polysemous and regional signs, hallucinated 'ghost text', digit distortion (e.g., 207 to 2007), single-signer tracking, 60-second context cap, no punctuation or editing commands, and no training or evaluation with signers under 18. The report lists P0/P1 issues with mitigations and explicitly prohibits high-risk uses (medical, legal, education, employment decisions), stressing it cannot replace certified human interpreters to meet ADA and similar accessibility obligations.

## Practical use

Readers can learn SL2T 1.0's input representation, benchmark metrics, privacy design for deployment, and explicit usage boundaries; deaf users, accessibility product teams, and policymakers can judge suitable scenarios and the legal basis for not replacing human interpreters; engineering teams can reference its P0/P1 issue taxonomy and AISLAC community-consultation governance model.

## Evidence and limitations

This is an official self-account by Google DeepMind and AISLAC for this release; benchmarks were self-selected and self-reported by the development team, and product claims and improvement promises (e.g., reduced hallucinations, future features) rest on official statements without independent verification. The model was not designed or evaluated for high-risk scenarios, and formal efficacy assessments (e.g., demographic subgroups, signers with motor impairments, Black ASL) are still ongoing.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/putting-sign-language-ai-into-users-hands/aislac-joint-impact-report-for-sl2t-1-0.pdf)
