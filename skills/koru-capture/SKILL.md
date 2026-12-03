---
name: koru-capture
description: Save a conversation, plan, meeting notes, checklist or draft as a new Koru page. Use when the person asks to save, capture, write up or keep something in Koru, or to turn the chat into a document or a task list.
---

# Capture into a Koru page

## Steps

1. **Pick the workspace.** Call `list_workspaces`. With one workspace, use it.
   With several, ask which one unless the person already said.
2. **Read the contract once.** If you have not yet this conversation, call
   `get_documentation` with no arguments.
3. **Shape the content before writing.** Decide the title and the blocks:
   - Action items become `task` blocks, never paragraphs that start with "[ ]".
   - Prose becomes `paragraph` blocks, one per paragraph.
   - Code becomes a `code` block.
   - Put the decisions and next steps first; leave out chat filler.
4. **Create it in one call.** `create_document` with `title` and
   `initial_operations`, plus a fresh UUID as `idempotency_key` so a retry
   cannot make a second copy. Use local names for new nodes (`"intro"`,
   `"t1"`), with the title node as `"root"`.
   - Never put Markdown in `text`: no `#`, `**` or `- `. Use `set_mark` for bold
     or italic ranges.
   - Headings are not available while creating. If the page needs headings,
     follow up with one `edit_document` call that applies `set_heading` to the
     paragraphs that should be headings, using the `created` ids and the
     returned `revision`.
   - Due dates and priorities are attributes, set afterwards with
     `edit_document` (`set_attribute` with `koru.due` or `koru.priority`).
5. **Show it.** Call `show_document` with the `workspace_id` and the new
   `document_id` so the person sees the page, and say in one line what was
   saved and where.

## If something fails

- `insufficient_scope`: the connection is read-only; tell the person they can
  reconnect Koru with "Read & edit" access.
- Any other error: say what failed in plain words. Do not say the page was saved
  unless `create_document` answered with it.
