# analyze.py - Resume and Cover Letter Analysis Tool

import argparse
import json
import string
import re

def clean_text(text):
    """Remove punctuation and convert text to lowercase."""
    return text.translate(str.maketrans('', '', string.punctuation)).lower()

def analyze_resume(resume_path):
    """Analyze the content of a resume file."""
    try:
        with open(resume_path, 'r', encoding='utf-8') as f:
            content = f.read()
        cleaned_content = clean_text(content)
        word_count = len(cleaned_content.split())
        print(f"Resume Analysis: {word_count} words")
    except FileNotFoundError:
        print(f"Error: File {resume_path} not found.")
    except Exception as e:
        print(f"Error analyzing resume: {e}")

def analyze_coverletter(coverletter_path):
    """Analyze the content of a cover letter file."""
    try:
        with open(coverletter_path, 'r', encoding='utf-8') as f:
            content = f.read()
        cleaned_content = clean_text(content)
        word_count = len(cleaned_content.split())
        print(f"Cover Letter Analysis: {word_count} words")
    except FileNotFoundError:
        print(f"Error: File {coverletter_path} not found.")
    except Exception as e:
        print(f"Error analyzing cover letter: {e}")

def main():
    parser = argparse.ArgumentParser(description="Analyze resumes and cover letters.")
    parser.add_argument('--resume', help="Path to the resume file.")
    parser.add_argument('--coverletter', help="Path to the cover letter file.")
    args = parser.parse_args()

    if args.resume:
        analyze_resume(args.resume)
    if args.coverletter:
        analyze_coverletter(args.coverletter)

if __name__ == "__main__":
    main()
