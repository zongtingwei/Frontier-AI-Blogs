---
article_id: 80d88fd69c14083cdc14
source_content_hash: 1c4789f2ed8beff555c9e0c0ce67c2767ac21ff555ed083b8196cdaa85bf815c
source_summary_hash: b7669b611228225a53fcbc0c62665b436e637cac26cec1a189aa17c7feee7cb5
generated_at: '2026-12-22T05:58:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The next day, the customer’s dot passes back the conversation ID your
  agent returned on the first visit.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:47+00:00'
  input_hash: a49bedae36f11a986eccc1d8668a750b6b1f0e57958e884c67ab8f17c39b5ff8
---

# Web-based agent collaboration with dots

The blog introduces a WebMCP scenario where a customer's dot and a website agent collaborate across two visits to complete a booking using the message_agent tool: the first visit returns a conversation_id to save the request, and the next day the dot returns with that ID; the website verifies visit permissions, checks availability, and sends back a booking link. At checkout, the website verifies the customer's authorization terms, and if charges or terms mismatch, the dot must request confirmation again, with retries returning the same booking to avoid duplicates. The blog also recommends A/B testing to observe completion rates, whether the dot respects customer terms, and whether retries cause duplicate bookings or charges.

## Practical use

Shows website developers how to design sessions that assistants can continue: save requests, return a session ID, verify access permissions and authorization, and use explicit wording (e.g., 'Thursday evening is fully booked') to distinguish one-time from ongoing answers, reducing user drop-off and duplicate bookings.

## Evidence and limitations

This is an introductory blog demonstrated with scripted browser tests, with no real user data. Registering WebMCP tools does not guarantee an assistant will call them; effectiveness must be validated through A/B testing and conversation analysis, and the causal link between repeat visits and completion rates is only indicative.

[Source](https://developers.openai.com/blog/webmcp-with-dots)
