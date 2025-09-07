"""
context.py: Outputs the current state of the project for human and AI consumption.
"""
import os
import json

import argparse
from datetime import datetime

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def list_files(start_path, exclude_dirs=None):
    """Recursively list files in the project, excluding specified directories."""
    if exclude_dirs is None:
        exclude_dirs = {'.git', '__pycache__', '.venv', 'env', 'venv', '.mypy_cache'}
    file_tree = []
    for root, dirs, files in os.walk(start_path):
        # Exclude unwanted directories
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for file in files:
            rel_dir = os.path.relpath(root, PROJECT_ROOT)
            rel_file = os.path.join(rel_dir, file) if rel_dir != '.' else file
            file_tree.append(rel_file)
    return sorted(file_tree)


def get_recent_files(start_path, n=5):
    """Return the n most recently modified files."""
    files = []
    for root, _, filenames in os.walk(start_path):
        for filename in filenames:
            path = os.path.join(root, filename)
            try:
                mtime = os.path.getmtime(path)
                files.append((path, mtime))
            except Exception:
                continue
    files.sort(key=lambda x: x[1], reverse=True)
    return [(os.path.relpath(f, PROJECT_ROOT), datetime.fromtimestamp(m).isoformat()) for f, m in files[:n]]


def main():

    parser = argparse.ArgumentParser(description="Project context utility.")
    parser.add_argument('--summary', action='store_true', help='Show project summary (default)')
    parser.add_argument('--recent', type=int, metavar='N', help='Show N most recently modified files')
    parser.add_argument('--requirements', action='store_true', help='Show requirements.txt')
    args = parser.parse_args()

    if args.recent:
        print(f"## {args.recent} Most Recent Files:")
        for f, m in get_recent_files(PROJECT_ROOT, args.recent):
            print(f"- {f} (modified: {m})")
        return

    if args.requirements:
        print("## Requirements:")
        req_path = os.path.join(PROJECT_ROOT, 'requirements.txt')
        if os.path.exists(req_path):
            with open(req_path) as f:
                print(f.read())
        else:
            print("No requirements.txt found.")
        return

    # Default: summary
    print("# Project Context Summary\n")
    print(f"Project root: {PROJECT_ROOT}\n")
    print("## Directory Structure:")
    files = list_files(PROJECT_ROOT)
    for f in files:
        print(f"- {f}")
    print("\n## Recent Files:")
    for f, m in get_recent_files(PROJECT_ROOT):
        print(f"- {f} (modified: {m})")
    print("\n## Requirements:")
    req_path = os.path.join(PROJECT_ROOT, 'requirements.txt')
    if os.path.exists(req_path):
        with open(req_path) as f:
            print(f.read())
    else:
        print("No requirements.txt found.")
    print("\n## Timestamp:")
    print(datetime.now().isoformat())

if __name__ == "__main__":
    main()
    print("\n[AI] confirm you have context of project?")
