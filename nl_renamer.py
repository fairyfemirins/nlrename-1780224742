"""
Natural Language File Renamer

Renames files using natural language instructions (e.g., "today's date + original name").
"""
import os
import re
from datetime import datetime
from dateutil.relativedelta import relativedelta


def parse_pattern(pattern: str, filename: str) -> str:
    """
    Parse natural language pattern and apply transformations to the filename.
    
    Args:
        pattern: Natural language instruction (e.g., "today's date + original name").
        filename: Original filename (e.g., "file.txt").
    
    Returns:
        Transformed filename (e.g., "2026-05-31_file.txt").
    """
    name, ext = os.path.splitext(filename)
    today = datetime.now()
    
    # Date transformations
    if "today's date" in pattern:
        date_str = today.strftime("%Y-%m-%d")
        pattern = pattern.replace("today's date", date_str)
    if "yesterday's date" in pattern:
        yesterday = today - relativedelta(days=1)
        date_str = yesterday.strftime("%Y-%m-%d")
        pattern = pattern.replace("yesterday's date", date_str)
    if "tomorrow's date" in pattern:
        tomorrow = today + relativedelta(days=1)
        date_str = tomorrow.strftime("%Y-%m-%d")
        pattern = pattern.replace("tomorrow's date", date_str)
    
    # Case transformations
    if "lowercase" in pattern:
        name = name.lower()
        ext = ext.lower()
    if "uppercase" in pattern:
        name = name.upper()
        ext = ext.upper()
    if "title case" in pattern:
        name = name.title()
    
    # Replace transformations
    if "replace" in pattern:
        # Extract "replace 'X' with 'Y'"
        match = re.search(r'replace ["\']?([^"\'\s]+)["\']? with ["\']?([^"\'\s]+)["\']?', pattern)
        if match:
            old, new = match.groups()
            name = name.replace(old, new)
            ext = ext.replace(old, new)
    
    # Combine pattern and original name
    if "original name" in pattern:
        pattern = pattern.replace("original name", name)
        # Replace " + " with "_" if present
        pattern = pattern.replace(" + ", "_")
    else:
        pattern = name
    
    return f"{pattern}{ext}"


def rename_files(files: list[str], pattern: str, dry_run: bool = False) -> list[str]:
    """
    Rename files using the natural language pattern.
    
    Args:
        files: List of file paths to rename.
        pattern: Natural language instruction.
        dry_run: If True, only show what would be renamed.
    
    Returns:
        List of results (e.g., ["file.txt -> 2026-05-31_file.txt"]).
    """
    results = []
    for file_path in files:
        dirname = os.path.dirname(file_path)
        filename = os.path.basename(file_path)
        new_name = parse_pattern(pattern, filename)
        new_path = os.path.join(dirname, new_name)
        
        if dry_run:
            results.append(f"{filename} -> {new_name} (dry run)")
        else:
            os.rename(file_path, new_path)
            results.append(f"{filename} -> {new_name}")
    
    return results