# Authenticate to the Claude API without static keys

Source: https://claude.com/changelog/workload-identity-federation

You can now authenticate workloads to the Claude API with short-lived OIDC tokens from the identity provider you already run, so there's no long-lived API key to store, rotate, or leak. AWS IAM, Google Cloud, GitHub Actions, Kubernetes, Microsoft Entra ID, Okta, and SPIFFE all work.

WIF covers all Claude API endpoints, including accessing endpoints through SDKs and Claude Code.

Set up issuers and federation rules in the [Claude Console](https://platform.claude.com/settings/workload-identity-federation), and the SDKs handle token exchange and refresh for you.
