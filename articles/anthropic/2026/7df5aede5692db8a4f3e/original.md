# Files API, Skills API, and Enterprise user management are now out of beta

Source: https://claude.com/changelog/files-and-skills-apis-out-of-beta

The Files API, the Skills API, and Enterprise user management are now out of beta, so you can build on all three as stable APIs.

Requests to `/v1/files` and `/v1/skills` no longer need beta headers, though requests that still send them keep working. The Admin API's group and custom role endpoints no longer need the `ce-user-management` header.

Files also gain page-based pagination and an optional expiration, after which the file's content can't be retrieved through the API.
