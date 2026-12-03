---
name: koru-get-started
description: Set up and check the Koru connection, and explain what Koru can do from chat. Use when the person first installs Koru, asks what Koru can do, or when Koru tools are missing or refuse with an authorization error.
---

# Get started with Koru

Koru is the person's workspace for notes, documents and tasks. These tools reach
only the workspaces their connected Koru account can open.

## 1. Check the connection

Call `list_workspaces`.

- **It answers with workspaces:** the connection works. Note each workspace's
  name and id; every other Koru tool needs a `workspace_id`.
- **The Koru tools are missing, or a call is refused as unauthorized:** ask the
  person to connect Koru (the Connect button on the Koru plugin) and sign in
  with their Koru account, then try again. Do not guess ids or invent results.
- **It answers with no workspaces:** the account has none yet. Tell the person
  to open Koru (https://www.koru.do) once to create one.

## 2. Say what they can do

Offer two or three of these, in the person's own terms, rather than a list of
tool names:

- Find notes and documents by topic, and summarise them.
- Open a document right here in the chat.
- See which tasks are still open, and when they are due.
- Save this conversation, a plan or a list as a new Koru page.
- Change an existing page: add a section, tick off a task, fix a line.

## 3. Before the first change

Before creating or editing anything for the first time in a conversation, call
`get_documentation` with no arguments and follow it. It is short, and it is the
exact contract for how pages are built and edited.

If the connection is read-only, edits are refused with `insufficient_scope`.
Say so, and tell the person they can reconnect Koru with "Read & edit" access.
