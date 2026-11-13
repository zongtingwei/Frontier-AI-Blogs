---
article_id: 9760a485466b9acd2e0e
source_content_hash: 0f9881cc1983b06534ff125c220a78ea6bfc856288ae94b8abaa7e9d6169c7da
source_summary_hash: 87687d5e5b2cf5a76e0a59b8b796ca0651a7dcba15ea19941e8b93624b71c865
generated_at: '2026-11-13T10:56:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Your agents reach MCP servers inside your private network without exposing
  them to the public internet.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: 2840044865ad539a7bc8eeddcbad2f384b1d8789f59eb32554040f44cd1c1dc8
---

# Code w/ Claude London 2026: Rethinking how we build

The article recaps the Code w/ Claude London event, covering coding agent practices, thinking budget optimization, and customer presentations, and announces two Managed Agents updates. At that time, self-hosted sandboxes were in public beta, allowing tool execution to move to customer-controlled environments while agent orchestration remained hosted by Anthropic; MCP tunneling was in research preview, establishing outbound connections through a deployed gateway so agents can access private network services without public endpoints.

## Practical use

Helps enterprises assess how to use managed agents while retaining existing network policies and control over their runtime environments, and locates the conference recordings and technical materials.

## Evidence and limitations

The two capabilities were in public beta and research preview respectively; self-hosting tool execution does not mean agent orchestration runs locally, and the article provides no independent security testing or performance data.

[Source](https://claude.com/resources/articles/code-w-claude-london-2026-rethinking-how-we-build)
