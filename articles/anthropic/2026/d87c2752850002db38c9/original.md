# Block files and email by sensitivity label, now generally available

Source: https://claude.com/changelog/sensitivity-label-blocking-generally-available

Sensitivity label blocking is now generally available on the Enterprise plan. Your organization picks the Microsoft Purview sensitivity labels to block, and Claude won't read files and email with those labels in the Microsoft 365 connector, or in Claude for Word, Excel, PowerPoint, and Outlook when members sign in with an account in your Claude organization.

Label blocking is a best-effort filter that depends on the labels Microsoft reports. Not all files or surfaces are covered, so this setting shouldn't replace your organization's own access controls.

It's off by default. An Owner turns it on under [**Organization settings > Data and privacy > Blocked sensitivity labels**](https://claude.ai/admin-settings/sensitivity-labels), and it applies to everyone who uses the connector with an account from your Microsoft tenant, including people outside your Claude organization. It isn't available to some organizations, including those that have enabled HIPAA. The [Help Center article](https://support.claude.com/en/articles/18549037-block-files-and-email-from-claude-by-sensitivity-label) covers setup, what isn't checked, and who can't use it.
