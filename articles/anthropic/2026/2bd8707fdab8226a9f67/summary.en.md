---
article_id: 2bd8707fdab8226a9f67
source_content_hash: 9d2965d9bce54d355574bb2fe756f3940b345f784d893c67c2fbc14d5e8a530d
source_summary_hash: 6b419633b6786cb233f896767f6a16b010e6f33e5d0cf849d269b1f6afdf4517
generated_at: '2026-12-02T01:36:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the same capabilities that enable a security team to find and fix a
  vulnerability
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:36:57+00:00'
  input_hash: 69e73161fcd557df53452bd730de2876d92777f209f68abda22e450e06f6d65e
---

# Expanding the Cyber Verification Program

Anthropic has merged Project Glasswing with its original Cyber Verification Program into an expanded three-tier program: Defense Access, Red Team Access, and Specialized Access, offering vetted security teams advanced models and classifiers with reduced refusals. Evaluations showed that without CVP all tasks were blocked on the first prompt; under Defense Access 46 of 50 trials were blocked, while Red Team Access had no blocks and completed 34/50 tasks, close to the 67.6% success rate without safeguards. The post also reports that Project Glasswing partners found at least 129,000 verified vulnerabilities between April and July 2026.

## Practical use

Helps security practitioners understand eligibility requirements, review timelines, safety and data-retention controls, and how to apply for each tier, and clarifies that general models remain usable for defensive tasks like code review, patching, and vulnerability discovery in their own source code.

## Evidence and limitations

The vulnerability count comes from a survey of a subset of Glasswing partners and may be an underestimate per the company. CyScenarioBench is Anthropic's own evaluation covering only 10 challenges with 5 attempts per tier, and Specialized Access review involves the US government and is restricted to organizational applications.

[Source](https://www.anthropic.com/news/cyber-verification-program)
