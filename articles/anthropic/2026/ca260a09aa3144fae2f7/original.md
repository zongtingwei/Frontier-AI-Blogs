# Claude Opus 4.5 is now deprecated

Source: https://claude.com/changelog/claude-opus-4-5-is-deprecated

Claude Opus 4.5 is now deprecated and retires on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), and Microsoft Foundry on January 22, 2027. [AWS lists](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) May 23, 2027 for Amazon Bedrock.

Claude Models on Google Cloud (Google managed) and Amazon Bedrock set their own schedules, so dates there can differ.

Once Opus 4.5 retires on a platform, requests to it there fail. Change Claude Opus 4.5 anywhere you've set it, and ask your administrator to change any model they set.

On the Claude API, change the model in your requests from `claude-opus-4-5-20251101` to `claude-opus-5-5`. Other platforms use their own model IDs. The [migration guide](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide) lists the other changes to test before retirement.
