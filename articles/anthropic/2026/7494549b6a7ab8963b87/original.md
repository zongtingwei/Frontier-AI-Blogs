# Change instructions mid-conversation and keep your cache

Source: https://claude.com/changelog/mid-conversation-system-messages

Instructions sometimes change partway through a long session. You can send a `role: "system"` message inside the `messages` array, after a user turn, and keep your prompt cache hits, so an agent gets new instructions without paying to reprocess the conversation.

Placement rules apply. It's on Claude Opus 4.8, on the Claude API, Claude in Amazon Bedrock, and Google Cloud.
