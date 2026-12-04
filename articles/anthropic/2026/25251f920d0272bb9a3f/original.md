# Set an expiration date on API keys

Source: https://claude.com/changelog/api-key-expiration

You can now give an API key or an [Admin API key](https://platform.claude.com/settings/admin-keys) an end date, which limits the damage if it leaks.

When you create an API key in the [Claude Console](https://platform.claude.com/settings/keys), choose an expiration: a preset (3 hours, 1 day, 7 days, or 30 days), a custom duration, or **Never**.

If your organization has a maximum expiration policy, the Console limits presets and custom durations to the policy maximum, and **Never** is unavailable. Anthropic emails the key's creator as the expiration approaches. Keys with a lifetime shorter than 7 days expire without a warning email.

Keys you already have don't change. To check a key's expiration by API, read `expires_at` in the Admin API.
