---
article_id: bb20bea04473c8b8480b
source_content_hash: 3e6a67e631e1571cea18644a57067843d52d1aa2483924000bc32d0717f5201f
source_summary_hash: a783ac6b9e2c950b88294af0d8e0cb636c0fc982e41db4a35a7144d8e9062748
generated_at: '2026-11-16T12:45:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Admins can now configure multiple sets of authentication rules
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:17+00:00'
  input_hash: 91ae92910916ee8b5ab6ae43ddc60e9f36f92843a91d7ab3e864c8da1f34fc8b
---

# Enhancements to the SMTP relay service

The blog announced several enhancements to the SMTP relay service: admins could configure multiple sets of authentication rules (e.g., always allow messages from one IP address, allow another only if TLS-encrypted, and require SMTP AUTH from another IP range); a newly supported SMTP AUTH method using Google application-specific passwords, available only to registered Google Apps users; a text description field for each IP address or range; and selective enable/disable of approved IP ranges.

## Practical use

Lets administrators set granular authentication and security policies for mail relay based on IP origin, managing access rules flexibly.

## Evidence and limitations

SMTP AUTH was at the time only available to registered Google Apps users; feature descriptions reflect the announcement date.

[Source](https://workspaceupdates.googleblog.com/2014/06/enhancements-to-smtp-relay-service.html)
