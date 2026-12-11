# Local Repo

Local Repo gives the agent access to files under the configured repository roots. The agent can search for a filename or matching text, then read just the relevant lines.

`replace_texts_in_file` checks the expected original text before applying an edit. A skill can read the file back to verify the result.

## Checking an edit before writing

When the agent asks to replace two lines, Local Repo checks both ranges against the same original file. The [implementation excerpt](src/filesystem/tools.py) shows how it compares the expected line contents, checks for overlapping edits, and assembles the replacement text.

The [test excerpts](tests/test_coding_agent_tools.py) show both outcomes. Two matching edits update the file together. When the agent expects "wrong" on a line that contains "two", the tool reports the mismatch and the file retains its original contents.

These excerpts are for inspection. The tests run in the full Local Repo package. See the [package license](LICENSE).
