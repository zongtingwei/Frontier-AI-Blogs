---
article_id: b5c71cb23878477ca8a3
source_content_hash: 5388bbc603c47d35b9039835b4fcff47e8467d34c9637209c3abd9d773526db4
source_summary_hash: a5c999251e090b0f282db84b5c20fbae1b27c476603a1a9917fe8d4c5fea5c9a
generated_at: '2026-11-16T12:41:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: use existing G Suite account credentials to login to Windows 10 devices
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:18+00:00'
  input_hash: bf008152f4b4ff14bd2da59ce83b0e5c26b67afc4c74df3c76c64ff6cca1282d
---

# Enhanced Security for Windows 10 Devices Now Generally Available

This post announces general availability (previously beta) of Windows 10 device management and security: admins can manage Windows 10 devices via the Admin console, and use Google Credential Provider for Windows to let users log in with existing G Suite credentials with SSO, protected by Google's anti-hijacking and suspicious login detection. G Suite Enterprise, Enterprise for Education, and Cloud Identity Premium customers can additionally enforce device compliance and perform cloud actions such as device wipe and config pushes.

## Practical use

Helps admins understand which editions include login/SSO versus device management, and that multiple devices per user are managed at no additional cost within G Suite and Cloud Identity.

## Evidence and limitations

Device management is not available to G Suite Basic, Business, Education, Nonprofits, and Cloud Identity Free customers; the end-user experience is unchanged until the credential provider is installed, as described in 2020.

[Source](https://workspaceupdates.googleblog.com/2020/04/enhanced-security-windows-10-google-login.html)
