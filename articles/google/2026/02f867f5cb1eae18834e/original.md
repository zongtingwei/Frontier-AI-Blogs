# Gemini API tooling updates: context circulation, tool combos and Maps grounding for Gemini 3

Source: https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tooling-updates

# Gemini API tooling updates: context circulation, tool combos and Maps grounding for Gemini 3

![Gemini API header with code snippet showing an example of a multi-tool combination flow with Grounding with Google Search.](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-API_blog_keyword_header_3.width-200.format-webp.webp) 

As agentic workflows scale, orchestration can become a bottleneck. Today, we’re simplifying this by allowing developers to [combine](https://ai.google.dev/gemini-api/docs/tool-combination) built-in tools (such as Google Search and Google Maps) with custom functions in a single request, [circulate context](https://ai.google.dev/gemini-api/docs/tool-combination#how-it-works) across tool calls and turns for more complex reasoning and extend [Grounding with Google Maps](https://ai.google.dev/gemini-api/docs/maps-grounding) to the Gemini 3 model family.

## New tooling capabilities in the API

### Combine built-in and custom tools in the same interaction

Previously, developers had to carefully orchestrate when to use built-in tools (like Google Search) versus when to rely on a custom function declaration. Now, you can [pass both built-in tools and your own custom tools](https://ai.google.dev/gemini-api/docs/tool-combination) in the same request. This allows Gemini to easily pivot between fetching public data via Google Search then calling your backend without separate orchestration steps, reducing end-to-end latency and simplifying agent architectures.

This has been a top request from developers since we introduced built-in tools and we are excited to see how you combine file search, Google Maps, Search, and custom functions together!

### Cross-tool context circulation for built-in tools

In multi-step workflows, models often need to use the output of one tool as the input for another. [Context circulation](https://ai.google.dev/gemini-api/docs/tool-combination#how-it-works) for built-in tools preserves every tool call and its response in the model's context, so follow-up steps can access and reason over that data. For example, Gemini can now use a built-in tool to get real-time weather data and circulate that context to a custom tool that books a venue.

### Tool response IDs

To improve debuggability and ensure precise mapping during asynchronous tool executions, we’ve introduced [unique call identifiers](https://ai.google.dev/gemini-api/docs/tool-combination#critical-fields) (\`id\`) for every tool call. These IDs allow developers to identify specific tool calls requested by the model with the exact client responses, which is especially critical when handling parallel function calling and cross-tool context.

Here’s a code snippet showing an example of a multi-tool combination flow with [Grounding with Google Search](https://ai.google.dev/gemini-api/docs/google-search).

```
from google import genai
client = genai.Client()
check_inventory = {
    "type": "function",
    "name": "check_inventory",
    "description": "Checks the internal inventory database for a specific product model.",
    "parameters": {
        "type": "object",
        "properties": {
            "product_name": {
                "type": "string",
                "description": "The name or model of the product to check",
            }
        },
        "required": ["product_name"],
    },
}
interaction = client.interactions.create(
    model="gemini-3-flash-preview",
    input=(
        "Search the web for the top 3 trending noise-canceling headphones today, "
        "and then check if we have those specific models in our internal inventory."
    ),
    tools=[
        {"type": "google_search"}, # Built-in tool
        check_inventory,           # Custom function
    ],
)
for output in interaction.outputs:
    if output.type == "function_call":
        print(f"Tool ID: {output.id}")
        print(f"Calling: {output.name} with args: {output.arguments}")
    elif output.type == "text":
        print(output.text)
```
## Expanded built-in tooling support

### Grounding with Google Maps for the Gemini 3 family

Location context is an important building block when building modern agents so today we’re launching support for [Grounding with Google Maps](https://ai.google.dev/gemini-api/docs/maps-grounding) for the Gemini 3 family of models. You can now enable Maps as a tool for your Gemini 3 model of choice to access rich, up-to-date spatial data, local business information, commute times, and place details to provide more accurate and location-aware responses.

```
from google import genai
client = genai.Client()
interaction = client.interactions.create(
    model="gemini-3-flash-preview",
    input=(
        "Find three highly-rated coffee shops open right now "
        "within walking distance of Alexanderplatz in Berlin."
    ),
    tools=[{"type": "google_maps"}],
)
```
While these features are also supported in the generateContent API, we recommend using the new [Interactions API](https://ai.google.dev/gemini-api/docs/interactions?ua=chat) for these workflows to take advantage of its server-side state management and unified reasoning traces.

Whether you're combining Grounding with Google Maps with your internal inventory APIs, or letting the model naturally circulate context between custom tools, you can turn complex agentic workflows into reality easily. [Start building](http://ai.google.dev/gemini-api) today.
