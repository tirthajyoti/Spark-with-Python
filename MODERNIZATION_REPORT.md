# Modernization report (work in progress)

Spark 4.3 and Java 21; current pandas APIs; bounded Structured Streaming file input in place of credential-dependent socket examples; SQLite via Python sqlite3 instead of a hard-coded external JDBC download. Course exercises that are intentionally incomplete remain exercises.
Local Spark installation was initially blocked by the temporary filesystem size; full hosted checks are required.

## Regression gate
Python 3.12 and 3.13 GitHub Actions matrix installs requirements, runs pytest, executes every notebook in a fresh kernel, and uploads executed notebooks. No failing notebook is silently excluded. Reduced training budgets and generated data test execution, not model quality.

**Draft: do not merge until both CI jobs are green and any reported failures have been corrected.**

The local Spark test reached execution but the sandbox blocked worker sockets. Pandas is constrained below 3 per the PySpark 4.3 compatibility warning; hosted CI is authoritative.
