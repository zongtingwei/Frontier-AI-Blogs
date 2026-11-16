---
article_id: 7bbc85462250ddec7c8c
source_content_hash: 83ca6e7ab2291f9a2959e77ecb45d676eb550a216410bba33c8f68684035d29a
source_summary_hash: 78a560e2e470077ec14bf56d7af57aa4b2a985ec308825230a927c52e24a72c0
generated_at: '2026-11-16T13:13:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re launching a beta program that enables G Suite admins to dynamically
  control access
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:06+00:00'
  input_hash: b5d8b641bf1af4e622a1e060ca8f45a0d11aa00c7a6ab2c29793626989958c9e
---

# Context-Aware Access beta dynamically controls G Suite access

The blog introduced a Context-Aware Access beta that let administrators control access to G Suite apps according to user identity and request context, including IP address and device security signals. Policies could use device encryption, passwords, minimum operating-system versions, and company ownership, and could be applied by organizational unit or across a domain. The beta covered Gmail, Calendar, Drive, Docs, Sheets, Slides, Forms, Sites, and Keep; administrator activity was logged in Admin view audit logs.

## Practical use

Useful as a reference for designing access policies that distinguish users by device security, network location, and organizational unit.

## Evidence and limitations

This was an opt-in beta available only to Enterprise, Enterprise for Education, and Cloud Identity Premium. The source says administrator activity was logged in Admin view audit logs; it does not specifically claim that policy activity itself was logged.

[Source](https://workspaceupdates.googleblog.com/2019/04/context-aware-access-control-beta.html)
