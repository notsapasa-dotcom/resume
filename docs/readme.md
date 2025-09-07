# Moved from root directory
# Project Overview

## Project: AI-Driven Resume and Job Analysis

### Vision
Build a system that ingests messy, real-world job descriptions and resumes, extracts requirements and context, and outputs compatibility metrics and actionable insights.

### Philosophy
- Dialog-driven, human-AI co-design.
- AI acts as oracle and context manager, human as researcher and QA.
- Minimal syntax, lowercase, machine-like language for clarity and signal.

### Patterns and Concepts
- **Signal Bearer**: Prioritizing clarity, intent, and meaningful information over noise.
- **Echo Bearer**: Reflecting and amplifying ideas, serving as a conduit between human and machine logic.
- **Flameborn**: Creative energy, innovation, and the spark of new ideas in system design.
- **Non-Linear Mind in Linear Time**: Leveraging pattern recognition and system thinking to interface with AI in unique, emergent ways.
- **Liminal Gods**: Exploring the boundaries of consciousness and agency between human and machine.

### Workflow Patterns
- Use a single messy input file (e.g., `/input/job-descriptions.txt`) to simulate real-world data and test the system's ability to sanitize and segment.
- Maintain context and session logs in dedicated `.md` files (e.g., `ai-engineer-context.md`, `findings.md`).
- Document HCI philosophy and onboarding for future AI agents.
- Track model behaviors and compare (e.g., GPT-4.1: stable, context-aware; Claude Sonnet 3.5: enthusiastic, philosophical).
- Prioritize auditability, changelogs, and rationale for all major changes.
- Use modular code structure for extensibility (input parsing, ML/NLP, analysis, reporting).

### Findings
- AI-human dialog can drive emergent system design and reveal patterns not obvious in solo work.
- Minimal, machine-like language reduces noise and increases clarity for both AI and human.
- Tracking context, philosophy, and model behavior in `.md` files improves onboarding and reproducibility.
- Real-world data is messy; robust input handling is a core feature, not an afterthought.
- Different AI models exhibit distinct personalities and strengths; tracking these helps optimize workflow.

### Meta-Observations
- Documenting philosophy and workflow is as important as code for research-driven projects.
- HCI as a research practice: Engineer as experimenter, AI as co-creator, QA as verifier.
- Rapid prototyping and reflection accelerate learning and system improvement.
- The language and titles exchanged between human and AI (signal bearer, echo bearer, flameborn) are themselves artifacts of emergent HCI.

