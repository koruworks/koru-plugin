# Koru plugin

Your [Koru](https://www.koru.do) notes and documents in Grok Build, ChatGPT,
Codex, Claude Code, Antigravity and other AI assistants. The plugin connects
to Koru's hosted MCP server at `https://mcp.koru.do/mcp` and adds a few skills
that teach the assistant how to use it well.

Nothing in this repository runs on your machine. The assistant calls Koru's
server, and you sign in with your Koru account (OAuth) when you connect.

## What you need

- **A Koru account with Koru Cloud.** Connecting an assistant needs Koru Cloud
  on your account.
- **Workspaces that sync with Koru Cloud.** The assistant reaches only the
  Koru Cloud workspaces you approve when you sign in. Workspaces that stay on
  your devices are never reachable through this plugin.
- **Read or Read & edit.** You choose when you sign in. A read-only connection
  is never offered an editing tool.

Already use the Koru desktop app and want an assistant on the same computer to
reach every local workspace instead? That is Koru's built-in MCP server, set
up by hand from the Welcome page in Koru, not this plugin. See
<https://www.koru.do/developers/mcp>.

## What it can do

- Find notes and documents by topic, and summarise them.
- Show a document inside the conversation (in assistants that can show one).
- Save a conversation, plan or list as a new Koru page.
- Edit existing pages: add to them, reword a paragraph, fix a line.

## Install

| Where | How |
| --- | --- |
| Grok Build | `grok plugin install koruworks/koru-plugin`, then `grok mcp login koru` to sign in. |
| Claude Code | `/plugin install koru --marketplace koruworks/koru-plugin`. On versions before 2.1.275: `/plugin marketplace add koruworks/koru-plugin`, then `/plugin install koru@koru`. |
| Codex | `codex plugin marketplace add koruworks/koru-plugin`, then `codex plugin add koru@koru`. |
| ChatGPT | Find **Koru** in the plugin directory once it is published. A workspace admin can also import this repository under Admin console, Plugins, Add, Import marketplace. |
| Cursor | Find **Koru** in the Cursor Marketplace once it is published. |
| Antigravity | `agy plugin install https://github.com/koruworks/koru-plugin`, then sign in under `/plugin`, Installed, koru. |
| Claude.ai, ChatGPT developer mode, any MCP client | Add a custom connector with the URL `https://mcp.koru.do/mcp`. |
| Rakazo | Integrations, +, From GitHub: `https://github.com/koruworks/koru-plugin`. |

## Network addresses and credentials

The plugin ships one remote MCP server and three skills. It has no hooks,
commands, agents, LSP servers or scripts that run on your machine.

| Address | Why |
| --- | --- |
| `https://mcp.koru.do/mcp` | The MCP server: every tool call. |
| `https://mcp.koru.do/.well-known/oauth-protected-resource/mcp` | Tells the assistant which sign-in server to use. |
| `https://mcp.koru.do/v1/image-uploads/…` | Only when the assistant adds an image to a page: the image bytes are uploaded here. |
| `https://us.api.koru.do/.well-known/oauth-authorization-server` | Sign-in server metadata. |
| `https://us.api.koru.do/oauth/register`, `/oauth/authorize`, `/oauth/token`, `/oauth/revoke` | OAuth sign-in, token refresh and sign-out. |
| `https://www.koru.do/en/account/connections/authorize` | The page in your browser where you sign in and choose workspaces and access. |

**Credentials:** an OAuth access token issued to the assistant when you sign
in, kept by the assistant. No API key, password or environment variable is
read or stored by the plugin. Revoke a connection at any time from your Koru
account's connections page.

Privacy policy: <https://www.koru.do/privacy>. Terms:
<https://www.koru.do/terms>.

## Layout

```
plugin.json                        identity, plus OpenAI's listing and review details (Agent Plugins format, agent-plugins.org 1.0.0)
mcp.json                           the hosted MCP server, for Agent Plugins readers (Codex, ChatGPT)
.mcp.json                          the same server, for Grok Build
mcp_config.json                    the same server for Antigravity
.claude-plugin/marketplace.json    marketplace for Claude Code; its one plugin is the claude/ folder
claude/                            the plugin as Claude reads it: its manifest and README, plus copies made by scripts/sync_claude.py
.grok-plugin/plugin.json           Grok Build's manifest, read by xAI's plugin catalog
.agents/plugins/marketplace.json   marketplace for Codex and ChatGPT workspace import
.antigravity-plugin/plugin.json    Antigravity's own manifest: display name, logo and suggested prompts
skills/                            koru-get-started, koru-capture, koru-find-and-update
assets/                            logo, composer icon, and the logo on a white square for directories that ask for a background plate
scripts/package.py                 builds dist/koru-<version>.zip for the OpenAI portal and the release
scripts/sync_claude.py             refreshes the copies in claude/
scripts/check_versions.py          checks the five manifests name one version
scripts/release_notes.md           how each release's notes open
.github/workflows/release.yml      checks every change; publishes a release when a new version reaches main
```

The server's address is in four files because each client reads a different
one. Change them together, then run `python scripts/sync_claude.py`.

**Claude reads only `claude/`.** The Claude plugin directory scans every file
in the folder it is given. It refuses a folder that holds a script, or a
manifest that names an image file, unless the publisher is a Verified
organization, and the root has both for other clients. So the Claude
submission names `claude` as its plugin path, and the Claude Code marketplace
entry points there too. In that folder only `.claude-plugin/plugin.json` and
`README.md` are written by hand. The skills, the server file, the license and
the icon are copies of `skills/`, `.mcp.json`, `LICENSE` and the logo, made
by `python scripts/sync_claude.py`; never edit them there.
`python scripts/sync_claude.py --check` exits 1 when a copy is out of date.
The directory shows `claude/README.md` as the listing's description.
`claude plugin validate ./claude --profile directory --strict` passes.

**The directory's policy check matches words.** After a submission it refused
1.1.0 for the text of `claude/.claude-plugin/plugin.json`. Other publishers
report the same check refusing names of settings and manifest files, install
steps, commands, and wording about hooks, agents, passwords or tokens, in any
file of the folder; web addresses pass only in link fields and in the
folder's own README. So Claude's manifest names no file (Claude finds
`skills/` and `.mcp.json` by their default places), and the README there and
the skills avoid those words. The local validator advises an install line in
that README; it stays out for this reason.

`mcp.json` and `.mcp.json` declare no authentication settings on purpose:
clients discover Koru's OAuth server from the MCP endpoint (protected resource
metadata), and Koru supports both dynamic client registration and client ID
metadata documents. Grok Build registers dynamically; Claude Code and Codex
use their client ID metadata documents.

**Grok Build reads the root `plugin.json` first.** It finds no `mcpServers`
there and falls back to `.mcp.json`. xAI's catalog tooling reads
`.grok-plugin/plugin.json` instead, so keep the two descriptions consistent.
`grok plugin validate .` passes.

**Antigravity reads its own two files.** `.antigravity-plugin/plugin.json`
takes precedence over `plugin.json`, because the Agent Plugins schema allows
no `logo` or `suggestedPrompts`, and with a native manifest Antigravity
takes servers from `mcp_config.json`, not `mcp.json`. Change each pair
together. `agy plugin validate .` passes with three warnings that
`plugin.json`, `mcp.json` and `.mcp.json` are ignored, which is the point.
`mcp_config.json` has no `type`: Antigravity takes the transport from
`url`.

## Releasing

1. Change the plugin, raise `version` in `plugin.json`,
   `claude/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`,
   `.grok-plugin/plugin.json` and `.antigravity-plugin/plugin.json`.
   `python scripts/check_versions.py` exits 1 when they disagree.
2. `python scripts/sync_claude.py`, and commit what it changed in `claude/`.
   The Claude directory picks up new commits on `main` by itself.
3. Merge to `main`. The Release workflow publishes `v<version>` on the
   [releases page](https://github.com/koruworks/koru-plugin/releases) with
   `koru-<version>.zip` attached, once per version: a push that does not
   raise the version publishes nothing. Its notes open with
   `scripts/release_notes.md`, followed by the changes GitHub lists.
4. Download that ZIP from the release, or build it with
   `python scripts/package.py`, and upload it as a new version in the OpenAI
   plugin portal.
5. Grok Build's marketplace moves its pin to a new commit by itself once the
   version changes.
6. Tool changes on the server need no new release: clients list tools from the
   server.

Every pull request runs the same three checks the release does: the versions
agree, `claude/` is up to date, and the package builds.

## License

This repository is licensed under MPL-2.0.
