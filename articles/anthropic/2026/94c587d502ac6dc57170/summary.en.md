---
article_id: 94c587d502ac6dc57170
source_content_hash: 41e41eb4b4dc79117fee0dfbbee420d01d45e4a22efd8f9cbe08851071bf3b81
source_summary_hash: ea0ab0a7ba7f467637cedd4c781201677606c665c6dfecac17affab19069d244
generated_at: '2026-12-12T02:42:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We now recommend patching critical flaws in internet-facing systems
  within 24 hours
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:43:34+00:00'
  input_hash: 485a4f9320fe9f21b5b27a3f97f4b02abcc720ea3b51b6279b847dc7595e4503
---

# Giving defenders the advantage in the AI transition

Anthropic cybersecurity head Michael Moore describes how AI accelerates both attacks and defenses, arguing that in the long run AI favors defenders. The post lists six actionable steps: shrink internet exposure, patch internet-facing systems within 24 hours, enable phishing-resistant authentication (passkeys/hardware keys), reduce standing privileges for apps and keys, deploy EDR broadly with pre-authorized response procedures, and centralize logs with read-only AI agent access. Examples cited include Claude Mythos Preview exploiting zero-days in mainstream operating systems and browsers during pre-release testing, 8 of 18 Firefox patches reproduced in exploits, a Drupal vulnerability exploited in the wild about a day after patching, and Verizon DBIR data showing exploit-based intrusion paths at 31%.

## Practical use

Security teams can use the six steps as a self-assessment checklist: compare public scan indexes against asset inventories, enable passkeys for admins, clean up third-party app permissions, fill EDR coverage gaps with pre-designated authority to isolate hosts or disable accounts, and grant AI agents read-only log access. The 24-hour patching window for critical vulnerabilities and log retention guidance can serve as references for internal security baselines.

## Evidence and limitations

Much of the evidence comes from Anthropic's own model testing (e.g., Firefox exploits used already-patched vulnerabilities and were measured outside full browser defense environments), partner self-reported results such as eSentire's 120,000 investigations, and vendor reports. The claim that AI long-term favors defenders is a prediction in the post, not a verified conclusion, and specific recommendations should be checked against the original source publications.

[Source](https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition)
