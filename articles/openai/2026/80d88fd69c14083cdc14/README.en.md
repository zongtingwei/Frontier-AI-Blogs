# Web-based agent collaboration with dots

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

This post walks through a WebMCP-based example where a website's agent collaborates with a customer's dot across two visits to complete a booking. The dot records the customer's conditions (after 5pm Thursday and no fees), and on the first visit, when no slots are available, it saves the request and a conversation ID; on the next day it uses that ID to restore context and re-query live availability, completing the booking when an open slot matches the conditions, with any fee requiring renewed customer approval. The post shows how to register the `message_agent` tool and notes that the robots.txt should allow crawling of the business-hours page.

## Practical use

Shows website developers how to design agents that save initial requests, verify dot access permissions, avoid duplicate bookings and double charges, and use A/B testing and conversation logs to assess quality of success beyond completion rate.

## Evidence and limitations

The content is based on a scripted browser demo in the blog (with conversation ID c42 in the demo); WebMCP is a proposed browser API. Registering a tool does not guarantee the assistant will call it, and the metric analysis in the post is the author's suggestion, not measured results.

[Source](https://developers.openai.com/blog/webmcp-with-dots)
