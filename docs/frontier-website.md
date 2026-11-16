# Frontier AI Blogs website

The archive now supports OpenAI, Anthropic, Google, Alibaba Qwen, Tencent Hunyuan and ByteDance Seed. Publisher definitions are in `src/archive/publishers.py`; official discovery sources are in `config/sources.yaml`.

Google has separate DeepMind, Gemini and Workspace inputs. Qwen and Hunyuan use the public content APIs their websites call. Seed parses the public page's embedded blog metadata. Content identifiers in Qwen's query string are retained; tracking parameters are discarded. Chinese publishers' timestamp dates use Asia/Shanghai.

`archive.site_export` produces reading data only when the source version, bilingual summaries, translation review and content classification are current. The website uses this data for search and charts. It does not render collection errors or credential details.

## Update order

1. `archive.daily sync --blogs-only` uses the existing writer lock and isolated checkout, publishes verified blog changes and exports a website catalog.
2. The website's `scripts/embeddings.mjs` incrementally computes multilingual vectors. Unchanged content reuses its cache.
3. Obtain the existing owner-private Site's service access through the native Sites `get_site` tool. Run the website's `scripts/upload.mjs` and pass the access token through hidden stdin. It writes the R2 snapshot and checks the returned revision and count. Do not store service credentials in the repository or scheduler prompt.
4. `archive.daily sync --reports-only` handles PDFs and report enrichment. Refresh the website snapshot again after successful report updates.

The existing 08:30 maintenance automation performs these steps. The two 09:00 OpenAI and Anthropic briefings retain their independent source verification and delivery.

## Analysis and search

Trend charts count unique catalog records by publication date, with equal adjacent comparison windows. Undated and future entries are excluded. Topic keywords are matched against titles and reviewed summaries; a post can mention several keywords. Comparisons describe the archived publishing sample, not model capability or company investment. Recent-first coverage for new publishers is shown in the interface.

Keyword and typo-tolerant search is immediately available. Browser-side multilingual MiniLM embeddings provide semantic ranking; the interface explicitly reports model loading and keyword-only fallback. No generation API key is exposed in the browser.

The Site stays owner-private. The update endpoint relies on Sites dispatch authentication; add explicit writer authorization before changing its audience.
