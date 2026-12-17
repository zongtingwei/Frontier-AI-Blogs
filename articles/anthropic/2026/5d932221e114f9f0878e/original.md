# You can now send and save files with managed MCP servers

Source: https://claude.com/changelog/desktop-3p-mcp-file-transfers

In [Claude Desktop on third-party (3P)](https://claude.com/docs/third-party/claude-desktop/overview), you can now have Claude send a session's files to the `http` servers in `managedMcpServers` and save the files those servers send back, except in SSH and WSL sessions.

Sending files and saving files are each off by default, and `mcpFileUploadsEnabled` turns on sending while `mcpFileDownloadsEnabled` turns on saving. Each setting applies to every one of those servers at once, so turning on either setting is only for setups where admins trust each of those servers.

File transfers with managed MCP servers are available in [Claude Desktop version 19.28495.1](https://claude.com/docs/cowork/changelog#v19-28495-1) and later.
