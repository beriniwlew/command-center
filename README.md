# Command Center

**What needs my attention today?** Turn short project updates into a personal
briefing with the assistant you choose. Ask for one spoken step or a short
list. Keep your projects, decisions and dates in ordinary Markdown files.

> **Example** · Compare the two sample papers before choosing one for the
> lanterns. The host reported both were available on May 6. You decide
> which to use. Check again May 12.

## Try it in five minutes

1. Open [Releases](https://github.com/beriniwlew/command-center/releases) and
   download the **Command-Center** ZIP from the preview assets. No Python
   or GitHub account is needed. Leave the original ZIP blank.
2. Extract into a new location you control, outside shared folders, sync
   services and Git. Cancel any prompt to replace or merge. Already have
   a briefing? Open that copy instead.
3. Open **My briefing** as a new project in Codex or Claude Code and start
   a fresh session. With another assistant, supply the extracted AGENTS.md
   as instructions and only the files you authorize. You can also follow
   the [manual steps](blank/README.md) in a text editor.
4. Say **“Read and follow AGENTS.md in this folder first. This is my personal briefing. Help me get started. Give me one step and wait.”** Try a fictional
   project first. Review the draft and decide whether to save it.
5. Open a fresh chat in that same folder. Ask **“Read and follow AGENTS.md in this folder first. This is my personal briefing. What needs me next?”**
   Check that it recalls only your listed projects and leaves decisions to you.

**Before you share details**, check the account and folder permissions.
Your AI provider, chat history, assistant memory, backups and other users
of the computer may retain information. Markdown instructions cannot enforce
access or encrypt files. Use separate copies for separate access needs.
Keep secrets, customer data and sensitive records out. Share only a clean
download. Never upload your working folder to a repository or support issue.

## What to expect

A project card records its state, dated evidence, decisions and any next
action. Choose **Active** or **Waiting** for work that needs a check-back
date. **Paused** makes that date optional. **Completed** ends routine
follow-ups. **Archived** keeps the history out of daily briefings. A clear
workload is a valid answer. [How to choose a state](blank/README.md#which-state-fits)

A check-in is not a deadline. If an update is overdue, confirm what changed.
Work in the original project when you are ready to act. There is no background sync, automatic
monitoring, account connection or email service.

- “What decisions are mine?”
- “What could someone prepare for me?”
- “What changed this week, and what is still unknown?”

[Try a fictional PictureFrame Studio handoff](examples/studio.md) ·
[Suggest an improvement](IMPROVING.md) · [Get help](SUPPORT.md)

## Already using the first preview?

Existing folders stay as they are. Extract the new ZIP separately and try
it with an invented card. To upgrade an existing folder, first make a
private backup outside Git. Compare the old and new AGENTS.md, CARD.md
and README.md. Apply only the changes you want, preserving local edits.
Keep your own STATUS.md, PREFERENCES.md and cards. Never extract over
a working copy. Start a fresh session and confirm the state of any
ambiguous card. Restore your saved guides if necessary.

## For contributors

Use this GitHub template for reusable development with invented data only.
Use a fork to propose upstream changes. Keep real briefings outside either
checkout. To start from source, copy the entire **blank** folder to an unused
location outside Git, or run the optional helper with Python 3.10 or newer.

```sh
python3 setup.py "/absolute/path/to/My briefing"
```

On Windows use `py setup.py "C:\Users\Example\My briefing"` with your own
path. Create the parent first. Check the proposed destination before you
confirm. The helper never updates an existing copy. Open the new folder
in a separate session. See [contributing](CONTRIBUTING.md) for tests.

Copyright 2026 Berin Iwlew. [Apache License 2.0](LICENSE) · [Notice](NOTICE).
The license applies to the starter. Your private entries stay outside this project.
