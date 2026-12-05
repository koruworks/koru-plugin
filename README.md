# Koru plugin

Your [Koru](https://www.koru.do) notes, documents and tasks in ChatGPT, Codex,
Claude, Antigravity and other AI assistants. The plugin connects to Koru's
hosted MCP server at `https://mcp.koru.do/mcp` and adds a few skills that
teach the assistant how to use it well.

Nothing in this repository runs on your machine. The assistant calls Koru's
server, and you sign in with your Koru account (OAuth) when you connect. Koru
only reaches the workspaces your account can open, and you can connect it
read-only.

## What it can do

- Find notes and documents by topic, and summarise them.
- Show a document inside the conversation.
- List open tasks and their due dates.
- Save a conversation, plan or list as a new Koru page.
- Edit existing pages: add to them, tick off tasks, fix a line.

## Install

| Where | How |
| --- | --- |
| ChatGPT | Find **Koru** in the plugin directory once it is published. A workspace admin can also import this repository under Admin console, Plugins, Add, Import marketplace. |
| Codex | `codex plugin marketplace add koruworks/koru-plugin`, then `codex plugin add koru@koru`. |
| Claude Code | `/plugin marketplace add koruworks/koru-plugin`, then `/plugin install koru@koru`. |
| Antigravity | `agy plugin install https://github.com/koruworks/koru-plugin`, then sign in under `/plugin`, Installed, koru. |
| Claude.ai, ChatGPT developer mode, any MCP client | Add a custom connector with the URL `https://mcp.koru.do/mcp`. |
| Rakazo | Integrations, +, From GitHub: `https://github.com/koruworks/koru-plugin`. |

## Layout

```
plugin.json                        identity, plus OpenAI's listing and review details (Agent Plugins format, agent-plugins.org 1.0.0)
mcp.json                           the hosted MCP server
mcp_config.json                    the same server for Antigravity
.antigravity-plugin/plugin.json    Antigravity's own manifest: display name, logo and suggested prompts
skills/                            koru-get-started, koru-capture, koru-find-and-update
assets/                            logo and composer icon
.agents/plugins/marketplace.json   marketplace for Codex and ChatGPT workspace import
.claude-plugin/marketplace.json    marketplace for Claude Code (declares the server itself)
scripts/package.py                 builds dist/koru-<version>.zip for the OpenAI portal
```

`mcp.json` declares no authentication settings on purpose: clients discover
Koru's OAuth server from the MCP endpoint (protected resource metadata), and
Koru supports both dynamic client registration and client ID metadata
documents.

**Antigravity reads its own two files.** `.antigravity-plugin/plugin.json`
takes precedence over `plugin.json`, because the Agent Plugins schema allows
no `logo` or `suggestedPrompts`, and with a native manifest Antigravity
takes servers from `mcp_config.json`, not `mcp.json`. Change each pair
together. `agy plugin validate .` passes; `--strict` fails only on its two
warnings that `plugin.json` and `mcp.json` are ignored, which is the point.
`mcp_config.json` has no `type`: Antigravity takes the transport from
`url`.

## Releasing

1. Change the plugin, raise `version` in `plugin.json`,
   `.antigravity-plugin/plugin.json` and `.claude-plugin/marketplace.json`.
2. `python scripts/package.py` and upload `dist/koru-<version>.zip` as a new
   version in the OpenAI plugin portal.
3. Tool changes on the server need no new ZIP: OpenAI rescans the server.

## License

MPL-2.0, like Koru.
