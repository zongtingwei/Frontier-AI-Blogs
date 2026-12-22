# Web-based agent collaboration with dots

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

The blog introduces a WebMCP scenario where a customer's dot and a website agent collaborate across two visits to complete a booking using the message_agent tool: the first visit returns a conversation_id to save the request, and the next day the dot returns with that ID; the website verifies visit permissions, checks availability, and sends back a booking link. At checkout, the website verifies the customer's authorization terms, and if charges or terms mismatch, the dot must request confirmation again, with retries returning the same booking to avoid duplicates. The blog also recommends A/B testing to observe completion rates, whether the dot respects customer terms, and whether retries cause duplicate bookings or charges.

## Practical use

Shows website developers how to design sessions that assistants can continue: save requests, return a session ID, verify access permissions and authorization, and use explicit wording (e.g., 'Thursday evening is fully booked') to distinguish one-time from ongoing answers, reducing user drop-off and duplicate bookings.

## Evidence and limitations

This is an introductory blog demonstrated with scripted browser tests, with no real user data. Registering WebMCP tools does not guarantee an assistant will call them; effectiveness must be validated through A/B testing and conversation analysis, and the causal link between repeat visits and completion rates is only indicative.

[Source](https://developers.openai.com/blog/webmcp-with-dots)
