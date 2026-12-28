# Local Git

> **For inspection only.** These code and test excerpts are incomplete and cannot run on their own.

Unrelated edits can share a diff hunk, and other files may already be staged for a separate commit.\
I built these tools so the agent can commit exactly what it reviewed and leave unrelated work untouched.

`git_status` distinguishes staged and unstaged changes. `git_diff_staged` lets the agent inspect what is ready to commit.

## Selected tools

| Tool | Description |
|---|---|
| `prepare_staged_commit` | Return the complete staged diff and a snapshot token only if the requested paths match the entire staged set. |
| `commit_staged_snapshot` | Commit the reviewed snapshot if it’s still current, preserving unstaged edits in the same files. |
| `prepare_staged_paths_commit_candidate` | Return a complete diff and token for selected fully staged files, excluding unrelated staged changes. |
| `commit_candidate` | Revalidate and commit only the reviewed candidate, leaving unrelated changes staged. |
| `list_unstaged_fragments` | Identify separately stageable edits within a diff hunk and assign each an ID. |
| `stage_git_fragments` | Stage selected edits by ID, rejecting stale selections before changing the index. |

## Staging one edit from a shared hunk

If three edits share a diff hunk and only the middle edit belongs in the commit, the agent can stage it by ID.\
When that edit is the only staged change, the agent can review and commit it while leaving both neighboring edits unstaged.

Local Git builds the patch from the selected fragment and applies it to the Git index.\
The source excerpts show [how the patch is built](git_fragments.py) and [how it is staged](git_fragment_tools.py).

The [original test excerpt](tests/test_git_fragments.py) checks both the staged and unstaged diffs after fragment selection.

## Committing the reviewed snapshot

The [commit code](reviewed_index_commit.py#L113) checks that the staged tree still matches the reviewed snapshot before advancing the branch.\
The [tests](tests/test_reviewed_index_commit.py#L4) show that only the selected edit is committed and that a change to the index invalidates the review without moving HEAD.
