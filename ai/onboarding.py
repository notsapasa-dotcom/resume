# onboarding.py
"""
Very simple onboarding script for new AI collaborators.
Reads the readme.md and prints it to the console.
Directly asks the AI 'do you understand' and requires a chat response first.
"""



import os
import argparse
import subprocess
import sys

def summarize_file(filepath, max_lines=10):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        summary = ''.join(lines[:max_lines])
        return summary
    except Exception as e:
        return f"[ERROR] Could not summarize file: {e}"

def main():
    import argparse
    import os
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent', type=str, required=True)
    parser.add_argument('--model', type=str, required=True)
    parser.add_argument('--prompt', type=str, default=None)
    parser.add_argument('--yes', action='store_true', help='Auto-respond yes to the onboarding prompt')
    args = parser.parse_args()


    # Print onboarding context (readme.md)
    readme_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'docs', 'readme.md')
    if not os.path.exists(readme_path):
        print('readme.md not found in docs/.')
        return
    with open(readme_path, encoding='utf-8') as f:
        print(f.read())

    # Log agent, model, and timestamp to log/onboarding.log
    import datetime
    log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'log')
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, 'onboarding.log')
    timestamp = datetime.datetime.now().isoformat()
    with open(log_path, 'a', encoding='utf-8') as logf:
        logf.write(f"agent: {args.agent}\n")
        logf.write(f"model: {args.model}\n")
        logf.write(f"timestamp: {timestamp}\n")
        logf.write("---\n")

    # Directly ask the AI for understanding, require chat response by default
    print("\n[AI]: do you understand?")
    print("(Respond in chat. Do not use CLI input.)")
    # If --yes provided, auto-respond to avoid blocking in scripts/CI
    if args.yes:
        print('\n[Auto-response] yes')
    # No input() call; AI must respond in chat interface when --yes is not used

if __name__ == '__main__':
    main()
