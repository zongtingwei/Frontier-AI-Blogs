# New Workspace MCP and CLI updates and Workspace Studio approval controls

Source: https://workspaceupdates.googleblog.com/2026/12/new-workspace-mcp-and-cli-updates-and-workspace-studio-approval-controls.html

We’re expanding the Google Workspace Model Context Protocol (MCP) toolset and Workspace CLI commands across Google Tasks and Chat, and giving users new visibility and control in Workspace Studio over third-party AI agents using MCP and CLI.

### New Workspace MCP tools and CLI commands for Google Tasks and Google Chat

We’re expanding the actions third-party AI agents can take on a user's behalf via Workspace MCP and CLI (with existing user review and admin governance controls in place):

- **Google Tasks (3 new tools):**
- *create\_task\_list* — create a new task list
- *update\_task\_list* — rename a task list
- *move\_task* — move a task to another list or reorder it within a list
- Existing Tasks tools also add support for starring tasks, setting task order on creation, attaching Gmail emails, and viewing read-only source links.
- **Google Chat (5 new tools):**
- *add\_reaction* — add an emoji reaction to a message
- *create\_conversation* — create a space, DM, or group chat, optionally with members
- *add\_membership* — add a member to a space
- *remove\_membership* — remove a member or leave a space
- *update\_membership* — change a member's role
- **In the Workspace CLI**
- New Tasks and Chat commands: the actions above are available as commands, for example gwscli tasks create\_task\_list and gwscli chat add\_reaction.
- Read and write labels: gwscli commands lists each command and whether it reads or writes, so you can let reads run and review writes in your own agent setup. Workspace user review still applies.
- Install with npm: run npm install -g @googleworkspace/gwscli to install the Workspace CLI. Requires Node.js 22 or newer.

### View and revoke saved third-party AI agent permissions in Google Workspace Studio

End users can now inspect their third-party MCP approval history and revoke saved Always allow permissions directly in [Google Workspace Studio](http://studio.workspace.google.com):

- **View approval history:** In [Workspace Studio approvals](http://studio.workspace.google.com/approvals), see a read-only log of past third-party MCP tool approvals.
- **Revoke saved permissions:** Open **Permissions** in [Workspace Studio settings](https://studio.workspace.google.com/settings) to revoke saved **Always allow** permissions for external AI agents at any time. Google Workspace users can select the **Settings** icon to open **Permissions**. Users with personal Google Accounts who don't have access to Workspace Studio can find **Settings** in the left menu under **Approvals**.
- **Automatic expiration:** Saved **Always allow** permissions continue to expire automatically after 90 days.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhzUq6cefKBl8-y9OztJCBDkKbMXbP71Y2cI9ynCP1IaS7TfayjhMMAwGezomlXZ8BL2jiqd7VyH5Cq-18xMkZsZn2JQUGWgPSxNBcDGu7MOZlrpDwOaDEqqUzb5VpdCXOllcePOhy18skPBKA2aOcS8bH9lYeDX9KSeNKVzvAPZy-DifCxjIMN4ff8a-I/s1600/New%20Workspace%20MCP%20and%20CLI%20updates%20and%20Workspace%20Studio%20approval%20controls%20-%207115.png) | 
| *Review and revoke saved “Always allow” permissions for third-party AI agents in Workspace Studio settings.*   | 

**Good to know for admins:** If your organization has turned off or restricted Workspace Studio, or uses an edition without Workspace Studio, users cannot open Studio settings to view or revoke saved MCP permissions. Saved permissions still expire automatically after 90 days, and users can revoke overall app access in their Google account connections settings.

### Getting started

- **Developers:** Review [All Workspace MCP server tools](https://developers.google.com/workspace/guides/mcp-server-tools), [MCP form elicitation](https://developers.google.com/workspace/guides/mcp-elicitation) (including [admin policies](https://developers.google.com/workspace/guides/mcp-elicitation#admin-policies)), [Configure MCP servers](https://developers.google.com/workspace/guides/configure-mcp-servers), and the [Workspace CLI guide](https://developers.google.com/workspace/guides/workspace-cli).
- **End users:** Visit [Workspace Studio](http://studio.workspace.google.com) and open Approvals or Settings to review approval history or revoke saved third-party agent permissions.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now

### Availability

- Available to all Google Workspace customers and users with personal Google accounts

### Resources

- Google Workspace Admin Help: [Control which apps access Google Workspace data (AI agents)](https://knowledge.workspace.google.com/admin/apps/control-which-apps-access-google-workspace-data#ai-agents)
- Developer Documentation: [Handle user approvals with form elicitation](https://developers.google.com/workspace/guides/mcp-elicitation)
- Developer Documentation: [Configure the Google Workspace MCP servers](https://developers.google.com/workspace/guides/configure-mcp-servers)
- Developer Documentation: [Use the Google Workspace command-line interface (CLI)](https://developers.google.com/workspace/guides/workspace-cli)
