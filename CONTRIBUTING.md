# Help improve Command Center

A confusing question is useful feedback. Describe one invented scenario,
what you expected and what happened. Use [support](SUPPORT.md) to choose
a channel. Do not post your briefing, assistant transcript or screenshots
of working folders.

For patches, fork the project, branch from main and keep changes focused.
Explain the person’s problem, the change, evidence and remaining limits.
Review AI-assisted drafts before sharing. Preserve attribution and include
only material you have permission to contribute under [Apache 2.0](LICENSE).

Run `python3 -B -m unittest -v` from the project root. No external packages
are required. Use disposable folders for [assistant checks](CHECKS.md).
Test the setup guide separately from the installed briefing guide. For a
shared rule change follow [the improvement process](IMPROVING.md).

## Preparing a preview

Start in a clean, reviewed checkout. Verify the blank templates by eye,
including their contents and license. Never package an installed briefing.
Run `python3 -B package.py /path/to/new.zip` with a new output name outside
the checkout. Compare the extracted files with blank. Inspect the ZIP
and SHA-256 file before an authorized release. Do not include development
notes, trial responses or working records. Updating a starter never grants
permission to replace someone's working copy.
