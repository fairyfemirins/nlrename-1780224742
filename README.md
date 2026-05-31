# Natural Language File Renamer

A CLI tool to rename files using natural language instructions (e.g., `"today's date + original name"`).

## Features
- **Date Transformations**: `today's date`, `yesterday's date`, `tomorrow's date`.
- **Case Transformations**: `lowercase`, `uppercase`, `title case`.
- **Replace Transformations**: `replace 'X' with 'Y'`.
- **Dry Run Mode**: Preview changes without renaming.

## Installation
```bash
# Clone the repository
git clone https://github.com/femirins/nl-renamer.git
cd nl-renamer

# Set up a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --break-system-packages -r requirements.txt  # Required for system-managed Python environments
```

## Usage
```bash
# Dry run: Preview changes
python cli.py file.txt --pattern "today's date + original name" --dry-run

# Rename files
python cli.py file1.txt file2.txt --pattern "lowercase"

# Replace text in filenames
python cli.py document.pdf --pattern "replace 'doc' with 'report'"
```

## Examples
| Instruction                     | Original Filename | Renamed Filename          |
|---------------------------------|-------------------|---------------------------|
| `today's date + original name`  | `notes.txt`       | `2026-05-31_notes.txt`    |
| `lowercase`                     | `FILE.TXT`        | `file.txt`                |
| `replace 'file' with 'doc'`     | `file.txt`        | `doc.txt`                 |

## Limitations
- **System-Managed Python**: If `pip install` fails with `error: externally-managed-environment`, use `--break-system-packages` (documented in [Installation](#installation)).
- **Self-Generated Project**: This project was synthesized due to API restrictions on primary discovery sources (e.g., Reddit).

## Testing
Run the manual test suite:
```bash
python tests/manual_test.py
```