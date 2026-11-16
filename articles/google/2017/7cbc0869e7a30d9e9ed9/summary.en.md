---
article_id: 7cbc0869e7a30d9e9ed9
source_content_hash: 229453339e28c8888850a9db68b749e2044711412c1b766b576e3bc24c49050f
source_summary_hash: 789cb644aa3788b5535f36b5182c7903cbfc97201f1f2155894d316ebfecfe0b
generated_at: '2026-11-16T12:43:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: allowing you to upload, from within the Admin Console, additional root
  certificates that you want Hosted S/MIME to trust
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:47+00:00'
  input_hash: 243dea5c24df59c513a8e7de6abc9893480f8837a32c87328d7da8511da15f8b
---

# Hosted S/MIME adds controls for uploading Root Certificate Authorities

The blog announces that Gmail's Hosted S/MIME solution now lets administrators upload additional root certificates to trust from within the Admin console. Previously, certificates had to come from trusted root CAs meeting strict guidelines, and non-compliant recipients appeared as not trusted and could not receive encrypted messages. Uploading additional certificates removes the not-trusted indicator, though Google recommends evaluating current certificate best practices.

## Practical use

Enterprise email admins can learn how to upload trusted root certificates in the Admin console to extend S/MIME encrypted messaging to more recipients.

## Evidence and limitations

Limited to G Suite Enterprise customers at the time; accepting additional root certificates only removes the not-trusted indicator and does not necessarily equal security best practice; full rollout takes 1–3 days for feature visibility.

[Source](https://workspaceupdates.googleblog.com/2017/09/hosted-smime-now-supports-root-certificate-authorities.html)
