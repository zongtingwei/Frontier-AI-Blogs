---
article_id: bd38eb7f6d844296d623
source_content_hash: cf5abbaef282d2a79bcbaecc01e53a97020854e9d2667d3193966532d3274494
source_summary_hash: 1e6c3c1a9f2244ee9b4873275a417f5d7bf6728b8b6a5073b76956e6bf4b7c98
generated_at: '2026-11-16T12:42:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: improves email security by requiring authentication checks and good
  encryption for email in transit
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:41+00:00'
  input_hash: a43d1d9c9cb685ae8d88a1bdb7137184ca57fd2ec72f4f49a0c87a5a52e67316
---

# Gmail making email more secure with MTA-STS standard

Blog describes Gmail starting to enforce the SMTP MTA Strict Transport Security (MTA-STS, RFC 8461) standard in beta, which requires authentication checks and good encryption for email in transit to deter pervasive monitoring and man-in-the-middle attacks. G Suite admins could set MTA-STS policies and reporting for incoming mail in their DNS server, and the security center (Enterprise editions only) would include MTA-STS recommendations. Enforcing Gmail would bounce back intercepted mail, and misconfigured policies at receiving servers could also cause bouncebacks.

## Practical use

Guides admins on the standard's purpose, potential bounceback causes, and configuration steps, and suggests asking partner organizations to deploy MTA-STS policies too.

## Evidence and limitations

Domain-level MTA-STS policies were off by default and needed enabling; security center suggestions were limited to G Suite Enterprise and Enterprise for Education; enforcement was in beta at that time.

[Source](https://workspaceupdates.googleblog.com/2019/04/gmail-making-email-more-secure-with-mta-sts.html)
