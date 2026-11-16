---
article_id: c1d2c3226b7fd2c5dbfd
source_content_hash: c8f0fec4fc4725e51997519f07321b059231f8d8e4836a636d3c9d601fc9849f
source_summary_hash: 6618352062e3d533c0f7df573a95b8d298e65d2ece47b5572969f7085e508448
generated_at: '2026-11-16T12:43:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we will disable both SSLv3 and RC4 support at Google's SMTP servers
  and on Gmail's web servers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:57+00:00'
  input_hash: 67cb25b04e948bab96f9e8ebb0736e641dee0991b147446d51a3ed33b3912104
---

# Google to disable SSLv3 and RC4 support for Gmail SMTP after June 16, 2016

The blog announces that Google will disable SSLv3 and RC4 support on its SMTP servers and Gmail's web servers after June 16, 2016. Citing IETF documents, it notes that SSLv3 has been obsolete for over 16 years and RC4 is subject to multiple attacks, with both formally barred from use. After the change, servers sending mail via SSLv3 and RC4 will no longer be able to exchange mail with Google's SMTP servers.

## Practical use

Admins can use this to identify systems still on the old protocols—such as inbound/outbound gateways, third-party emailers, and SMTP relay setups—and follow the Security Blog's suggested actions to move to modern TLS configurations.

## Evidence and limitations

This is a 2016 announcement targeting Google Apps environments at the time; most Google Apps organizations had already stopped using the old protocols, and specific migration steps require the linked Security Blog post.

[Source](https://workspaceupdates.googleblog.com/2016/05/disabling-support-for-sslv3-and-rc4-for.html)
