# Local Git

Local Git exposes Git operations for inspecting the working tree, reviewing diffs, staging changes, and committing selected work.

`git_status` distinguishes staged and unstaged changes. `git_diff_staged` lets the agent inspect what is ready to commit.

## Staging one edit from a shared hunk

The agent selects a fragment ID from the unstaged diff. Local Git builds a patch for the selected fragment and applies it to the Git index. The source excerpts show [how the patch is built](git_fragments.py) and [how it is staged](git_fragment_tools.py).

The [original test excerpt](tests/test_git_fragments.py) changes three lines in one file and selects the middle replacement. It checks that only that replacement appears in the staged diff and the other two still appear in the unstaged diff. The excerpts are provided for inspection. The test runs in the full Local Git package.
