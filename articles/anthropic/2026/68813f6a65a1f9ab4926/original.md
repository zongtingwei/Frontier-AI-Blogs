# Console API keys can now only view and test telemetry destinations

Source: https://claude.com/changelog/api-keys-view-telemetry-destinations

API keys, including Admin API keys, can view and test telemetry destinations but can’t change them. To add, change or delete one, use OpenTelemetry settings in the Console, run ant auth login --admin --profile otel-setup as an admin, or use a service account’s org:admin token.
