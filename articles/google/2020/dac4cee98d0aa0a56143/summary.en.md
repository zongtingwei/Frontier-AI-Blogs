---
article_id: dac4cee98d0aa0a56143
source_content_hash: 6d899fdda4a1c5138d98f4d221ce3a49ebeb8f069b0eae41b4c14b666ccc4b20
source_summary_hash: ec95a537f8620d8d5012d66fc7c1de7ec838e3d6a8da0b7a2bdb45b882d64def
generated_at: '2026-11-16T12:41:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: block apps from accessing any OAuth 2.0 scopes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:21+00:00'
  input_hash: 4d7d89a2fedd903f5ba3d1d7ea952f38b3639038c83088b02c2ee73260faccf6
---

# App access control adds ability to block apps from accessing G Suite data

The blog announced an improvement to app access control: admins could now block apps from accessing any OAuth 2.0 scopes, making it easy to quickly restrict apps deemed high-risk or compromised. A blocked app could not access data from Google services on iOS, Android, or the web, and users attempting to authorize it would see a customizable error message.

## Practical use

Admins can use the feature at Admin console > Security > API controls > App access control to quickly block compromised apps and combine trusted, limited, and blocked states to manage third-party app access to G Suite data.

## Evidence and limitations

At the time the feature was not available to G Suite Essentials and G Suite Enterprise Essentials customers; the blog dates from July 2020, and current functionality should be checked against official documentation.

[Source](https://workspaceupdates.googleblog.com/2020/07/block-apps-access-control-google-data.html)
