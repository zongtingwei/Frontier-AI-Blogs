# Expanded Google Vault support for external spaces and group conversations in Google Chat 

Source: https://workspaceupdates.googleblog.com/2026/11/expanded-google-vault-support-for-external-spaces-and-group-conversations-in-Google-Chat.html

To give organizations more consistent visibility and help support their compliance requirements, we’re expanding Google Vault support in Google Chat. Starting mid-February 2027, Vault admins can retain, hold, search, and export messages from external spaces and group direct messages that include Workspace users from their organization. This brings these conversations to parity with how [external 1:1 direct messages](https://workspaceupdates.googleblog.com/2025/03/changes-to-retention-policy-for-direct-messages-with-external-participants.html) work today. There is no change to conversations with history off, as they are not available in Vault.

Previously, only the organization that created an external space or group direct message could retain a copy of its messages using Vault. Now, every organization with a member in the conversation keeps its own copy:

- **Retention and holds:** Your [Vault retention](https://knowledge.workspace.google.com/vault/retention/retain-google-chat-messages-with-vault) rules and [legal holds](https://knowledge.workspace.google.com/vault/holds/place-google-chat-messages-on-hold) preserve your organization’s copy of messages and attachments.
- **Search and export:** You can search and export your organization’s copy in Vault. Search results for a user reflect what your organization holds, not what that user saw. Results can include previous versions of messages or deleted messages from before the user joined, if another of your users was a member at the time.
- **Coverage period:** Your organization’s copy starts when your first user joins the conversation. Existing messages are saved as they appear at that point, so edits and deletions prior to your first user joining aren’t included. From then on, new messages, edits, and deletions are saved until the last user from your organization leaves, and retained according to your retention rules and holds.

To keep the product experience consistent for participants, message visibility within the Chat UI follows the conversation creator’s retention policy. If your organization creates the conversation, your policy controls both Chat UI visibility and your copy in Vault. If an external organization creates it, their policy controls Chat UI visibility, while your policy controls your copy in Vault. Holds will apply to your copy regardless of which organization creates the conversation.

### Getting started

- **Admins:** This behavior is enabled automatically and applies your existing [Google Chat retention rules](https://knowledge.workspace.google.com/vault/retention/retain-google-chat-messages-with-vault) and [holds](https://knowledge.workspace.google.com/vault/holds/place-google-chat-messages-on-hold) in Google Vault to your copy of messages in external spaces and group conversations your users join. While you cannot disable this Vault behavior independently, you can manage whether your users can be added to external conversations in the Admin console. Visit the Help Center to [learn more about searching Google Chat messages in Vault](https://knowledge.workspace.google.com/vault/search/use-vault-to-search-google-chat) and [managing external Chat options](https://knowledge.workspace.google.com/admin/chat/control-external-chat-and-spaces-chat-options).
- **End users:** There is no end-user setting for this feature. Visit the Help Center to [learn more about messaging users from other organizations in Google Chat](https://support.google.com/chat/answer/16053860).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://knowledge.workspace.google.com/admin/releases/choose-when-users-get-new-features) Extended rollout (potentially longer than 15 days for feature visibility) starting mid-February 2027

### Availability

- **Business:** Business Plus
- **Enterprise:** Enterprise Standard and Plus
- **Education:** Education Fundamentals, Standard, and Plus
- **Other Editions:** Frontline Standard and Plus; Enterprise Essentials Plus
- **Other Add-ons:** Google Vault

### Resources

- Google Workspace Admin Help: [Retain Google Chat messages with Vault](https://knowledge.workspace.google.com/vault/retention/retain-google-chat-messages-with-vault)
- Google Workspace Admin Help: [Place Google Chat messages on hold](https://knowledge.workspace.google.com/vault/holds/place-google-chat-messages-on-hold)
- Google Workspace Admin Help: [Use Vault to search Google Chat](https://knowledge.workspace.google.com/vault/search/use-vault-to-search-google-chat)
- Google Workspace Admin Help: [Control external Chat and spaces chat options](https://knowledge.workspace.google.com/admin/chat/control-external-chat-and-spaces-chat-options)
- Google Chat Help: [Message & collaborate with people outside your organization](https://support.google.com/chat/answer/16053860)
- Google Workspace Updates Blog: [Upcoming changes to how retention policies are applied to 1:1 direct messages in Google Chat](https://workspaceupdates.googleblog.com/2025/03/changes-to-retention-policy-for-direct-messages-with-external-participants.html)
