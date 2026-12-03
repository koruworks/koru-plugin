---
name: koru-find-and-update
description: Find Koru documents and tasks, summarise them, and change existing pages safely. Use when the person asks what is in their Koru notes, what tasks are open or due, or asks to add to, tick off, reword or reorganise something in an existing Koru page.
---

# Find and update Koru pages

## Finding

- **By topic or words:** `search_documents` (in one workspace, or in all of
  them). It returns matching blocks with their document; group them by document
  when you answer.
- **By place:** `list_documents` is a workspace's tree of pages.
- **Open tasks:** `list_tasks`. Report each task with its document and due date.
  Do not list tasks that are done unless asked.
- **Reading:** `read_document` returns every block with its `node_id`, its
  `content` and the document's `revision`.
- **Showing:** when the person wants to see a page, call `show_document` so it
  appears in the chat.

Summaries must come from what you read. If the document does not say it, do not
add it.

## Changing a page

Before the first change in a conversation, call `get_documentation` with no
arguments and follow it.

1. `read_document` first, always, even if you read it earlier.
2. `edit_document` with that read's `revision` as `base_revision`, and on every
   operation that touches an existing block, that block's exact current text as
   `expected`.
3. Address blocks by `node_id` and place new blocks with `parent_id` and
   `after_node_id`. Never use numeric positions, never invent a UUID.
4. To tick off a task: `set_done` with `done: true` on that block. If the
   catalog offers `update_task`, it can do the same from a `list_tasks` row.
5. Change only what was asked. `remove` deletes a block and everything under
   it, so remove only what the person named.

## When it fails

- `stale_node` or `precondition_failed`: the page changed meanwhile. Read it
  again, find the block by its text, and retry once with the new revision.
- `document_claimed`: another agent is working on that page. Say who holds it
  and until when, and wait or try later. Do not work around the claim.
- `insufficient_scope`: the connection is read-only; tell the person they can
  reconnect Koru with "Read & edit" access.

Confirm a change only after `edit_document` answers with it.
