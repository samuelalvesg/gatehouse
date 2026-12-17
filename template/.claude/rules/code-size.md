---
paths:
  - "**/*.cs"
  - "**/*.dart"
  - "**/*.rs"
---

# File and function size

Counted without inline tests and generated code.

- File: aim for 300 lines. Above 500, a new responsibility goes in a new file.
- Function or method: up to 60 lines.
- Line width: the formatter default of the language; wrap long strings and comments by hand.
- Do not split an existing file unless asked. A split is a diff of its own that only moves code.
