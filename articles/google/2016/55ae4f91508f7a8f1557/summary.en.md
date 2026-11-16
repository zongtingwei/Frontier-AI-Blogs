---
article_id: 55ae4f91508f7a8f1557
source_content_hash: 6743b4dc1308e1003ac64a769bbfc0b0ceae7811a3984c70de6ac7338181f72c
source_summary_hash: f7171fa1aa1cf18e524110a986206fe50f6ba7640ea080e86fcbab8fcc23704b
generated_at: '2026-11-16T12:44:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google Apps customers can now digitally sign their messages with 2048-bit
  DKIM keys
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:02+00:00'
  input_hash: 718829016c3a2f901357a3acad1b2a384a286435d743dc6bf49172297fc299bf
---

# Google Apps adds 2048-bit DKIM keys to combat message spoofing

The blog announces that Google Apps customers can now digitally sign messages with 2048-bit DKIM keys and recommends making this the standard for all email sent from their domains. It notes DKIM has been available to admins since 2011, letting recipient servers verify messages truly come from the domain and haven't been altered, while reducing the chance of being caught in spam filters; as spoofers' tools have grown more powerful, 1024-bit keys are no longer as secure.

## Practical use

Admins can follow the post's recommendations: set up 2048-bit DKIM in the Admin console if not yet using DKIM, or check with their DNS provider for 2048-bit support before upgrading from 1024-bit keys, strengthening anti-spoofing protection for domain email.

## Evidence and limitations

This is a 2016 announcement; some domain registrars did not yet support 2048-bit DKIM keys at the time, and those domains could still sign with 1024-bit keys via a drop-down option.

[Source](https://workspaceupdates.googleblog.com/2016/05/getting-rid-of-spoofers-digitally-sign.html)
