# Claude Enterprise Analytics API changes session counting

Source: https://claude.com/changelog/analytics-api-session-counting

The [Claude Enterprise Analytics API](https://platform.claude.com/docs/en/manage-claude/analytics-api) now counts a chat as a session in [Chat and Cowork unified](https://platform.claude.com/docs/en/manage-claude/analytics-api#how-metrics-are-defined) from the first time each UTC day that Claude successfully runs a Bash command or creates or edits a file in that chat, until that day ends.

Under the old rule, a chat counted as a session after it moved into a Cowork cloud sandbox where Claude runs code, including on later days.

The change reaches chats gradually, and existing chats can switch later than new ones, with each chat keeping the old rule until it switches. Earlier activity isn't recounted, and the API doesn't say which rule counted a chat.

Session and message counts can rise or fall, the chat count in user activity can rise, and other counts can change. The API can also leave out some spend for skills Anthropic didn't make, so some skill spend figures it reports can be lower. Check the [release note](https://platform.claude.com/docs/en/release-notes/overview#analytics-api-chat-session-counting) for each field that changes.
