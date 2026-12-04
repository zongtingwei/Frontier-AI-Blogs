# Your agent can now read and act in a browser your app hosts

Source: https://claude.com/changelog/browser-use-tool

If your agent only needs the web, `browser_toolset_20260801` now lets it read a page directly instead of working from pictures of a whole desktop.

This client toolset works inside the viewport of a browser your application hosts, reading the accessibility tree, elements, forms, and tabs, and adding element references, form input, tab management, download reporting, and opt-in file upload on top of screenshot-and-click control.

Anthropic doesn't run the browser actions, so the browser stays in your environment.
