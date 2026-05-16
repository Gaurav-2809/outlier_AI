Title
Repository Analytics and Complexity Tracking CLI

Description
Build a command-line repository analytics tool that scans a software repository containing source files written in multiple programming languages, computes repository metrics, tracks metric evolution across Git history, and generates trend reports and charts.

The tool must operate fully offline against a local Git repository and local filesystem.

The application must:
Count total lines of code
Count comment lines
Count blank lines
Count file totals per language
Measure cyclomatic complexity per function across supported languages
Track repository metrics across Git commits
Generate trend charts showing metric evolution
Generate machine-readable summary reports

The tool is intended for engineering managers and software architects who need an objective picture of codebase size, complexity growth, comment coverage, and language composition.

Tech Stack
Language: Python 3.11+
CLI Framework: argparse
Git Access: GitPython
Charts: matplotlib
Report Format: JSON
Test Runner: pytest
Runtime Environment: Docker
Offline-only execution
Supported Languages

The scanner must support:

Python
JavaScript
TypeScript
Go
Java
Key Requirements
Repository Scanning

The CLI must recursively scan a repository path supplied by the user.

The scanner must ignore:

.git/
node_modules/
dist/
build/
pycache/

The scanner must classify files by extension.

Supported extensions:

Language	Extensions
Python	.py
JavaScript	.js
TypeScript	.ts
Go	.go
Java	.java

Unsupported files must be ignored.

Metrics Collection

For every supported language the scanner must compute:

total_files
total_lines
code_lines
comment_lines
blank_lines

The totals must aggregate all matching files.

Comment Rules

Python comments:

Lines beginning with # after trimming whitespace count as comments.

JavaScript, TypeScript, Go, Java comments:

Lines beginning with // after trimming whitespace count as comments.
Lines inside /* */ blocks count as comments.

Blank lines:

Empty after whitespace trimming.

Code lines:

Any non-blank, non-comment line.
Cyclomatic Complexity

The scanner must compute per-function cyclomatic complexity.

Complexity starts at 1.

Increment complexity by 1 for each occurrence of:

if
elif
else if
for
while
case
catch
&&
||

The scanner must detect functions for:

Python def
JavaScript function declarations
TypeScript function declarations
Go func declarations
Java method declarations

The tool must return:

function_name
language
file_path
complexity
Git History Tracking

The CLI must support historical analysis using Git commits.

The tool must:

Traverse commits in chronological order.
Checkout each commit into a temporary workspace.
Recompute repository metrics for every commit.
Store per-commit snapshots.

Each snapshot must contain:

commit_hash
commit_timestamp
total_files
total_lines
code_lines
comment_lines
blank_lines
average_complexity
max_complexity
Trend Chart Generation

The CLI must generate PNG charts.

Required charts:

total_lines_over_time.png
complexity_over_time.png
comment_coverage_over_time.png

Charts must:

use commit timestamps on the X-axis
use metric values on the Y-axis
render as PNG files
save into the output directory
Summary Report

The CLI must generate summary.json.

The report must contain:

language metrics
repository totals
complexity metrics
commit history metrics