# Legacy (archived original project)

These files are the **original Class XII console project**, preserved unchanged
for reference and provenance. They are **not used** by the modern application
and are intentionally excluded from tests, linting and packaging.

| File | Original role |
| --- | --- |
| `MAIN.py` | Console app variant (dental_management DB) — contained an undefined-cursor bug at login |
| `console_app.py` | Console app variant (medical_store DB) — original billing flow |
| `table.py.py` | Ad-hoc table creation script |
| `medicine_details.py` | Hard-coded medicine inserts |
| `untitled.py` | Dangling SQL fragment |

### Why they were replaced
The originals had critical issues — SQL injection via string-concatenated
queries, plaintext passwords, hard-coded database credentials, no error
handling, and duplicated logic across files. The modern implementation under
[`medstore/`](../medstore/) preserves every feature on a secure, tested core.

See the project [CHANGELOG](../CHANGELOG.md) for the full migration notes.
