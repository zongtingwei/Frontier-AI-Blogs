# ChatGPT plugins

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-03-23

OpenAI described a plugins mechanism rolled out to a small ChatGPT user group at the time, letting the model access newer information, perform computations, and invoke third-party services on user request. Demonstrations included web browsing, a sandboxed Python code interpreter, and an open-source retrieval plugin developers could self-host, along with how developers describe tools via API docs and manifest files. The article also discusses risks such as prompt injection, privacy leakage, and unintended actions, and mitigations including read-only browsing, execution isolation, source display, and gradual rollout.

## Practical use

Serves as a historical case of early LLM tool-calling architecture, with references for tool description, retrieval integration, compute isolation, and user visibility design.

## Evidence and limitations

The original article explicitly notes the post is outdated and cannot indicate current product availability. Safety measures only reduce some risks, and external tools and citations do not guarantee correct output.

[Source](https://openai.com/index/chatgpt-plugins)
