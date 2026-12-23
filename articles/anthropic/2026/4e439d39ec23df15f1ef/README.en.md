# Tune code review with /eval-builder

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-14

The blog introduces the /eval-builder command, run from a repository root, to test how well /code-review performs on your own code. It builds a test set from past pull requests that introduced bugs you later fixed, runs /code-review on the code state at merge time, and reports which bugs would be caught. For missed bugs, you can add review rules in REVIEW.md and rerun the eval to verify improvements.

## Practical use

Helps teams validate code review against their own historical bugs and iteratively improve review accuracy by adding REVIEW.md rules.

## Evidence and limitations

/eval-builder is in beta, restricted to eligible Claude subscriptions; building test sets and running evals count toward usage.

[Source](https://claude.com/changelog/eval-builder-for-code-review-beta)
