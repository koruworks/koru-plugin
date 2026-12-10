# Koru

Your [Koru](https://www.koru.do) notes and documents in Claude. Find pages by
topic and summarise them, save a conversation or plan as a new Koru page, and
edit pages you already have.

The plugin connects Claude to Koru's hosted MCP server and adds three skills
that teach Claude how to use it well: get started, capture, and find and
update. Nothing in it runs on your computer: it is those three skills and
that one remote server.

## What you need

- **A Koru account with Koru Cloud.** Connecting an assistant needs Koru Cloud
  on your account.
- **Workspaces that sync with Koru Cloud.** Claude reaches only the Koru Cloud
  workspaces you approve when you sign in. Workspaces that stay on your
  devices are never reachable through this plugin.
- **Read or Read & edit.** You choose when you sign in. A read-only connection
  is never offered an editing tool.

## Connect

Add Koru to Claude, then connect the **koru** server and sign in with your
Koru account in the browser. You choose the workspaces and the access there.

## What it sends and where

| Address | Why |
| --- | --- |
| https://mcp.koru.do | Koru's MCP server: every tool call. When Claude adds an image to a page, the image is uploaded here. |
| https://us.api.koru.do | Koru's sign-in service: signing in, keeping you signed in, and signing out. |
| https://www.koru.do | The page in your browser where you sign in and choose workspaces and access. |

**What Claude keeps:** the connection you approved when you signed in, and
nothing else. The plugin asks for no other details and reads nothing from your
computer. You can end the connection at any time from the connections page of
your Koru account.

## More

- [Documentation](https://www.koru.do/developers/mcp)
- [Support](https://www.koru.do/contact)
- [Privacy policy](https://www.koru.do/privacy)
- [Terms](https://www.koru.do/terms)
- [Other assistants](https://github.com/koruworks/koru-plugin): ChatGPT, Codex,
  Grok Build, Cursor and Antigravity.

Licensed under MPL-2.0.
