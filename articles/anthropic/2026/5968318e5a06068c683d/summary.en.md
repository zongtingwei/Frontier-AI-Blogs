---
article_id: 5968318e5a06068c683d
source_content_hash: 223f5731b445a0989a492d452626a5eb9343c175ec2da3d6e066d8e896b43e25
source_summary_hash: 852d9e464cad2bacebec8c84d4075ed67049193128a1732cafe02b4c2092d9cd
generated_at: '2026-12-04T12:15:42+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: requests with 500K to 1M tokens see median time to first token drop
  by about 35%
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:42+00:00'
  input_hash: d159afe67c5d44bc6af0afc4d1ce498a18d7a93d8f9bcc8c3840d5d1be5737df
---

# Message Threads Avoid Resending Full Conversations

The changelog introduced message threads: the first request sends the full conversation and starts a thread, while later requests send only new messages and the previous response ID. They were on by default for most Claude Code users, and Anthropic reported an approximately 35% reduction in median time to first token for Claude Code requests with 500K to 1M tokens. Custom requests required the thread parameter and the message-threads-2026-08-12 beta header, and the feature was in public beta on the listed API and cloud platforms.

## Practical use

Long-conversation applications can use this design to reduce repeated transmission, with clear guidance on the required parameter, response ID, and beta header.

## Evidence and limitations

The 35% figure is a median for a specific token range, not a guarantee for every request. A thread expired five minutes after its last request and was deleted within one hour of last use. The public beta covered the Claude API, Claude Platform on AWS, Anthropic-managed Claude Models on Google Cloud, and Claude in Microsoft Foundry.

[Source](https://claude.com/changelog/message-threads)
