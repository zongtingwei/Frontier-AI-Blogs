---
article_id: ba2189b5970a947fc8f1
source_content_hash: 4e6cd42ea09aab35937cd1603342c3ae3ee29db250277a6aaf72a1351b7ab831
source_summary_hash: a0a6d511056734429d1630886d614eb23339d4a40c91387e1747079d577df859
generated_at: '2026-11-16T12:54:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: consolidate the following existing settings into one location, making
  them easier to manage
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:05+00:00'
  input_hash: b124fc9922581653bce397afe6ff10950eb5f37778c7854a07ce36f297e15db4
---

# Simplified Email Routing Settings in the Google Apps Admin Console

The blog announced a new Routing section under Gmail > Advanced settings > General settings in the Admin console, consolidating existing settings including Sending routing, Receiving routing, Outbound gateway, Default routing, and Email routing into one location. The new Routing settings coexist with existing ones for the short term without affecting prior routing policies; admins creating new policies are encouraged to use the new settings, which support SMTP-relayed messages and messages sent to email groups—features unavailable in previous settings. Google stated it would migrate and consolidate more settings later.

## Practical use

Admins can use this to understand where email routing settings moved and choose the new Routing settings for SMTP relay and email group support.

## Evidence and limitations

Information comes from a 2015 official launch blog describing only the first step of settings consolidation at that time; details of later migration plans are not provided in the blog.

[Source](https://workspaceupdates.googleblog.com/2015/12/simplified-email-routing-settings-in.html)
