# Customer-managed encryption keys for Claude Enterprise

Source: https://claude.com/changelog/customer-managed-keys-claude-enterprise

Eligible Claude Enterprise organizations can now encrypt certain new Claude data at rest, such as chats, projects, and files, with a key in their own cloud account, instead of a key Anthropic manages. You can revoke the key, and the CMEK docs explain what that covers.

Customer-managed encryption keys (CMEK) are generally available on claude.ai and in Claude Code in the terminal. Ask your Anthropic account team for access. Once Anthropic enables CMEK, your Owner or Primary Owner connects a key. Only content stored after that is encrypted with the key.
