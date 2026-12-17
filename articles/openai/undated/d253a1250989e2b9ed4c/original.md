# Long Lake ships specialized agents in a day with the Agents API

Source: https://openai.com/business/customer-stories/long-lake-agents-api

# Long Lake ships specialized agents in a day with the Agents API

How Long Lake pairs its managed agents platform with the Codex harness to accelerate building frontier agents across its companies.

![Long Lake wordmark over lake contour lines.](https://images.ctfassets.net/kftzwdyauwt9/6arobOklltKy3gXTbApKAY/f650b9a86a2b54c9d72386c747fbd867/long-lake-art-card.png?w=3840&q=90&fm=webp)

1 day

To build and ship a specialized agent

25%

Lower error rate for one agent after migrating to the Agents API

20%

Lower p95 latency for one agent after migrating to the Agents API

Frontier AI is advancing more rapidly than some businesses can adopt it, and [Long Lake(opens in a new window)](https://llmh.com/) aims to close that gap with a combination of capital to buy services businesses and proprietary AI engineering and platform technology.

Long Lake’s engineers teach AI real-world workflows and develop specialized agents to work alongside employees at the companies it owns: 40 services businesses to date, including American Express Global Business Travel, which it took private for $6.3 billion.

This work spans dozens of industries, from corporate travel and accounting to architectural design, and each industry has its own requirements, integrations, and domain knowledge. Rebuilding agent infrastructure for every company simply doesn’t scale.

To solve this, Long Lake built a managed agents solution inside Nexus, its core AI platform. It serves as a harness-agnostic control plane, with OpenAI’s [Agents API](https://openai.com/index/introducing-the-agents-api/) powering its [Codex](https://openai.com/codex/) harness. Now its engineers can take a specialized agent from idea to production in a day.

“With the Agents API, OpenAI manages and continuously improves the Codex harness while our embedded engineers stay focused on the hardest part: legacy integrations, messy domain workflows, and shipping agents that actually move the business.”

## Why Long Lake chose the Agents API

Long Lake saw that choosing an agent harness was becoming as important as choosing a model. Its engineers wanted to benefit from improvements to the harness without giving up control over where code runs or how agents take actions in each company’s systems.

The OpenAI Agents API lets them leverage improvements to the managed Codex harness while keeping execution and orchestration on Long Lake’s own infrastructure.

“Developer experience and flexibility were important to us. The Agents API exposes the right balance of managed infrastructure and developer controls alongside an open-source harness,” says Alix. “Being able to bring our own sandbox configurations and manage their lifecycles with webhooks allowed us to maintain even less infrastructure ourselves while still retaining sufficient amounts of control.”

## How engineers build and deploy specialized agents

With Nexus, defining a new specialized agent takes only tens of lines of configuration code. Engineers can choose the Codex harness via the Agents API or an alternative harness hosted on Nexus infrastructure. They then specify the models alongside their prompts, skills, and tools.

Every agent inherits the full production stack of streaming, webhooks, prewarmed sessions, isolated execution environments, durable tool execution, and end-to-end trace observability.

![Nexus Managed Agents connects an application to a managed Codex harness through OpenAI’s Agents API or to a self-hosted harness. The Agents API exchanges calls and results with Nexus Sandbox and Nexus MCP Gateway.](https://images.ctfassets.net/kftzwdyauwt9/6kldFVqD9A4jrl9H28HqGE/b1d0e8695fa87df563c7ad03afe08881/desktop-light.png?w=3840&q=90&fm=webp)

As a result, Long Lake’s engineers can take a specialized agent from idea to production in less than a day, putting it into operators’ hands so they spend their time solving hard domain workflows rather than rebuilding agent infrastructure.

## Faster deployment and better agent performance

Since shipping their managed agents platform with the Agents API, Long Lake’s engineering teams have set up multiple agents across its portfolio companies, automating workflows from invoice processing to architectural design. In one use case, Long Lake saw roughly a 25% decrease in error rates and a 20% decrease in p95 latency after migrating one agent to the Agents API architecture.

Now with faster iteration cycles, teams can deliver agents sooner, inspect real production behavior, and bring that feedback into the next release. That compounds directly into Long Lake’s model of permanent ownership: building technology alongside the people doing the work and continuously improving how its services businesses operate.

## OpenAI \<3 startups

## Keep reading

[View all](https://openai.com/news/)
