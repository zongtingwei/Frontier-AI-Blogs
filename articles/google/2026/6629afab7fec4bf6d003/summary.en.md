---
article_id: 6629afab7fec4bf6d003
source_content_hash: 370db032b483def4a1ef8e7537fe6a156a392d679d05baac77bbbff34aead6d8
source_summary_hash: de4f388ecaba87e818aff2851d4719eb84a563a04bec9d6fd2db79f93e085839
generated_at: '2026-11-16T11:09:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: protect today's Meet traffic from the theoretical risk of being harvested
  and decrypted by a future quantum computer
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:02+00:00'
  input_hash: 4cec5d6940226870ba6b5bf746d22ecbb9b1fac8158326596a3aca1d37be8354
---

# Google Meet Now Uses Post-Quantum Cryptography

The blog announces that Google Meet calls now use post-quantum cryptography (PQC), starting with laptop web clients and meeting room hardware, with mobile support coming soon. The change guards against potential future cryptographically relevant quantum computers, particularly the Store Now, Decrypt Later risk of traffic being harvested and decrypted later; the blog notes no such quantum computer exists today. Meet previously used quantum-safe encryption for client-side encrypted (CSE) calls, the update is invisible to users, and no admin or end-user action is required; the gradual rollout for web and room hardware started October 12.

## Practical use

Security and compliance teams can track the scope, timeline, and zero-configuration nature of Meet's encryption upgrade when assessing quantum-safe migration of their communication infrastructure, and the blog links Google Cloud's PQC roadmap as a reference.

## Evidence and limitations

Mobile support was not yet available at publication; the threat is theoretical since no cryptographically relevant quantum computer exists, and the protection addresses possible future decryption of collected traffic.

[Source](https://workspaceupdates.googleblog.com/2026/10/google-meet-now-uses-post-quantum-cryptography.html)
