---
article_id: cbbaf548e4bd040f860c
source_content_hash: 4263e0b75f193614309f9ba983136c9587ab4fc73ce9851e6487059798a71ba6
source_summary_hash: 25a0948048a2a1ecb429346cfd2fb302b5e7c163746a189a80f6d5c601da138a
generated_at: '2026-12-19T06:29:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: You can now save a login so Claude can sign in for you next time.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:39+00:00'
  input_hash: 4983965e567da1934ca816f3c6d7779980849b0ddc2b29d49cd65d3b5cc05559
---

# Saved Logins for Claude Browser Tasks

The changelog says users can select Save for next time while signing in during a browser task. The browser subsequently enters the password, and password fields remain hidden from Claude. Saved passwords are locked with a passkey by default and each sign-in requires approval. Always allow permits sign-in without asking in most cases, but Anthropic holds the encryption key and can open the password. At launch, the beta was rolling out gradually on US Pro, Max, and Ultra plans for the cloud browser beta on web, Mac, and iOS, in Claude and Claude Duet.

## Practical use

It explains how repeated sign-ins can be automated and clarifies the difference in key control and approval requirements between the default and Always allow modes.

## Evidence and limitations

Some logins cannot be saved, including many banks and single sign-on providers. Initial availability was limited to specified US plans and a gradual rollout; the post does not provide a complete list of supported sites.

[Source](https://claude.com/changelog/saved-logins-for-browser-tasks)
