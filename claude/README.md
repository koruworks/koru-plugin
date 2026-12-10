# Koru

Your [Koru](https://www.koru.do) notes and documents in Claude. Find pages by
topic and summarise them, save a conversation or plan as a new Koru page, and
edit pages you already have.

The plugin connects Claude to Koru's hosted MCP server and adds three skills
that teach Claude how to use it well: get started, capture, and find and
update. Nothing in it runs on your computer. It has no hooks, commands,
agents or scripts.

## What you need

- **A Koru account with Koru Cloud.** Connecting an assistant needs Koru Cloud
  on your account.
- **Workspaces that sync with Koru Cloud.** Claude reaches only the Koru Cloud
  workspaces you approve when you sign in. Workspaces that stay on your
  devices are never reachable through this plugin.
- **Read or Read & edit.** You choose when you sign in. A read-only connection
  is never offered an editing tool.

## Install and sign in

In Claude Code:

```
/plugin install koru --marketplace koruworks/koru-plugin
```

Then connect the **koru** server and sign in with your Koru
account in the browser. You choose the workspaces and the access there.

## What it sends and where

| Address | Why |
| --- | --- |
| https://mcp.koru.do/mcp | The MCP server: every tool call. |
| https://mcp.koru.do/.well-known/oauth-protected-resource/mcp | Tells Claude which sign-in server to use. |
| https://mcp.koru.do/v1/image-uploads/… | Only when Claude adds an image to a page: the image is uploaded here. |
| https://us.api.koru.do/.well-known/oauth-authorization-server | Sign-in server metadata. |
| https://us.api.koru.do/oauth/… | OAuth sign-in, token refresh and sign-out. |
| https://www.koru.do/en/account/connections/authorize | The page in your browser where you sign in and choose workspaces and access. |

**Credentials:** an OAuth access token issued to Claude when you sign in, kept
by Claude. The plugin reads and stores no API key, password or environment
variable. You can revoke the connection at any time from your Koru account's
connections page.

## More

- Documentation: <https://www.koru.do/en/developers/mcp>
- Support: <https://www.koru.do/en/contact>
- Privacy policy: <https://www.koru.do/en/privacy>
- Terms: <https://www.koru.do/en/terms>
- Other assistants (ChatGPT, Codex, Grok Build, Cursor, Antigravity):
  <https://github.com/koruworks/koru-plugin>

Licensed under MPL-2.0.
