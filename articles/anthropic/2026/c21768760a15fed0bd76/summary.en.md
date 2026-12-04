---
article_id: c21768760a15fed0bd76
source_content_hash: 20d9b1ef43564a62cb9c6acc54d8761ece17fb77e62ccbbc7d12b772cc0b0bbb
source_summary_hash: 3b1e50efc3b6623fecbaa27f63c0b1ca91dcc06dffa0656817b900251bf1eb52
generated_at: '2026-12-04T12:15:56+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: PR Steward works on failing checks, merge conflicts, and review feedback
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:57+00:00'
  input_hash: 219dd2a0e0ba5fc213506960ceedd156514ac29fdea258607f3fbc8f0f2c15c5
---

# Claude Ship Beta Introduces Pull Request Agents and Approval Policies

The blog announced Claude Ship for GitHub repositories on Team and Enterprise plans. It consisted of the already generally available Code Review and two public-beta agents: PR Steward and Claude Approvals. PR Steward worked on failing checks, merge conflicts, and review feedback and was designed not to approve or merge pull requests. Claude Approvals applied an approval policy written by the team as a repository file and was designed to approve only changes permitted by that policy. An administrator enabled Code Review and PR Steward per repository in organization settings. Claude Approvals started when a policy file was merged into the default branch, and an Owner could disable it. Observe mode reported what the policy would decide. Settings and GitHub branch rules determined what merged, and a change could merge without human review if the policy and rules allowed it. The new /ship command was also rolling out in Claude Code: after a change was finished, Claude opened the pull request, reviewed it, and addressed feedback and failing checks while the session remained open.

## Practical use

This gives teams a reference for designing repository approval policies, trialing decisions in observe mode, aligning branch rules, and using /ship for pull request creation and follow-up work.

## Evidence and limitations

Agent usage was billed by tokens through usage credits separately from included plan usage, including in observe mode. PR Steward had no independent spending limit until one was set. A policy could start billed reviews even where Code Review was disabled, and disabling usage credits did not stop an enabled agent. The agents were unavailable to organizations using zero data retention, the HIPAA configuration, or customer-managed encryption keys. Organizations with FERPA or Access Transparency settings could not start Claude Approvals. Monitoring for /ship was unavailable on native Windows, and its activity counted as regular Claude Code usage. The agents were in public beta, and their described approval constraints were design intentions rather than an independent evaluation.

[Source](https://claude.com/changelog/claude-ship-unblocks-pull-requests)
