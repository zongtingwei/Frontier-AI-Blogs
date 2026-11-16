# Introducing Managed Agents in the Gemini API

Source: https://blog.google/innovation-and-ai/technology/developers-tools/managed-agents-gemini-api

# Introducing Managed Agents in the Gemini API

Today, we're launching Managed Agents in the Gemini API. With a single call, you can now spin up an agent that reasons, uses tools and executes code in an isolated, ephemeral Linux environment. This experience is powered by the new Antigravity agent, built on [Gemini 3.5 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5/) and available via the [Interactions API](https://ai.google.dev/gemini-api/docs/interactions) and in [Google AI Studio](http://ai.dev/managed-agents).

Building a production-grade agent meant managing complex infrastructure, scaffolding and managing isolated sandboxes to serve your customers as you prepare to scale. With Gemini Managed Agents, we’re abstracting away the complexity, so you can focus on your product experience and agent behavior.

## Get access to Google's agent infrastructure

In December, we launched [Deep Research](https://ai.google.dev/gemini-api/docs/interactions/deep-research) as our first managed agent for complex research tasks. Now, we are opening up our agent harness and infrastructure so you can build your own custom managed agents.

A single API call to the [Antigravity agent](https://ai.google.dev/gemini-api/docs/antigravity-agent) provisions a remote Linux environment where the agent can:

- **Reason, plan and call tools** using the harness
- **Execute code and manage files** in an isolated Linux sandbox
- **Browse the web** to fetch and process live data

Each interaction creates or receives an environment, which you can use in follow-up calls to resume the session with all files and state intact.

```
from google import genai
client = genai.Client()
interaction = client.interactions.create(
    agent="antigravity-preview-05-2026",
    input="Plot the growth of solar energy generation globally and make some slides in HTML.",
    environment="remote", # Remote linux environment hosted by Google
)
print(interaction.output_text)
```
## Define your own agents

You can extend the Antigravity agent with your own instructions and skills. Instead of writing complex orchestration code, you can define everything in markdown files like AGENTS.md and SKILL.md and register them as a managed agent.

```
# Define your agent and register as managed agent
agent = client.agents.create(
    id="data-analyst",
    base_agent="antigravity-preview-05-2026",
    base_environment={
        "type": "remote",
        "sources": [
            {"type": "inline", "target": ".agents/AGENTS.md", "content": "You are a data analyst agent..."},
            {"type": "inline", "target": ".agents/slide-maker/SKILL.md", "content": "---name: slide-maker ...--- # Slide Maker ..."}
        ]
    }
)
# Call your agent using Interactions API
result = client.interactions.create(
    agent="data-analyst",
    input="Analyze the Q1 revenue data and create a slide deck",
)
print(result.output_text)
```
## What developers are building

We’ve been working closely with a small set of developers both internally and externally to test the product and give us feedback. Here’s some of what they have to say:

![Testimonial from Ramp](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/ManagedAgents_Ramp_testimonial.width-1200.format-webp.webp) 

![Testimonial quote from ResembleAI](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/ManagedAgents_ResembleAI.width-1200.format-webp.webp) 

![Testimonial quote from Klipy](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/ManagedAgents_Klipypng.width-1200.format-webp.webp) 

![Testimonial quote from Stitch](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/ManagedAgents_Stitch.width-1200.format-webp.webp) 

## Getting started

Managed Agents in the Gemini API is rolling out later today in preview in the Gemini API. You will also be able to get started instantly with our new custom templates in the [Google AI Studio Playground](http://ai.dev/managed-agents). Check out our [developer documentation](https://ai.google.dev/gemini-api/docs/agents) on how to build, including a new Gemini API agent skill designed to help coding agents scaffold and manage your custom agents.

For enterprises, we’ve also added support for managed agents in Gemini API on the [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents) in preview.
