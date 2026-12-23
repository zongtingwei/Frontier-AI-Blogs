# Tune code review with /eval-builder

Source: https://claude.com/changelog/eval-builder-for-code-review-beta

You can now run [/eval-builder](https://code.claude.com/docs/en/eval-builder) to check how [/code-review](https://code.claude.com/docs/en/code-review-local) does on your own code, for example after a bug slips through review.

To start, run `/eval-builder` at your repository root. /eval-builder helps you build a test set from old pull requests that introduced bugs you later fixed, then runs /code-review on each pull request as it was at merge time and reports which bugs /code-review would have caught.

You can then add a rule to [`REVIEW.md`](https://code.claude.com/docs/en/code-review-customize#use-review-md-for-review-only-rules) for the bugs /code-review missed and rerun the eval to see whether the rule helped.

/eval-builder is in beta for eligible Claude subscriptions. Building a test set and running evals count toward your usage.
