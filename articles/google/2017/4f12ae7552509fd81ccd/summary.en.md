---
article_id: 4f12ae7552509fd81ccd
source_content_hash: 8241fef778baca7968dcdc162354bda6b43afc23d0b91208ed113b5fa87a7e03
source_summary_hash: b9e8c4db843a93426137d4af86f13e04abc8b7e6195117bc4e2d056abcc1e19e
generated_at: '2026-11-16T12:44:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: some web applications will require a manual review. Until the review
  is complete, users will not be able to approve the data permissions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:35+00:00'
  input_hash: 4231b253019c73bc6ad65d142691584bf330bbb964576916e769cea1b92f3a2a
---

# Updating Developer Identity Guidelines and Registration Processes to Protect Users

Following a phishing attack that abused the OAuth authorization infrastructure, Google announces supplementary protections: updated app identity guidelines requiring unique app names that do not copy others, with changes to the publishing process, risk assessment systems, and the user-facing consent page to detect spoofed or misleading identities; enhanced risk assessment for new web apps requesting user data, where some apps require manual review before users can approve data permissions (an error message is shown instead), with reviews processed in an estimated 3-7 business days. Developers can test with an owner/editor account and add testers before approval.

## Practical use

Developers can plan publishing timelines accordingly: registering or modifying app attributes may trigger error messages, and web apps requesting user data may need manual review before public release.

## Evidence and limitations

A 2017 policy and process announcement; review timelines and rules follow the official documentation of that time.

[Source](https://workspaceupdates.googleblog.com/2017/05/updating-developer-identity-guidelines.html)
