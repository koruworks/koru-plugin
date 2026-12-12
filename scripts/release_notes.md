Your Koru notes and documents in Claude, ChatGPT, Grok, Codex and other AI assistants. The plugin connects the assistant to Koru's hosted MCP server at `https://mcp.koru.do/mcp` and adds three skills that teach it to find, read, capture and edit your pages.

## Download

**`koru-{version}.zip`** below is the packaged plugin: its manifest, the server address, the skills and the logos. Use it wherever an assistant asks you to upload or import a plugin file.

Most assistants install straight from this repository instead, with no download:

| Where | How |
| --- | --- |
| Claude Code | `/plugin install koru --marketplace koruworks/koru-plugin` |
| Codex | `codex plugin marketplace add koruworks/koru-plugin`, then `codex plugin add koru@koru` |
| Grok Build | `grok plugin install koruworks/koru-plugin`, then `grok mcp login koru` |
| Antigravity | `agy plugin install https://github.com/koruworks/koru-plugin` |
| Claude.ai, ChatGPT developer mode, any MCP client | Add a custom connector with the URL `https://mcp.koru.do/mcp` |

## What you need

- A Koru account with Koru Cloud.
- Workspaces that sync with Koru Cloud. The assistant reaches only the Cloud workspaces you approve when you sign in, and you choose Read or Read & edit.

Nothing in this plugin runs on your machine. See the [README](https://github.com/koruworks/koru-plugin#readme) for the network addresses it uses and how to revoke a connection.
