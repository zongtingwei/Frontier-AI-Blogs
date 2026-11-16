# Google Meet eCDN updates custom rule matching and network visibility

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-30

The blog described a change to Meet eCDN custom rules that selects the first match from top to bottom, removing blocking-rule priority for overlapping IP ranges and recommending that smaller ranges precede larger ranges containing them. Clients would match all private IP addresses on device interfaces and use the first rule matching any address, instead of selecting a single address and prioritizing IPv4. The Random policy was renamed Testing, and viewers using it would also appear in the Meet Quality Tool eCDN table.

## Practical use

Helps administrators review rule ordering for overlapping networks, check matching behavior for devices with multiple addresses, and inspect viewers using the testing policy in the quality tool.

## Evidence and limitations

The priority change affects only overlapping IP ranges, and the multiple-address change affects only devices configured with multiple private IP addresses. Testing is primarily for tests and is not designed to deliver full production performance. Gradual rollouts were scheduled to begin on October 6 and October 28, 2025, for Rapid Release and Scheduled Release domains respectively, each taking up to 15 days.

[Source](https://workspaceupdates.googleblog.com/2025/09/blog-post.html)
