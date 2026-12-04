---
article_id: 0ebf437038886fa63816
source_content_hash: 615b0d37eeec2e92cb88ae0a5a79fcc0b7155ef1bc7b98de409fd8631f996145
source_summary_hash: f47cbf13e116d296feacd60281b89b6f4ea8331ddba77537071dd0049b3721f0
generated_at: '2026-12-04T12:16:00+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Auto-connect is in beta and works with connectors whose provider
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:01+00:00'
  input_hash: 07ea07af1f7b59fdfd2fbdb65897f94074f7b6b56de2c4020ba97c863cb18662
---

# Plugins Automatically Connect When Members Log In to Claude

The post says administrators on eligible Team and Enterprise plans could configure a plugin once, even without an identity provider, and members with matching email addresses connected automatically when logging in to Claude. Claude checked organization membership and matched members by email, not SSO, MFA, or the connected application's sign-in rules. When someone left, Claude stopped signing them in, but access already granted by a service lasted until it expired, so the person also had to be removed from that service before their email address was reused. Setup required choosing Managed authorization, selecting Claude-issued, and having an administrator of the connected application add the issuer URL as a trusted issuer. Plugin developers could add support for the mechanism.

## Practical use

It centralizes plugin connection for members and provides concrete offboarding checks for lingering service access and email reuse.

## Evidence and limitations

Auto-connect was in beta and worked only with connectors whose providers supported it. It did not verify SSO, MFA, or application sign-in rules, and previously granted access did not end immediately when a member left.

[Source](https://claude.com/changelog/plugins-auto-connect-at-login)
