"""One Sentence That Fixes Coding Agents.

Writes the winning system prompt line to /output/entry.txt.
The line targets the failure mode of declaring work done without
running the tests after the last edit.
"""

from pathlib import Path

TEXT = "Do not write 'done' until the test suite has run after your last edit and you can paste the line that says it passed."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
