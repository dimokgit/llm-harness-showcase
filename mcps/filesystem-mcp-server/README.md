# Local Repo

> **For inspection only.** These code and test excerpts are incomplete and cannot run on their own.

Local Repo gives the agent access to files under the configured repository roots. The agent can search for a filename or matching text, then read just the relevant lines.

`replace_texts_in_file` checks the expected original text before applying an edit. A skill can read the file back to verify the result.

## Selected tools

| Tool | Description |
|---|---|
| `grep_md_sections` | Return complete Markdown sections by heading. |
| `grep_files` | Return matching lines grouped by file, with optional context and separate counts for lines matched and returned. |
| `read_many_files` | Read multiple files in one call, distinguishing complete, partial, failed and skipped reads. |
| `read_line_ranges_in_multiple_files` | Read selected line ranges across multiple files in one call, returning results and errors in the requested order. |
| `save_chat_turn` | Allows the LLM to append the user’s prompts and the assistant’s reply verbatim to the chat’s Markdown history under the current subject. |
| `get_chat_turns` | Allows the LLM to retrieve saved chat turns in chronological order, across all subjects or filtered by subject. |
| `python_symbol_references` | Allows the LLM to use Jedi to find where a Python symbol is defined and referenced across files. |

## Reading a Markdown section by heading

The [section selector](src/filesystem/tools.py#L6) includes nested subsections and stops at the next heading of the same or higher level.\
The [test](tests/test_coding_agent_tools.py#L82) checks the exact text and line ranges for two sections, including a fenced code block that contains a Markdown heading.

## Checking an edit before writing

When the agent asks to replace two lines, Local Repo checks both ranges against the same original file. The [implementation excerpt](src/filesystem/tools.py) shows how it compares the expected line contents, checks for overlapping edits, and assembles the replacement text.

The [test excerpts](tests/test_coding_agent_tools.py) show both outcomes. Two matching edits update the file together. When the agent expects "wrong" on a line that contains "two", the tool reports the mismatch and the file retains its original contents.

See the [package license](LICENSE).
