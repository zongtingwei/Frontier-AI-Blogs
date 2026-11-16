---
article_id: da44c3e6708d539882ce
source_content_hash: b1a837a8f25c0284858d4b9688195beff4fdaeca0263b1663bf539fe96526121
source_summary_hash: 50624b61e32f7068cd7d8625446ae9b804baebafc66aea0ed2b5d2fcee5fef0f
generated_at: '2026-11-16T12:59:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Gmail now supports ‘Custom From’ and outbound relay connections via
  unsecured port 25
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:59:22+00:00'
  input_hash: 097f727a3c4683e6f93c870b524d2cf7048c759b7c6edf59fc07e303c8914c1c
---

# Send Custom From Messages via Unsecured Connections

At that time, Gmail supported Custom From and outbound relay connections through unsecured port 25. Devices and servers without SSL/TLS support could use this method to connect to Gmail servers by selecting port 25 when configuring a new custom-address mail connection.

## Practical use

Useful for connecting legacy devices or servers that do not support SSL/TLS and configuring Gmail custom sender connections.

## Evidence and limitations

The method used unsecured port 25, and the post did not describe security implications, authentication details, or delivery outcomes. It was a historical feature for the Rapid Release track and listed Google Apps editions.

[Source](https://workspaceupdates.googleblog.com/2011/04/send-custom-from-messages-via-unsecured.html)
