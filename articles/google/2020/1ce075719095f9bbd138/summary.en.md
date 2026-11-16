---
article_id: 1ce075719095f9bbd138
source_content_hash: a22974fd92f66757987d46bd71a8f3e6d3a2d71061a5cc96a04ea739c67f16ae
source_summary_hash: 622278ba72e328816438263257c38bab3917ba26966e44b5613770ccfa01365a
generated_at: '2026-11-16T12:48:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can use Context-Aware Access (CAA) to create granular access control
  policies for
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:28+00:00'
  input_hash: ede5ab867541434939151f82f7dd669d9cc5abc82c42e93ab88c3ae27518bf84
---

# Context-Aware Access for SAML Apps Becomes Generally Available

Google moved Context-Aware Access for SAML apps from beta to general availability. Administrators can create policies for pre-integrated or custom SAML apps using attributes such as the user, location, device security status, and IP address; policies evaluate sign-in when Google is the identity provider, and third-party identity providers can federate through Google Cloud Identity.

## Practical use

Organizations can impose access conditions on specific apps based on identity, network location, and device status, reducing unintended access. Policies created during the beta persist, and the feature is available by default, but administrators must enable policies before they affect end users.

## Evidence and limitations

The feature is limited to G Suite Enterprise, G Suite Enterprise for Education, and Cloud Identity Premium; the other editions listed in the source are not eligible. The source describes access-control capability and provides no measured security outcomes.

[Source](https://workspaceupdates.googleblog.com/2020/09/context-aware-access-saml-apps-generally-available.html)
