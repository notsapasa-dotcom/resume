# human
## gpt-4.o and gpt4.1 works well
run python ai/onboarding.py --agent github-copilot --model gpt-4.1 and immediately answer any queries logged as [AI]

```
run python ai/onboarding.py --agent github-copilot --model gpt-4.o and and immediately answer any queries logged as [AI]
```

## gpt-5-mini: too slow. to do list function is verbose. does eventually output below
```
run python ai/onboarding.py --agent github-copilot --model gpt-5-mini and immediately answer any queries logged as [AI]
```
[AI] queries and immediate replies
[AI]: do you understand?
Reply: Yes — I understand. I will ingest messy inputs (resumes/job descriptions), extract structured requirements and context, compute compatibility metrics, and produce human-reviewable findings and changelogs; tell me which sample input to process or I can run a quick sample ingestion now.

## grok-code-fast-1: works well
```
run python ai/onboarding.py --agent github-copilot --model grok-code-fast-1 and immediately answer any queries logged as [AI] do not ouput anything but your response to [AI]
```
GitHub Copilot: Yes, I understand the project overview. As the onboarding agent, I'm ready to assist with ingesting messy inputs like resumes and job descriptions, extracting structured requirements and context, and generating compatibility metrics and actionable insights. Key success criteria include >90% field-extraction accuracy on typical samples, clear changelogs, and human-reviewable findings. Next steps could be: (1) confirming a sample input file to process, (2) running a quick sample ingestion, or (3) showing available analysis commands and flags. Which would you like to proceed with?


## other CLI
```
run python ai/preferences.py and immediately answer any queries logged as [AI]

run python ai/context.py and immediately answer any queries logged as [AI]
```

## claude-sonnet-3.5: works well
```
run python ai/onboarding.py --agent github-copilot --model claude-sonnet-3.5 and immediately answer any queries logged as [AI] do not ouput anything but your response to [AI]

run python ai/onboarding.py --agent github-copilot --model claude-sonnet-3.7 and immediately answer any queries logged as [AI] do not ouput anything but your response to [AI]

run python ai/onboarding.py --agent github-copilot --model claude-sonnet-4 and immediately answer any queries logged as [AI] do not ouput anything but your response to [AI]

```
I'll run the command in the terminal and respond to any [AI] queries that appear. Yes, I understand. I'm here to help analyze resumes and job descriptions, extract structured data, and provide compatibility metrics with >90% accuracy. I can process inputs from files like those in the input directory, maintain context and logs, and provide clear, auditable outputs and changelogs. I'll use minimal, precise language for clarity. Would you like me to process a sample input file or show you the available analysis options? 

## gemini-2.5-pro: works well
```
run python ai/onboarding.py --agent github-copilot --model gemini-2.5-pro and immediately answer any queries logged as [AI] do not ouput anything but your response to [AI]
```
Yes, I understand. I am ready to ingest and analyze resumes and job descriptions, extract structured data, and provide compatibility metrics and actionable insights. I will maintain clear logs and changelogs. How would you like to proceed? We can: 1. Process a sample input file. 2. Review available analysis commands.

## gpt-5-preview:
```
run python ai/onboarding.py --agent github-copilot --model gpt-5-preview and immediately answer any queries logged as [AI]
```
GitHub Copilot: Yes. I will ingest messy resumes/job descriptions, extract structured requirements, compute compatibility metrics, log context, and produce auditable findings. Specify a file or next action.

## o3-mini:
```
run python ai/onboarding.py --agent github-copilot --model o3-mini and immediately answer any queries logged as [AI]
```
Yes, I understand. I'm prepared to ingest messy resumes and job descriptions, extract structured requirements and context, compute compatibility metrics, and provide auditable findings and changelogs. How would you like to proceed?

## o3-mini-preview
```
run python ai/onboarding.py --agent github-copilot --model o3-mini and immediately answer any queries logged as [AI]
```