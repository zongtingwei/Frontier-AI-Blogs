---
article_id: 09c601288d0e4ee081af
source_content_hash: d0249743d581e32a81713c211bf6cc1da6934f3311931c45a66a8efa14c9b50e
source_summary_hash: 2af9ccd46446d6b539de7121845f11c20db6958166ba99f89e65dffbdf2fafa2
generated_at: '2026-11-16T12:42:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: turn off classic Hangouts video calling for your organization
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:34+00:00'
  input_hash: 75938c83b39856160b42e09762bb4a8bd40b7659365158a8005ebd41dfa5d487
---

# Transition your organization to use only Hangouts Meet for video calls

The blog explains that G Suite admins can turn off classic Hangouts video calling in the Admin console so all calendar video calls in the organization use Hangouts Meet; saved classic Hangouts video call URLs in Calendar are hidden and no longer joinable. The setting is OFF by default for existing customers and ON for new customers, is reversible, and does not affect video calling from Hangouts Chat or classic Hangouts chat.

## Practical use

Provides the concrete path (Apps > G Suite > Google Hangouts > Global settings, check All Meetings use Meet) and advises admins to check usage via the Hangouts Meet audit log before enabling.

## Evidence and limitations

Does not affect events scheduled by people outside the organization; replaced calls must be manually re-added as Meet links in Calendar; using a custom meeting name for ad-hoc Meet calls requires all participants to be in the same domain.

[Source](https://workspaceupdates.googleblog.com/2019/04/transition-your-organization-to-use-meet.html)
