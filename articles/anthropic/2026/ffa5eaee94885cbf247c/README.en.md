# Python and TypeScript SDKs Run Tool Loops for Browser and Computer Use

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-07

The blog introduces beta classes in the Python and TypeScript SDKs for the browser use tool and the computer use tool, respectively. Developers subclass the relevant class and add one method for each tool that drives their own browser or desktop automation; the SDK runs the tool loop, applies the browser URL and file policies they set, and calls their approval callback.

## Practical use

This reduces repetitive tool-loop orchestration code and lets developers focus on environment-specific automation methods and approval integration.

## Evidence and limitations

The classes were in beta and applied only to projects built on these two tools. Developers still had to implement the browser or desktop automation methods themselves, and the blog provides no performance or compatibility evaluation.

[Source](https://claude.com/changelog/sdk-browser-computer-use-classes)
