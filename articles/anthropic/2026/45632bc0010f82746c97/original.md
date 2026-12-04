# Customer-managed encryption keys are now available on the Claude Platform

Source: https://claude.com/changelog/customer-managed-keys-claude-platform

Organizations on the Claude Platform can now encrypt certain data at rest with a key they own in their cloud key management service (KMS), either AWS KMS or Google Cloud KMS.

You rotate and revoke the key in your KMS, and your KMS can log key operations. The CMEK docs explain what revoking a key covers.

CMEK covers the Claude API and the Claude Console. Ask your Anthropic account team for access, then an admin attaches a key to each workspace in the Claude Console or with the Admin API. Workspaces without a key aren't affected.
