---
article_id: 80d88fd69c14083cdc14
source_content_hash: 643590255fecf42cbd3ca2e149b010c0f1a68c7b267c3e9cddeabd2c0ba9fccf
source_summary_hash: e43d5acf9f4ade7b558dc271ae0de4004ba17ebaa35db42cca42253eabbbda8e
generated_at: '2026-12-23T01:40:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we give the dot a single tool, `message_agent`, that puts it in touch
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:48+00:00'
  input_hash: 941176cbafb1a9203ac8b740d3b1abaaf0c6798df1c7cc68dcca37a8ba0f0fec
---

# Web-based agent collaboration with dots

This post walks through a WebMCP-based example where a website's agent collaborates with a customer's dot across two visits to complete a booking. The dot records the customer's conditions (after 5pm Thursday and no fees), and on the first visit, when no slots are available, it saves the request and a conversation ID; on the next day it uses that ID to restore context and re-query live availability, completing the booking when an open slot matches the conditions, with any fee requiring renewed customer approval. The post shows how to register the `message_agent` tool and notes that the robots.txt should allow crawling of the business-hours page.

## Practical use

Shows website developers how to design agents that save initial requests, verify dot access permissions, avoid duplicate bookings and double charges, and use A/B testing and conversation logs to assess quality of success beyond completion rate.

## Evidence and limitations

The content is based on a scripted browser demo in the blog (with conversation ID c42 in the demo); WebMCP is a proposed browser API. Registering a tool does not guarantee the assistant will call it, and the metric analysis in the post is the author's suggestion, not measured results.

[Source](https://developers.openai.com/blog/webmcp-with-dots)
