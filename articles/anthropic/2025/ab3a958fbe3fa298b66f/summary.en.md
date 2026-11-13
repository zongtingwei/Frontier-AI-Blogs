---
article_id: ab3a958fbe3fa298b66f
source_content_hash: 6090987fca721b7db9d7471ef7e7246a5b92616058fecdbe27df2a566cb95978
source_summary_hash: 091e9a9434eb73d38756da5d6725871b56eeb0ad3ee02964747aa8342f1dae85
generated_at: '2026-11-13T10:49:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We use reinforcement learning to build prompt injection robustness
  directly into Claude's capabilities.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: b79b4a18668dc469961e332e6843e47e288c15220ded389ea57a924802818042
---

# Mitigating the risk of prompt injections in browser use

The article explains how malicious instructions embedded in web pages, emails, and interfaces can hijack browser agents to perform unauthorized actions or leak information, and describes three defenses: reinforcement learning training, untrusted-content classifiers, and expert red-teaming. In Anthropic's internal adaptive Best-of-N attack evaluation, Opus 4.5 alone had an 8.0% attack success rate, dropping to 1.4% with improved defenses. These improvements supported the expanded Claude for Chrome rollout to Max users at the time, but the article explicitly notes prompt injection remains unsolved.

## Practical use

Helps browser agent developers understand the risks of combining untrusted content with action permissions, and offers a defense approach combining model training, runtime detection, and human red-teaming.

## Evidence and limitations

Attack success rates depend on internal attackers, test environments, and defense configurations, and do not represent a uniform risk level in real deployments. Low success rates can still cause substantial harm and do not guarantee immunity to unknown attacks.

[Source](https://www.anthropic.com/research/prompt-injection-defenses)
